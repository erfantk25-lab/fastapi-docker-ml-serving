![Customer Churn MLOps — Erfan Tahmasebi](https://raw.githubusercontent.com/erfantk25-lab/fastapi-docker-ml-serving/main/assets/erfan-customer-churn-mlops-banner.svg)

<h1 align="center">Customer Churn MLOps — FastAPI, Docker &amp; Kubernetes</h1>

<p align="center">
  <em>An end-to-end, reproducible ML delivery pipeline — from validated data to a deployable prediction API.</em>
</p>

<p align="center">
  <a href="https://github.com/erfantk25-lab/fastapi-docker-ml-serving/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/erfantk25-lab/fastapi-docker-ml-serving/ci.yml?branch=main&label=CI&logo=githubactions&logoColor=white" alt="GitHub Actions CI status" /></a>
  <img src="https://img.shields.io/badge/Python-3.11%E2%80%933.13-3776AB?logo=python&logoColor=white" alt="Python 3.11 to 3.13" />
  <img src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Containers-Docker-2496ED?logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Orchestration-Kubernetes-326CE5?logo=kubernetes&logoColor=white" alt="Kubernetes" />
  <img src="https://img.shields.io/badge/Tracking-MLflow-0194E2?logo=mlflow&logoColor=white" alt="MLflow" />
</p>

An educational MLOps project for predicting [customer churn for Saldes Mobil AB](https://github.com/saldes-education/saldes-mobil-churn). It brings together data validation, model training and evaluation, artifact lineage, a FastAPI inference service, Docker packaging, automated CI/CD, and an individually documented Kubernetes deployment mini-project. The repository includes reproducible local commands and automated checks, so the pipeline can be explored without deploying to a cluster.

## My contribution at a glance

> **Individual extension — Kubernetes & CD.** I extended the team's FastAPI service by deploying it to local `kind` and the course cluster. I added readiness and liveness probes, built images for AMD64 and ARM64, and verified the rollout and rollback.
>
> **Original team project — customer churn pipeline.** We built the ML pipeline together. Two of my merged contributions were [Docker packaging and smoke tests (PR #36)](https://github.com/LeoLindqvist123/ci-cd-pipeline/pull/36) and [statistical data drift checks (PR #39)](https://github.com/LeoLindqvist123/ci-cd-pipeline/pull/39).

[Explore my Kubernetes extension](#-kubernetes-deployment--cd--individual-mini-project) · [Watch the API demo](#product-preview) · [See team credits](#-collaborators--attribution)

## 🧰 Technology Stack

<div align="center">

  <a href="https://www.python.org/" title="Python"><img src="https://cdn.simpleicons.org/python/3776AB" alt="Python" height="42"></a>
  <a href="https://pandera.readthedocs.io/" title="Pandera"><img src="https://raw.githubusercontent.com/unionai-oss/pandera/main/docs/source/_static/pandera-favicon.png" alt="Pandera" height="42"></a>
  <a href="https://scikit-learn.org/" title="scikit-learn"><img src="https://cdn.simpleicons.org/scikitlearn/F7931E" alt="scikit-learn" height="42"></a>
  <a href="https://mlflow.org/" title="MLflow"><img src="https://cdn.simpleicons.org/mlflow/0194E2" alt="MLflow" height="42"></a>
  <a href="https://fastapi.tiangolo.com/" title="FastAPI"><img src="https://cdn.simpleicons.org/fastapi/009688" alt="FastAPI" height="42"></a>
  <a href="https://www.docker.com/" title="Docker"><img src="https://cdn.simpleicons.org/docker/2496ED" alt="Docker" height="42"></a>
  <a href="https://github.com/features/actions" title="GitHub Actions"><img src="https://cdn.simpleicons.org/githubactions/2088FF" alt="GitHub Actions" height="42"></a>
  <a href="https://kubernetes.io/" title="Kubernetes"><img src="https://cdn.simpleicons.org/kubernetes/326CE5" alt="Kubernetes" height="42"></a>

</div>

## Project at a glance

| Stage | What is demonstrated |
|---|---|
| [**Validate**](#-data-validation) | Pandera schema checks and statistical drift gates |
| [**Train & evaluate**](#-model-performance) | Reproducible training, multi-seed analysis and model quality gates |
| [**Track & protect**](#-model-versioning--lineage) | MLflow experiments, model lineage and SHA-256 integrity checks |
| [**Serve & package**](#fastapi) | FastAPI predictions, Docker images and live-container smoke tests |
| [**Deploy**](#-kubernetes-deployment--cd--individual-mini-project) | GitHub Actions CI/CD and Kubernetes rollout controls |

<details>
<summary><strong>On this page</strong></summary>

**Explore:** [Architecture](#-architecture) · [Quick start](#-quick-start) · [FastAPI demo](#fastapi) · [Data validation](#-data-validation) · [Model performance](#-model-performance)

**Model lifecycle:** [Versioning & lineage](#-model-versioning--lineage) · [MLflow](#-experiment-tracking--model-registry-mlflow) · [Data drift](#-statistical-data-drift--safe-data-delivery-vg)

**Delivery & project:** [Docker & CI/CD](#-docker-packaging-smoke-test--ghcr) · [Project structure](#-project-structure) · [Scope & status](#-engineering-scope--project-status) · [Attribution](#-collaborators--attribution) · [Kubernetes mini-project](#-kubernetes-deployment--cd--individual-mini-project)

</details>

## 🏗️ Architecture

<div align="center">
<img src="docs/architecture.svg" width="100%" alt="Customer Churn MLOps architecture: data validation, model training and quality gates, artifact versioning, Docker packaging, GHCR publishing and Kubernetes deployment" />
</div>

**Pipeline flow:** data validation → model training and quality gates → versioned artifacts → Docker packaging → GHCR publishing → Kubernetes deployment. FastAPI verifies the model checksum before loading the model for inference.

## Product preview

These captures show the browser interface before and after a real API prediction. The GIF connects the two states; the demo runs locally with the trained model.

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Live demo — input</strong><br />
      <img src="docs/demo_input.png" width="100%" alt="Real browser screenshot of the customer churn demo before prediction" />
    </td>
    <td width="50%" align="center">
      <strong>Live demo — prediction</strong><br />
      <img src="docs/demo_prediction.png" width="100%" alt="Real browser screenshot showing the prediction returned by the running FastAPI model" />
    </td>
  </tr>
</table>

<p align="center">
  <strong>Prediction flow</strong><br />
  <img src="docs/demo_prediction.gif" width="82%" alt="Short GIF transitioning from customer input to the real prediction result" />
</p>

## 🚀 Quick Start

**Prerequisites:** Python 3.11–3.13 and [uv](https://docs.astral.sh/uv/getting-started/installation/).

### 1. Install

Clone this repository (not the original team repository), then install the locked dependencies:

```bash
git clone https://github.com/erfantk25-lab/fastapi-docker-ml-serving.git
cd fastapi-docker-ml-serving
uv sync --all-extras
```

### 2. Check code quality and tests

Run the same checks used in CI:

```bash
uv run ruff check .
uv run pytest
```

### 3. Train the model

Train the model and generate its local artifacts:

```bash
uv run python -m churn.model
```

Training writes `outputs/model.joblib` and `outputs/metrics.json`.

## FastAPI

The API predicts customer churn using the trained model.

Start the API:

```bash
uv run uvicorn churn.api:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to test the endpoints.

| Endpoint | Purpose |
|---|---|
| `GET /health` | Checks model availability |
| `POST /predict` | Returns a churn prediction and probability |
| `GET /demo` | Serves the interactive browser demo with fictional customer inputs |

### Interactive browser demo

After training the model and starting the API, open [http://127.0.0.1:8000/demo](http://127.0.0.1:8000/demo). The page checks model availability, submits the form to `POST /predict`, and displays the predicted class and probability. It is also included in the Docker image because the runtime copies the complete `src/` directory.

The prefilled values are illustrative. Use fictional data only; this is an educational model demonstration, not a production decision tool.

<details>
<summary><strong>Regenerate the demo screenshots and GIF</strong></summary>

Install the optional tools, start the trained API, and capture the browser states:

```bash
uv pip install playwright pillow
uv run python -m churn.model
uv run uvicorn churn.api:app --reload
# In another terminal:
uv run python -m playwright install chromium
uv run python scripts/capture_demo.py
```

The script saves `docs/demo_input.png`, `docs/demo_prediction.png` and `docs/demo_prediction.gif`. It refuses to save a result if the live API/model is unhealthy or the prediction fails. CI also captures these files against the container started for its real API smoke test and commits updated captures to `main`.

</details>



### API tests

```bash
uv run pytest tests/test_api.py
```

## ✅ Data Validation

Pandera schema checks and statistical drift checks run before training in CI. Run schema validation locally:

```bash
uv run python validation/schema.py [path/to/file.csv]
```
If no file is given, `data/kundbas.csv` is used. For example, to validate a new delivery:

```bash
uv run python validation/schema.py data/kundbas_ny_leverans.csv
```

CI expects the reference dataset to pass, a known-invalid delivery to fail schema validation, and a drifted delivery to fail the drift gate. Any unexpected result blocks training.

## 📊 Model Performance

<div align="center">

| Evaluation | Value |
|---|---:|
| **Seed-42 ROC AUC** | **0.789** |
| 30-seed mean ROC AUC | 0.783 ± 0.020 |
| 30-seed range | 0.746–0.836 |
| CI minimum ROC AUC | 0.740 |
| Regression floor | 0.769 |

</div>

<div align="center">

<img src="docs/model_performance.svg" width="100%" alt="Visual summary of seed-42 ROC AUC, 30-seed mean and range, and CI quality gate" />

</div>

The seed-42 reference is stored in `config/model_baseline.json`; split variation is analysed in `analysis/seed_variance.py`. CI blocks candidates below 0.740 or more than 0.020 below the 0.789 reference.

Accuracy and threshold-specific precision, recall and F1 (thresholds 0.3–0.7) are recalculated on every training run. Generate a visual report from the current `outputs/metrics.json`:

```bash
uv run python scripts/render_metrics.py
```

This creates `docs/model_metrics.svg` with the actual metrics from that run. Do not treat the fixed reference AUC as a guarantee of future model performance.

## 📦 Model Versioning & Lineage

Every model that passes the CI quality gate is versioned as a traceable artifact linked to the exact code commit and dataset that produced it.

### How it works
1. **Metadata & Lineage Generation (`src/churn/model.py`):**
   When `uv run python -m churn.model` runs, it generates both the trained model (`outputs/model.joblib`) and a metadata file (`outputs/metrics.json`) containing:
   - **Evaluation metrics:** `roc_auc`, `accuracy`, and threshold-specific metrics (`precision`, `recall`, `f1`).
   - **Commit traceability:** `commit` (populated from `GITHUB_SHA` in GitHub Actions, or `"local"` when run locally).
   - **Data traceability:** `data_file` (`kundbas.csv`) and `data_sha256` (a 64-character SHA-256 hash of the dataset's exact contents).

2. **Gated Versioning in CI (`.github/workflows/ci.yml`):**
   - The `train` job uploads a temporary candidate artifact (`model-candidate-<sha>`, `retention-days: 1`).
   - The `evaluate` job downloads the candidate, writes the metrics and lineage table to the GitHub Actions **Job Summary**, and runs `uv run python -m churn.evaluate`.
   - **Only if the model passes the quality threshold** (`ROC AUC >= 0.74`) does CI publish the official versioned artifact `model-<sha>`.
   - The approved model is also registered in the MLflow Model Registry, see [Experiment Tracking & Model Registry](#-experiment-tracking--model-registry-mlflow).

3. **Automated Lineage Testing (`tests/test_model.py`):**
   The test `test_model_versioning_metadata` verifies that `model.joblib` and `metrics.json` are created with valid `commit`, `data_file`, `data_sha256`, and evaluation metric fields:

   ```bash
   uv run pytest tests/test_model.py
   ```

### Model Artifact Integrity

The pipeline verifies the integrity of the trained model using SHA-256 checksums.

After training, the pipeline saves the model as `outputs/model.joblib` and generates a corresponding `outputs/model.joblib.sha256` checksum file.

Before the model is used, the checksum is verified at the following stages:

- **Evaluation:** verifies the downloaded candidate model before evaluation.
- **Docker packaging:** verifies the approved model artifact before building the image.
- **Call-list generation:** verifies the model before scoring customers.
- **API startup:** verifies the model before loading it into the FastAPI service.

If the model is missing, its checksum is missing, or its contents no longer match the checksum, verification fails. The CI job stops, or the API rejects the model instead of loading it.

Automated tests cover valid artifacts, modified model files, missing files and API behaviour when integrity verification fails.

**Limitation:** This checksum mechanism detects changes when the saved checksum remains trustworthy. It does not independently authenticate the model and checksum if both are replaced.

## 🧪 Experiment Tracking & Model Registry (MLflow)

MLflow is optional; `outputs/metrics.json` and the evaluation gates remain the source of truth.

When `MLFLOW_TRACKING_URI` is set, `churn.model` logs parameters, evaluation metrics, dataset/commit lineage and the sklearn model to the `churn` experiment. After the quality gates pass, `churn.register` registers the model as `churn-model` and assigns the `champion` alias.

Run a local tracking server:

```bash
MLFLOW_TRACKING_URI=sqlite:///mlflow.db uv run python -m churn.model
MLFLOW_TRACKING_URI=sqlite:///mlflow.db uv run python -m churn.register
uv run mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). CI also uploads the tracking database as a workflow artifact for inspection. Each CI run currently starts with a fresh SQLite database, so persistent cross-run history requires a shared tracking server.

```bash
uv run pytest tests/test_tracking.py tests/test_register.py
```

<table>
  <tr>
    <td width="50%" align="center">
      <strong>CI experiment run</strong><br />
      <img src="docs/mlflow_ci_run.png" width="100%" alt="MLflow run logged by CI, with metrics, params, lineage tags and the registered model" />
    </td>
    <td width="50%" align="center">
      <strong>Model Registry</strong><br />
      <img src="docs/mlflow_registry_champion.png" width="100%" alt="churn-model in the MLflow Model Registry, with version 1 as champion" />
    </td>
  </tr>
</table>

## 🐳 Docker Packaging, Smoke Test & GHCR

The approved churn model and FastAPI service are packaged into a Docker image, verified with an automated smoke test, and published to GitHub Container Registry (`ghcr.io`).

### Build and run locally

Make sure the model has been trained first (`uv run python -m churn.model`), then build and start the container:
```bash
docker build -t churn-api:local .
docker run -d --name churn-test-service -p 8000:8000 churn-api:local
```

### Run the container smoke test

The smoke test (`tests/smoke_test.py`) polls `GET /health` until the container is ready and verifies that `POST /predict` returns a valid prediction (`0` or `1`) and probability (`0.0–1.0`):
```bash
uv run python tests/smoke_test.py http://localhost:8000
docker rm -f churn-test-service
```

### CI/CD & GHCR Publishing
In `.github/workflows/ci.yml`, the `package` job runs after `evaluate`:

1. Downloads the approved `model-<sha>` artifact.
2. Builds the Docker image and runs `tests/smoke_test.py` against the live container.
3. On pushes to `main`, publishes the verified image to `ghcr.io/erfantk25-lab/fastapi-docker-ml-serving/churn-api` with both the commit SHA and `latest` tags.

### 🚀 Docker Optimization & Resource Management

The multi-stage image uses production dependencies, a non-root `appuser`, a `/health` check and Buildx layer caching.

| Metric | Earlier build | Optimized build |
|---|---:|---:|
| Uncompressed image | ~620 MB | **~378 MB** |
| Build duration | 16 s | **11.3 s** |
| Change | — | **~39% smaller · ~30% faster** |

These are one-off measured build comparisons, not continuous performance guarantees.

## 🛡️ Statistical Data Drift & Safe Data Delivery (VG)

To prevent retraining on skewed or incomplete deliveries that pass static schema checks, `src/churn/drift.py` compares each incoming dataset with `data/kundbas.csv`.

| Drift gate | Failure condition |
|---|---|
| **Dataset volume** | Row count falls below 50% of the reference dataset |
| **Numeric feature shift** | Any raw numeric feature mean shifts by more than 0.50 standard deviations (`MAX_MEAN_SHIFT_STD = 0.50`) |
| **Unseen categories** | New values appear in `region` or `abonnemang` |
| **Target rate** | Churn rate (`avslutat`) shifts by more than 15 percentage points (`MAX_TARGET_DIFF = 0.15`) |

The CI `validate` job checks the reference dataset (expected: pass), a known drifted delivery (expected: fail the drift gate), and a new delivery. The drift scenario can also be run locally:

```bash
uv run python -m churn.drift data/kundbas_drift_leverans.csv data/kundbas.csv
uv run python -m pytest tests/test_data.py
```

## 📁 Project Structure

The repository is organised around the training package, validation, deployment and reproducible checks. Model outputs are generated locally or by CI and are not source files.

<details>
<summary><strong>Browse the full project tree</strong></summary>

```text
fastapi-docker-ml-serving/
├── .github/
│   ├── actions/setup-project/
│   └── workflows/
│       └── ci.yml
├── analysis/
│   └── seed_variance.py
├── assets/
│   └── erfan-customer-churn-mlops-banner.svg
├── config/
│   └── model_baseline.json
├── data/
│   ├── kundbas.csv
│   ├── kundbas_ny_leverans.csv
│   └── kundbas_drift_leverans.csv
├── docs/
│   ├── architecture.svg
│   ├── model_performance.svg
│   ├── model_metrics.svg
│   └── demo captures and MLflow evidence
├── k8s/
├── scripts/
│   ├── capture_demo.py
│   └── render_metrics.py
├── src/churn/
│   ├── api.py
│   ├── artifact_integrity.py
│   ├── data.py
│   ├── drift.py
│   ├── evaluate.py
│   ├── model.py
│   ├── regression_gate.py
│   ├── register.py
│   ├── score.py
│   ├── tracking.py
│   └── demo.html
├── tests/
├── validation/
│   └── schema.py
├── Dockerfile
├── pyproject.toml
├── README.md
└── uv.lock
```

</details>

Generated files such as `outputs/model.joblib`, `outputs/metrics.json` and `outputs/call_list.csv` are created by the pipeline. They are intentionally not presented as checked-in source files.

## 🎯 Engineering Scope & Project Status

This repository is an educational MLOps case study based on a collaborative course project. The original collaborators are credited below. The repository also documents an individual Kubernetes deployment/CD mini-project; it should not be read as a claim that every part of the original collaborative pipeline was built independently.

**Implemented and documented capabilities**
- [x] Reproducible Python environment with `uv` and a committed lockfile
- [x] Automated linting and tests across Python 3.11–3.13
- [x] Schema validation and statistical drift gates before training
- [x] Model evaluation, baseline regression gate and artifact lineage
- [x] SHA-256 integrity verification at evaluation, packaging and API startup
- [x] Optional MLflow experiment tracking and model registration
- [x] FastAPI prediction service and browser demo
- [x] Docker build, live-container smoke test and GHCR publishing
- [x] Kubernetes manifests, rollout checks and deployment documentation

<details>
<summary><strong>Potential next improvements</strong></summary>

- [ ] Compare Logistic Regression with at least one tree-based baseline using the same split strategy
- [ ] Add calibration and threshold-selection analysis tied to the operational cost of false positives/negatives
- [ ] Use a persistent shared MLflow tracking backend for cross-run history
- [ ] Add a deployment runbook with a verified rollback example for a fresh environment

These are improvement opportunities, not claims that the current pipeline is broken. Model quality numbers are dataset- and split-specific and should be re-evaluated when the data or feature pipeline changes.

</details>

## 👥 Collaborators & Attribution

The original course project was collaboratively developed with:
- [Lilit Ajoyan](https://github.com/LAjoyan)
- [Erfan Tahmasebi](https://github.com/erfantk25-lab)
- [Leo Lindqvist Kröhnert](https://github.com/LeoLindqvist123)
- [Josefin Lesley](https://github.com/Josefin3647)

The Kubernetes deployment/CD mini-project is documented separately below as an individual extension. The original team repository and collaborators remain credited.

---

## ☸️ Kubernetes Deployment & CD — Individual Mini-Project

This extension documents deployment to local `kind` and the course cluster.

- **Immutable releases:** Kubernetes manifests pin images to the full commit SHA.
- **Multi-architecture images:** CI builds `linux/amd64` and `linux/arm64` images with QEMU and Buildx.
- **Controlled rollout:** two replicas use `RollingUpdate` with `maxUnavailable: 0` and `maxSurge: 1`; readiness and liveness probes call `/health`.
- **Runtime controls:** resource requests/limits and a restricted, non-root container security context.
- **Deployment gate:** the CD job runs on pushes to `main`, uses the `production` GitHub Environment for approval and verifies rollout completion.
- **Operations:** validate schema and drift before training, gate releases on model quality and roll back unhealthy deployments with `kubectl rollout undo`.

The course-cluster configuration and namespace are specific to the original learning environment. Adapt them before deploying to another cluster.

### AI Usage Disclosure
AI tools were used as a sounding board to structure Kubernetes manifests (`deployment.yaml`, `service.yaml`) within `student-quota`, diagnose the `aarch64` vs `x86_64` architecture mismatch (`exec format error`) and configure multi-arch Buildx builds in GitHub Actions, and refine the documentation. All configurations, rollouts, and rollbacks were tested and verified in both `kind` and the course cluster.