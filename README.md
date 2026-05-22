# 🚗 Vehicle Insurance Cross-Sell Prediction — MLOps Project

An end-to-end Machine Learning Operations (MLOps) project that predicts whether existing health insurance customers are likely to purchase vehicle insurance. The pipeline covers data ingestion from MongoDB, model training, evaluation, and deployment on AWS with a CI/CD workflow via GitHub Actions.

---

## 📌 Problem Statement

Insurance companies often want to cross-sell vehicle insurance to their existing health insurance customers. This project builds a classification model to predict customer interest, enabling targeted marketing campaigns and reducing outreach costs.

---

## 🏗️ Architecture Overview

```
MongoDB Atlas  →  Data Ingestion  →  Data Validation  →  Data Transformation
                                                                  ↓
                                                          Model Training
                                                                  ↓
                                                         Model Evaluation
                                                                  ↓
                                                      Model Pusher (AWS S3)
                                                                  ↓
                                                    FastAPI Prediction Service
                                                                  ↓
                                              Docker → ECR → EC2 (CI/CD via GitHub Actions)
```

---

## 🧰 Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.10 |
| ML & EDA | scikit-learn, pandas, numpy, matplotlib, seaborn, plotly, imbalanced-learn |
| Database | MongoDB Atlas |
| Cloud | AWS S3 (model registry), AWS ECR, AWS EC2 |
| Web Framework | FastAPI, Uvicorn, Jinja2 |
| Serialization | dill, PyYAML |
| Containerization | Docker |
| CI/CD | GitHub Actions (self-hosted runner on EC2) |

---

## 📁 Project Structure

```
Vehicle-Insurance-mlops-proj/
├── config/                         # Schema and configuration YAML files
├── notebook/                       # EDA & Feature Engineering notebooks, dataset
├── src/
│   ├── components/                 # Pipeline components (ingestion, validation, etc.)
│   ├── configuration/              # MongoDB & AWS connection modules
│   ├── constants/                  # Project-wide constants
│   ├── data_access/                # MongoDB data fetching layer
│   ├── entity/                     # Config & artifact entity classes, S3 estimator
│   ├── aws_storage/                # AWS S3 push/pull utilities
│   └── utils/                      # Utility functions
├── static/                         # Static assets for web app
├── templates/                      # HTML templates for FastAPI
├── app.py                          # FastAPI application entry point
├── demo.py                         # Pipeline testing script
├── Dockerfile                      # Docker image definition
├── requirements.txt                # Python dependencies
├── setup.py                        # Local package setup
└── pyproject.toml                  # Build configuration
```

---

## ⚙️ ML Pipeline Components

**1. Data Ingestion**
Fetches raw data from MongoDB Atlas, splits it into train/test sets, and saves artifacts locally.

**2. Data Validation**
Validates the ingested data against a schema defined in `config/schema.yaml`, checking column names, data types, and distributions.

**3. Data Transformation**
Applies preprocessing (encoding, scaling, imbalance handling via `imblearn`) and saves the transformer object using `dill`.

**4. Model Trainer**
Trains a classification model, evaluates it, and serialises the trained estimator.

**5. Model Evaluation**
Compares the newly trained model against the production model stored in S3. Promotes the new model only if it improves by more than the configured threshold (`MODEL_EVALUATION_CHANGED_THRESHOLD_SCORE = 0.02`).

**6. Model Pusher**
Pushes the accepted model to an AWS S3 bucket (`my-model-mlopsproj`) under the `model-registry` key for versioned storage.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10
- Conda
- MongoDB Atlas account
- AWS account (IAM user with AdministratorAccess, S3 bucket, ECR repo, EC2 instance)

### 1. Clone the repository
```bash
git clone https://github.com/gurpreet-singh-ji/Vehicle-Insurance-mlops-proj.git
cd Vehicle-Insurance-mlops-proj
```

### 2. Create and activate the environment
```bash
conda create -n vehicle python=3.10 -y
conda activate vehicle
pip install -r requirements.txt
```

### 3. Verify local packages are installed
```bash
pip list | grep vehicle
```

### 4. Set environment variables

**Linux / macOS (Bash):**
```bash
export MONGODB_URL="mongodb+srv://<username>:<password>@<cluster>.mongodb.net/"
export AWS_ACCESS_KEY_ID="your_access_key"
export AWS_SECRET_ACCESS_KEY="your_secret_key"
```

**Windows (PowerShell):**
```powershell
$env:MONGODB_URL = "mongodb+srv://<username>:<password>@<cluster>.mongodb.net/"
$env:AWS_ACCESS_KEY_ID = "your_access_key"
$env:AWS_SECRET_ACCESS_KEY = "your_secret_key"
```

### 5. Push data to MongoDB
Open `notebook/mongoDB_demo.ipynb`, select the `vehicle` kernel, and run all cells to upload the dataset to your MongoDB Atlas cluster.

### 6. Run the training pipeline
```bash
python demo.py
```

### 7. Start the web application
```bash
uvicorn app:app --host 0.0.0.0 --port 5080
```
Then navigate to `http://localhost:5080`. Trigger model training at `http://localhost:5080/training`.

---

## 🐳 Docker

### Build the image
```bash
docker build -t vehicle-insurance-app .
```

### Run the container
```bash
docker run -p 5080:5080 \
  -e MONGODB_URL=$MONGODB_URL \
  -e AWS_ACCESS_KEY_ID=$AWS_ACCESS_KEY_ID \
  -e AWS_SECRET_ACCESS_KEY=$AWS_SECRET_ACCESS_KEY \
  vehicle-insurance-app
```

---

## ☁️ AWS Setup

1. **IAM User** — Create a user with `AdministratorAccess` and download the access key CSV.
2. **S3 Bucket** — Create `my-model-mlopsproj` in `us-east-1` (public access unblocked for model registry use).
3. **ECR Repository** — Create `vehicleproj` in `us-east-1`; note the URI.
4. **EC2 Instance** — Launch `Ubuntu Server 24.04` (T2 Medium, 30 GB storage) and allow inbound TCP on port `5080`.

### Install Docker on EC2
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker ubuntu
newgrp docker
```

---

## 🔄 CI/CD with GitHub Actions

The pipeline is triggered automatically on every push to `master`.

**Workflow:**
1. Build Docker image
2. Push image to AWS ECR
3. Pull and run the image on the EC2 self-hosted runner

### GitHub Secrets required
| Secret | Description |
|---|---|
| `AWS_ACCESS_KEY_ID` | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | AWS secret key |
| `AWS_DEFAULT_REGION` | `us-east-1` |
| `ECR_REPO` | ECR repository URI |

### Self-hosted runner setup (on EC2)
Go to **GitHub repo → Settings → Actions → Runners → New self-hosted runner**, select Linux, and run the provided commands on your EC2 instance. Start the runner with `./run.sh`.

---

## 🌐 Application Endpoints

| Route | Description |
|---|---|
| `GET /` | Home page with prediction form |
| `POST /predict` | Returns cross-sell prediction for submitted customer data |
| `GET /training` | Triggers the full ML training pipeline |

---

## 📊 Key Dependencies

```
scikit-learn    # Model training & preprocessing
pymongo         # MongoDB connectivity
boto3           # AWS S3 integration
fastapi         # REST API framework
imblearn        # Handling class imbalance
dill            # Object serialization
PyYAML          # Config/schema parsing
```

---

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🙋 Author

**Gurpreet Singh**
[GitHub](https://github.com/gurpreet-singh-ji)
