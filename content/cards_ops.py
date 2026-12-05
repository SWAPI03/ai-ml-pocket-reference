from common import E

C = 'ops'
CARDS = [
E(C, "What MLOps is",
  "Practices to build, deploy, monitor and update ML models reliably.",
  k="mlops lifecycle devops continuous training maturity",
  w="MLOps applies DevOps ideas (version control, automation, CI/CD, monitoring) to ML, where the data and the model change as well as the code.",
  h="Lifecycle: collect and version data, experiment and track runs, build training pipelines, evaluate, register models, deploy, monitor for drift, retrain. Maturity grows from manual notebooks to automated pipelines with continuous training.",
  u="Any model that has to stay useful in production, not just score well once.",
  x=r'''
code change -> CI runs tests -> pipeline retrains
-> eval gate (F1 >= current model) -> register model
-> deploy container -> monitor drift -> trigger retraining
''',
  q="How is MLOps different from DevOps?",
  a="ML systems depend on data and trained models as well as code, so you also version data and models, track experiments, validate data and monitor for drift. A model can fail silently when the data changes even though the code didn't."),

E(C, "Experiment tracking with MLflow",
  "Log parameters, metrics, artifacts and code version for every run, so results are comparable.",
  k="mlflow experiment tracking runs dagshub autolog",
  w="MLflow Tracking records runs inside experiments, and its UI compares them. MLflow also offers a model registry and model serving.",
  h="Log hyperparameters, metrics per epoch, the git commit, the data version, plots and the model file. Autologging covers Keras, scikit-learn and XGBoost. A remote tracking server (or DagsHub) lets a team share runs.",
  u="Comparing dozens of training runs, prompts or models in one table.",
  x=r'''
import mlflow
mlflow.set_experiment('cve-severity')
with mlflow.start_run(run_name='model-a-prompt-v2'):
    mlflow.log_params({'model': 'model-a', 'temperature': 0})
    mlflow.log_metric('macro_f1', 0.71)
    mlflow.log_artifact('confusion_matrix.png')
''',
  q="Why not just keep results in a spreadsheet?",
  a="Manual logging is error-prone and loses context. Tracking ties every metric to the exact parameters, code commit, data version and saved model, so any result can be reproduced and compared."),

E(C, "Data versioning with DVC",
  "Version large data and models alongside git without putting them in git.",
  k="dvc data version control remote s3 pipeline dvc.yaml",
  w="DVC stores small .dvc pointer files (content hashes) in git and keeps the actual data in a cache or remote storage (S3, Google Drive, a local folder).",
  h="dvc add tracks a file; git commits the pointer; dvc push uploads the data; dvc pull or checkout restores the exact version for a commit. dvc.yaml defines pipeline stages with their dependencies and outputs, and dvc repro reruns only the stages whose inputs changed.",
  u="Reproducing a model trained on last month's data, and sharing datasets across a team.",
  x=r'''
dvc init
dvc add data/raw.csv                   # creates data/raw.csv.dvc
git add data/raw.csv.dvc .gitignore
git commit -m "Track raw data"
dvc remote add -d store s3://my-bucket/dvc
dvc push
''',
  q="Why not commit datasets directly to git?",
  a="Git is built for text diffs, so large binary files bloat the repository and slow every clone. DVC keeps git small (only hashes) while still pinning the exact data version to each commit."),

E(C, "Reproducibility",
  "Same code, data, environment and seed should give the same result.",
  k="reproducibility seed random_state determinism requirements lock",
  w="Reproducibility needs pinned dependencies, versioned data, fixed random seeds, recorded configs and deterministic splits.",
  h="Pin package versions (requirements.txt or a lock file), use Docker for the OS layer, set seeds in Python, NumPy and TensorFlow, save the config with each run, and record the git commit. GPU operations can still be non-deterministic unless you enable deterministic ops. Report results across several seeds.",
  u="Any result you'll defend in an interview or a report.",
  x=r'''
import tensorflow as tf
tf.keras.utils.set_random_seed(42)          # Python, NumPy and TF in one call
tf.config.experimental.enable_op_determinism()   # deterministic GPU ops, slower
''',
  q="A teammate can't reproduce your score. What do you check?",
  a="Package versions, the data version and preprocessing, the split and its seed, GPU non-determinism, config differences, and whether the score came from the same evaluation code. That's why you log all of these with every run."),

E(C, "CI/CD for ML",
  "Automatically test, build and deploy on every change.",
  k="ci cd continuous integration deployment github actions pipeline evaluation gate",
  w="Continuous integration runs tests and checks on every push or pull request. Continuous delivery or deployment builds and ships the artifact. ML adds data checks, model evaluation gates and continuous training.",
  h="A typical GitHub Actions pipeline: install dependencies, lint, run unit tests (pytest), validate data, train or load a model, check its metrics against a threshold, build a Docker image, push it, deploy. Secrets go in the repository's encrypted secrets, never in the code.",
  u="Every team ML repository: tests on each pull request and automated deployments.",
  x=r'''
# .github/workflows/ci.yml
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: pip install -r requirements.txt
      - run: pytest -q
''',
  q="What would you test in an ML project's CI?",
  a="Unit tests for data processing and feature code, schema and data-quality checks, a leakage check (no overlap between splits), a quick training smoke test on a tiny sample, and an evaluation gate so a worse model can't be deployed."),

E(C, "Docker: images and containers",
  "Package code, dependencies and runtime into an image that runs the same everywhere.",
  k="docker image container layer dockerfile vm virtual machine",
  w="An image is a read-only template built from a Dockerfile; a container is a running instance of an image. Images are built from cached layers.",
  h="Order Dockerfile steps from least to most frequently changing (copy requirements and install them before copying the code) to reuse cached layers. Use slim base images and a .dockerignore, and never bake secrets into an image; pass them as environment variables when the container runs.",
  u="Shipping a model API so it runs the same on a laptop, a cloud VM, Hugging Face Spaces or Kubernetes.",
  x=r'''
Image = recipe (like a class); container = running instance (like an object)
One image -> many identical containers (horizontal scaling)
''',
  q="Docker container vs virtual machine?",
  a="A container shares the host's OS kernel and isolates processes, so it starts in seconds and is lightweight. A VM runs a full guest OS on a hypervisor, which is heavier but more strongly isolated."),

E(C, "Model serving: batch vs real-time",
  "Expose a model through an API, or run it on a schedule.",
  k="model serving inference online batch streaming api latency fastapi tf serving bentoml vllm",
  w="Real-time (online) inference answers each request in milliseconds through a REST or gRPC API. Batch inference scores large datasets periodically. Streaming inference scores events as they arrive.",
  h="Load the model once at startup, validate input with a schema, return predictions with the model version, log inputs and outputs for monitoring, and add a health endpoint. Scale out with more containers behind a load balancer. Common tools: FastAPI, TF Serving, BentoML, and vLLM for LLMs.",
  u="Fraud checks, recommendations, search ranking and chat backends.",
  x=r'''
Batch:     nightly churn scores for every customer -> table
Real-time: fraud score at payment time             -> must reply in under 100 ms
LLM:       tokens streamed back to the user as they're generated
''',
  q="Batch or real-time inference for a fraud model?",
  a="Real-time, because the decision has to be made before the payment completes. Batch works when predictions can be computed in advance (daily churn scores or recommendations), which is cheaper and simpler."),

E(C, "Model registry",
  "A catalogue of model versions with their metrics, lineage and stage.",
  k="model registry versioning champion challenger rollback mlflow",
  w="A registry (MLflow Model Registry, SageMaker, Vertex AI) stores each model version with its metrics, training run and data, and marks which version serves production.",
  h="Deployment loads 'the production model' from the registry instead of a file path. Promotion is gated by evaluation, and rollback means pointing back to the previous version.",
  u="Teams with several models and frequent retraining.",
  x=r'''
mlflow.register_model('runs:/<run_id>/model', 'cve-severity')
# later, load whichever version has the 'champion' alias
model = mlflow.pyfunc.load_model('models:/cve-severity@champion')
''',
  q="How do you roll back a bad model?",
  a="Point serving back to the previous registered version (or move the alias back), since the registry keeps it with its metrics and artifacts, then investigate what went wrong."),

E(C, "Monitoring and drift",
  "Watch live data and predictions for changes that degrade the model.",
  k="data drift concept drift covariate shift psi ks test evidently monitoring",
  w="Data drift (covariate shift): the input distribution changes. Concept drift: the relationship between inputs and the label changes. Label shift: the class proportions change.",
  h="Monitor input feature distributions (PSI, KS test), the prediction distribution, data quality (nulls, ranges), latency and errors, and true performance once labels arrive. Alert on thresholds, then investigate or retrain. Tools: Evidently, and Prometheus with Grafana dashboards.",
  u="Fraud patterns shift after a new attack, new malware families appear, and user behaviour changes after a product launch.",
  x=r'''
PSI = Σ (actual% − expected%) × ln(actual% / expected%)
Rule of thumb: below 0.1 stable, 0.1 to 0.25 moderate shift, above 0.25 significant shift
''',
  q="How do you detect concept drift when labels arrive late?",
  a="Use proxies first: input drift, shifts in the prediction distribution, falling confidence, business metrics. When labels arrive, measure real performance on recent time windows and compare it with the baseline."),

E(C, "Kubernetes",
  "Orchestrate containers: scheduling, scaling, self-healing and rolling updates.",
  k="kubernetes k8s pod deployment service hpa kubectl eks probes",
  w="A pod runs one or more containers. A Deployment keeps N replicas of a pod running and handles rolling updates. A Service gives the pods a stable address. A HorizontalPodAutoscaler scales replicas on CPU or custom metrics.",
  h="You declare the desired state in YAML, and controllers keep reality matching it. Resource requests and limits guide the scheduler. Liveness and readiness probes restart unhealthy pods or take them out of rotation.",
  u="Serving models at scale on managed clusters (EKS, GKE, AKS).",
  x=r'''
kubectl apply -f deployment.yaml
kubectl get pods -o wide
kubectl logs deploy/cve-api -f
kubectl scale deploy/cve-api --replicas=3
kubectl rollout status deploy/cve-api
kubectl rollout undo deploy/cve-api
''',
  q="Liveness probe vs readiness probe?",
  a="Liveness checks whether the container is alive; failing it restarts the container. Readiness checks whether it can serve traffic; failing it removes the pod from the Service without restarting it, for example while a model is still loading."),

E(C, "Feature stores and training-serving skew",
  "Compute features once and serve them the same way for training and production.",
  k="feature store feast training serving skew point in time join online offline",
  w="A feature store (Feast, Tecton, SageMaker Feature Store) has an offline store for training and an online store for low-latency serving.",
  h="It prevents training-serving skew (features computed differently in the notebook and in production), supports point-in-time correct joins (no future data leaks into training) and lets teams reuse features.",
  u="Large organisations with many models sharing features like 'user's transactions in the last 24 hours'.",
  x=r'''
Training: get_historical_features(entity_df with timestamps) -> point-in-time join
Serving:  get_online_features(user_id=42) -> {'txn_count_24h': 7}
''',
  q="What is training-serving skew?",
  a="When features or preprocessing differ between training and production, so the model sees different inputs from the ones it learned on and quietly underperforms. Shared feature code, pipelines and feature stores prevent it."),

E(C, "Testing ML systems",
  "Test code, data and models: unit tests, data validation, behavioural tests.",
  k="testing pytest data validation great expectations pandera invariance slice tests",
  w="Code tests check functions (pytest). Data tests check schema, ranges and nulls (Pandera, Great Expectations). Model tests check minimum performance, invariances and known cases.",
  h="Examples: no overlap between train and test ids; the label distribution stays within an expected range; predictions have the right shape and valid probabilities; sentiment doesn't flip when you change a name (invariance); every important slice of data (each class, each client) meets a minimum score.",
  u="Production ML pipelines, where data and leakage tests catch failures that accuracy alone hides.",
  x=r'''
def test_no_group_overlap(splits):
    train_groups = set(splits.train.customer_id)
    test_groups = set(splits.test.customer_id)
    assert train_groups.isdisjoint(test_groups)

def test_probabilities_valid(model, X_small):
    p = model.predict(X_small)
    assert ((p >= 0) & (p <= 1)).all()
''',
  q="How do you test an ML model beyond accuracy?",
  a="Slice-based evaluation, invariance and directional tests, calibration checks, robustness to noise, known edge cases, and data-quality and leakage tests in the pipeline."),

E(C, "Prometheus and Grafana",
  "Collect time-series metrics from services and show them on dashboards with alerts.",
  k="prometheus grafana metrics promql dashboard alerting observability",
  w="Prometheus scrapes metrics from a /metrics endpoint at regular intervals and stores them as time series, queried with PromQL. Grafana builds dashboards and alerts on top.",
  h="For an ML API, export request counts, latency histograms, the error rate, the prediction distribution and the model version. Alert when p95 latency or the error rate crosses a threshold, or when the prediction mix shifts.",
  u="Monitoring a deployed model service.",
  x=r'''
from prometheus_client import Counter, Histogram
PREDICTIONS = Counter('predictions_total', 'Predictions served', ['label'])
LATENCY = Histogram('predict_latency_seconds', 'Prediction latency')
# PromQL, p95 latency over 5 minutes:
# histogram_quantile(0.95, rate(predict_latency_seconds_bucket[5m]))
''',
  q="Which metrics would you put on an ML service dashboard?",
  a="Traffic, latency (p50 and p95), error rate, saturation (CPU, GPU, memory), plus ML-specific ones: the prediction distribution, input drift scores, the model version, and live accuracy once labels arrive."),
]
