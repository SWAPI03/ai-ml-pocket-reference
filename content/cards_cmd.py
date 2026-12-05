from common import E

C = 'cmd'
CARDS = [
E(C, "Python environments and packages",
  "Create isolated environments and pin dependencies.",
  k="venv virtualenv pip conda uv requirements.txt freeze environment install",
  u="Every project: one environment per project avoids version clashes.",
  x=r'''
python -m venv .venv
.venv\Scripts\activate             # Windows
source .venv/bin/activate          # Linux / macOS
pip install -r requirements.txt
pip freeze > requirements.txt      # pin exact versions
pip list --outdated
conda create -n ml python=3.12 && conda activate ml
uv venv && uv pip install -r requirements.txt     # fast alternative
''',
  q="Why use a virtual environment?",
  a="Each project gets its own package versions, so upgrading a library for one project can't break another, and requirements.txt recreates the exact setup elsewhere.",
  p="Never commit .venv; add it to .gitignore."),

E(C, "Linux essentials",
  "File, search and text commands for every server.",
  k="linux bash shell ls cd grep find tail head wc chmod curl export cat",
  u="Working on servers, containers and cloud VMs.",
  x=r'''
ls -lah                        # list files with sizes
cd ~/projects && pwd
mkdir -p data/raw
cp -r src backup/ ; mv a.txt b.txt ; rm -r tmp/
head -20 data.csv ; tail -f train.log
grep -rn "TODO" src/           # search recursively, show line numbers
find . -name "*.csv" -size +100M
wc -l data.csv                 # count lines
chmod +x run.sh
curl -s localhost:8000/health
export OPENAI_API_KEY=...      # environment variable for this shell
''',
  q="How do you follow a training log live on a remote server?",
  a="tail -f train.log, with training running inside tmux or under nohup so it survives a dropped SSH session."),

E(C, "Processes, GPU and remote machines",
  "Check GPU memory, stop stuck jobs, and keep training alive after logout.",
  k="nvidia-smi htop ps kill nohup tmux ssh scp df du gpu memory out of memory oom",
  u="Training on servers and cloud GPUs.",
  x=r'''
nvidia-smi                          # GPU memory and utilisation
watch -n 1 nvidia-smi
htop                                # CPU and RAM per process
ps aux | grep python ; kill -9 <pid>
df -h ; du -sh *                    # disk space
nohup python train.py > train.log 2>&1 &
tmux new -s train                   # detach: Ctrl+b then d ; reattach: tmux attach -t train
ssh user@host
scp model.keras user@host:~/models/
''',
  q="Training crashes with a GPU out-of-memory error. What do you do?",
  a="Check nvidia-smi for other processes, reduce the batch size or input size, enable mixed precision, use gradient accumulation, free models held in notebook memory, and in TensorFlow enable memory growth so it doesn't grab all GPU memory up front."),

E(C, "Docker commands",
  "Build, run, inspect and clean up containers.",
  k="docker build run ps logs exec stop rm images prune push tag port",
  u="Packaging and running model services anywhere.",
  x=r'''
docker build -t model-api:0.1 .
docker images
docker run -d -p 8000:8000 --env-file .env --name api model-api:0.1
docker ps                      # running containers (-a for all)
docker logs -f api
docker exec -it api bash
docker stop api && docker rm api
docker system prune            # remove unused data
docker tag model-api:0.1 <user>/model-api:0.1 && docker push <user>/model-api:0.1
''',
  q="What does -p 8000:8000 mean?",
  a="Map port 8000 on the host to port 8000 in the container (host:container), so localhost:8000 reaches the app.",
  p="Inside the container the app must listen on 0.0.0.0, not 127.0.0.1, or the port mapping can't reach it."),

E(C, "Dockerfile for an ML API",
  "A small, cache-friendly Dockerfile for a FastAPI model service.",
  k="dockerfile from workdir copy run cmd expose dockerignore python slim",
  u="Shipping any Python model service.",
  x=r'''
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# .dockerignore
.venv
__pycache__
.git
data/
.env
''',
  q="Why copy requirements.txt before the rest of the code?",
  a="Docker caches each layer. Installing dependencies before copying the code means a code change doesn't invalidate the slow pip install layer, so rebuilds take seconds.",
  p="Hugging Face Docker Spaces expect port 7860 by default; use it, or set app_port in the Space's README metadata."),

E(C, "docker compose",
  "Run several containers (an API plus a database) together.",
  k="docker compose multi-container services yaml up down",
  u="Running an API with a vector database, Redis or an MLflow server locally or on one host.",
  x=r'''
# compose.yaml
services:
  api:
    build: .
    ports: ["8000:8000"]
    env_file: .env
    depends_on: [chroma]
  chroma:
    image: chromadb/chroma
    ports: ["8001:8000"]

docker compose up -d --build
docker compose logs -f api
docker compose down
''',
  q="How do containers in one compose file talk to each other?",
  a="Compose puts them on a shared network where each service name is a hostname, so the API reaches the database at http://chroma:8000 (the container port), not localhost."),

E(C, "DVC commands",
  "Track data, define pipeline stages, reproduce results.",
  k="dvc add push pull repro stage dag metrics exp remote",
  u="Versioning datasets and models next to git.",
  x=r'''
dvc init
dvc add data/raw.csv
dvc remote add -d store s3://bucket/path
dvc push   /   dvc pull
dvc stage add -n train -d src/train.py -d data/clean.csv \
    -o models/model.keras python src/train.py
dvc repro                  # rerun only the stages whose inputs changed
dvc dag                    # show the pipeline graph
dvc metrics show
dvc exp show
''',
  q="What does dvc repro do?",
  a="It reads dvc.yaml, compares the hashes of each stage's dependencies with dvc.lock, reruns only the stages whose inputs changed, and updates dvc.lock."),

E(C, "MLflow commands",
  "Track runs, compare them in the UI, serve a registered model.",
  k="mlflow ui autolog log_param log_metric log_artifact models serve search_runs",
  u="Experiment tracking on any project.",
  x=r'''
mlflow ui --port 5000                       # then open http://localhost:5000
import mlflow
mlflow.autolog()                            # Keras, scikit-learn, XGBoost
with mlflow.start_run():
    mlflow.log_param('lr', 1e-3)
    mlflow.log_metric('val_f1', 0.84, step=epoch)
    mlflow.log_artifact('report.html')
mlflow.search_runs(order_by=['metrics.val_f1 DESC']).head()
mlflow models serve -m 'models:/fraud-model@champion' -p 5001
''',
  q="What does autolog capture?",
  a="For supported libraries it logs parameters, training metrics, the model and some artifacts automatically, without manual log calls."),

E(C, "FastAPI model service",
  "Serve a model as a typed REST API with automatic docs.",
  k="fastapi uvicorn pydantic api endpoint rest serving health",
  u="Real-time model serving and backends for LLM apps.",
  x=r'''
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
model = load_model()                 # load once, at startup

class Request(BaseModel):
    text: str

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/predict')
def predict(req: Request):
    return {'label': model.predict([req.text])[0], 'model_version': 'v3'}

# run: uvicorn app.main:app --reload      interactive docs at /docs
''',
  q="Why FastAPI over Flask for ML serving?",
  a="Requests are validated with Pydantic types, OpenAPI docs are generated at /docs, async support suits I/O-heavy calls such as LLM APIs, and it's fast, all with little code.",
  p="Don't load the model inside the endpoint, or it reloads on every request."),

E(C, "pandas: load and inspect",
  "The first five minutes with any dataset.",
  k="pandas read_csv head info describe value_counts isna duplicated loc iloc dtypes",
  u="Starting any analysis or modelling task.",
  x=r'''
import pandas as pd
df = pd.read_csv('data.csv', parse_dates=['date'])
df.shape ; df.head() ; df.info() ; df.describe(include='all')
df['label'].value_counts(normalize=True)
df.isna().sum()
df.duplicated().sum()
df.nunique()
df.loc[df['amt'] > 1000, ['id', 'amt']]     # by label
df.iloc[:5, :3]                             # by position
''',
  q="loc vs iloc?",
  a="loc selects by labels (index labels and column names) and includes the end of a slice; iloc selects by integer position and excludes the end."),

E(C, "pandas: cleaning",
  "Fix duplicates, missing values, types and messy strings.",
  k="pandas dropna fillna drop_duplicates astype to_numeric str rename dt clean",
  u="Every real dataset.",
  x=r'''
df = df.drop_duplicates()
df['age'] = df['age'].fillna(df['age'].median())
df = df.dropna(subset=['label'])
df['city'] = df['city'].str.strip().str.title()
df['amt'] = pd.to_numeric(df['amt'], errors='coerce')   # bad values -> NaN
df = df.rename(columns={'Amt': 'amt'})
df['is_high'] = (df['amt'] > 1000).astype(int)
df['month'] = df['date'].dt.month
''',
  q="What does errors='coerce' do in pd.to_numeric?",
  a="It turns values that can't be parsed into NaN instead of raising an error, so you can count and handle them.",
  p="Chained assignment like df[df.a > 0]['b'] = 1 may not change df. Use df.loc[df.a > 0, 'b'] = 1."),

E(C, "pandas: groupby, merge and reshape",
  "Aggregate, join and pivot: the SQL of pandas.",
  k="pandas groupby agg transform merge join pivot_table melt sort_values",
  u="Feature engineering and analysis.",
  x=r'''
df.groupby('city')['amt'].agg(['mean', 'sum', 'count'])
df.groupby(['city', 'month']).agg(total=('amt', 'sum'), n=('id', 'count')).reset_index()
df['city_avg'] = df.groupby('city')['amt'].transform('mean')     # aligned to rows
pd.merge(orders, users, on='user_id', how='left', validate='many_to_one')
df.pivot_table(index='city', columns='month', values='amt', aggfunc='sum', fill_value=0)
df.melt(id_vars='id', var_name='store', value_name='price')      # wide -> long
df.sort_values('amt', ascending=False).head(10)
''',
  q="agg vs transform in groupby?",
  a="agg returns one row per group (a summary). transform returns a result aligned to the original rows, such as each row's group mean, which is handy for features like 'amount vs the city average'.",
  p="validate='many_to_one' in merge catches duplicate keys that would silently multiply rows."),

E(C, "NumPy essentials",
  "Arrays, shapes, axes, broadcasting and masks.",
  k="numpy array reshape axis broadcasting mask where concatenate argmax random seed",
  u="Every numerical step in ML code.",
  x=r'''
import numpy as np
a = np.arange(12).reshape(3, 4)     # shape (3, 4)
a.sum(axis=0)                       # column sums -> shape (4,)
a.sum(axis=1)                       # row sums    -> shape (3,)
a.mean() ; a.std() ; a.argmax(axis=1)
b = a - a.mean(axis=0)              # broadcasting: (3, 4) - (4,)
a[a > 5]                            # boolean mask
np.where(a > 5, 1, 0)
np.concatenate([a, a], axis=0).shape   # (6, 4)
x = np.array([1, 2, 3]); x[:, None].shape   # (3, 1): add an axis
rng = np.random.default_rng(42); rng.normal(size=3)
''',
  q="What is broadcasting?",
  a="NumPy stretches arrays with size-1 or missing dimensions to match shapes, aligning from the right. So a (3, 4) array minus a (4,) array subtracts the vector from every row without copying data.",
  p="axis=0 collapses the rows and gives one result per column; it's easy to mix up."),

E(C, "scikit-learn: Pipeline and ColumnTransformer",
  "Bundle preprocessing and model so nothing leaks and deployment is one object.",
  k="sklearn pipeline columntransformer simpleimputer standardscaler onehotencoder joblib",
  u="Every tabular model.",
  x=r'''
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
num = ['age', 'amt'] ; cat = ['city', 'device']
pre = ColumnTransformer([
    ('num', Pipeline([('imp', SimpleImputer(strategy='median')),
                      ('sc', StandardScaler())]), num),
    ('cat', OneHotEncoder(handle_unknown='ignore'), cat)])
pipe = Pipeline([('pre', pre), ('clf', LogisticRegression(max_iter=1000))])
pipe.fit(X_tr, y_tr) ; pipe.score(X_te, y_te)
import joblib ; joblib.dump(pipe, 'model.joblib')
''',
  q="Why use a Pipeline?",
  a="Preprocessing is fitted only on the training folds during cross-validation (no leakage), the same transforms run at prediction time, and you save and deploy one object."),

E(C, "scikit-learn: evaluation and tuning",
  "Classification reports, confusion matrices and cross-validated search.",
  k="sklearn classification_report confusion_matrix f1_score roc_auc_score gridsearchcv cross_val_score",
  u="Measuring and tuning any model.",
  x=r'''
from sklearn.metrics import classification_report, confusion_matrix, f1_score
print(classification_report(y_te, pred, digits=3))
confusion_matrix(y_te, pred)                 # rows = true, columns = predicted
f1_score(y_te, pred, average='macro')
from sklearn.model_selection import GridSearchCV
gs = GridSearchCV(pipe, {'clf__C': [0.1, 1, 10]}, cv=5, scoring='f1_macro', n_jobs=-1)
gs.fit(X_tr, y_tr)
gs.best_params_, gs.best_score_
''',
  q="How do you refer to a pipeline step's parameter in GridSearchCV?",
  a="stepname__parameter, with two underscores, for example 'clf__C' or 'pre__num__imp__strategy'."),

E(C, "Keras: build, compile, fit",
  "The functional API from input to prediction.",
  k="keras tensorflow functional api sequential compile fit evaluate predict summary model",
  u="Any deep learning model in TensorFlow.",
  x=r'''
import tensorflow as tf
inputs = tf.keras.Input(shape=(128, 128, 1))
x = tf.keras.layers.Conv2D(32, 3, padding='same', activation='relu')(inputs)
x = tf.keras.layers.MaxPooling2D()(x)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
outputs = tf.keras.layers.Dense(5, activation='softmax')(x)
model = tf.keras.Model(inputs, outputs)
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.summary()
history = model.fit(ds_tr, validation_data=ds_va, epochs=30, callbacks=callbacks)
model.evaluate(ds_te) ; model.predict(x_new)
''',
  q="Sequential vs functional API?",
  a="Sequential is a simple stack with one input and one output. The functional API builds a graph, so it supports multiple inputs or outputs, skip connections and shared layers."),

E(C, "Keras callbacks",
  "Stop early, save the best model, adapt the learning rate, log progress.",
  k="callbacks earlystopping modelcheckpoint reducelronplateau tensorboard csvlogger",
  u="Almost every training run.",
  x=r'''
callbacks = [
  tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
  tf.keras.callbacks.ModelCheckpoint('best.keras', monitor='val_loss', save_best_only=True),
  tf.keras.callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=2),
  tf.keras.callbacks.TensorBoard(log_dir='logs'),
  tf.keras.callbacks.CSVLogger('history.csv')]
# view: tensorboard --logdir logs
''',
  q="What does restore_best_weights do?",
  a="When early stopping triggers, it reloads the weights from the epoch with the best monitored value instead of keeping the last epoch's weights."),

E(C, "tf.data input pipelines",
  "Fast input pipelines: map, cache, shuffle, batch, prefetch.",
  k="tf.data dataset map cache shuffle batch prefetch autotune image_dataset_from_directory pipeline",
  u="Keeping the GPU fed during training.",
  x=r'''
AUTOTUNE = tf.data.AUTOTUNE
ds_tr = tf.keras.utils.image_dataset_from_directory(
    'data/train', image_size=(224, 224), batch_size=32, seed=42)

ds = (tf.data.Dataset.from_tensor_slices((X, y))
      .map(preprocess, num_parallel_calls=AUTOTUNE)
      .cache()                                   # after expensive, fixed steps
      .shuffle(10_000, seed=42)
      .batch(64)
      .map(augment, num_parallel_calls=AUTOTUNE) # random augmentation after cache
      .prefetch(AUTOTUNE))
''',
  q="Why prefetch?",
  a="It prepares the next batch on the CPU while the GPU trains on the current one, so the GPU isn't left waiting for data.",
  p="Cache before random augmentation, or every epoch sees the same 'random' images."),

E(C, "Saving and loading models",
  "Persist Keras, scikit-learn and XGBoost models correctly.",
  k="save load model.keras savedmodel export weights joblib pickle xgboost save_model",
  u="Deployment and reproducibility.",
  x=r'''
model.save('model.keras')                         # Keras 3 format
model = tf.keras.models.load_model('model.keras')
model.export('saved_model_dir')                   # SavedModel for TF Serving
model.save_weights('w.weights.h5') ; model.load_weights('w.weights.h5')
import joblib
joblib.dump(pipe, 'pipe.joblib') ; pipe = joblib.load('pipe.joblib')
xgb_model.save_model('xgb.json')
''',
  q="Why save the whole scikit-learn Pipeline rather than just the model?",
  a="The pipeline holds the fitted preprocessing (imputer, scaler, encoder), so production predictions use exactly the same transforms as training.",
  p="Only load pickle or joblib files you trust: unpickling can run arbitrary code."),

E(C, "GPU setup and mixed precision in TensorFlow",
  "Check the GPU, stop TensorFlow grabbing all memory, train faster in mixed precision.",
  k="tensorflow gpu memory growth mixed precision float16 list_physical_devices wsl windows",
  u="Faster training on modern GPUs.",
  x=r'''
tf.config.list_physical_devices('GPU')
for gpu in tf.config.list_physical_devices('GPU'):
    tf.config.experimental.set_memory_growth(gpu, True)
tf.keras.mixed_precision.set_global_policy('mixed_float16')
# keep the final layer in float32 for a stable softmax
out = tf.keras.layers.Dense(5, activation='softmax', dtype='float32')(x)
''',
  q="What is mixed precision training?",
  a="Computing in float16 (or bfloat16) while keeping master weights in float32. It roughly halves activation memory and speeds up GPUs with tensor cores. Loss scaling stops float16 gradients from underflowing, and Keras handles it inside fit().",
  p="Native GPU support for TensorFlow on Windows ended after version 2.10; use WSL2 for GPU training on Windows."),

E(C, "Hugging Face: pipelines, tokenizers, Hub",
  "Use pretrained models in a few lines.",
  k="hugging face transformers pipeline autotokenizer hub attention_mask input_ids huggingface-cli",
  u="Quick baselines for text, vision and audio tasks.",
  x=r'''
from transformers import pipeline, AutoTokenizer
clf = pipeline('sentiment-analysis')
clf('This patch fixed the crash')
summarizer = pipeline('summarization', model='facebook/bart-large-cnn')
tok = AutoTokenizer.from_pretrained('bert-base-uncased')
enc = tok(['SQL injection in login', 'XSS'], padding=True, truncation=True,
          max_length=16, return_tensors='np')
enc['input_ids'].shape          # (2, longest length in the batch)
enc['attention_mask']           # 1 = real token, 0 = padding
# huggingface-cli login ; huggingface-cli download <repo_id>
''',
  q="What is the attention mask?",
  a="A 0/1 array marking real tokens (1) and padding (0). Sequences in a batch are padded to the same length, and the mask tells the model to ignore the padded positions, so 'XSS' padded to the longer sentence's length still gets the right representation."),

E(C, "Calling an LLM API",
  "Send messages, read the answer and the token usage; the same pattern works for local models.",
  k="openai api chat completions messages system user temperature usage tokens ollama base_url api key",
  u="Any LLM feature.",
  x=r'''
from openai import OpenAI
client = OpenAI()                      # reads OPENAI_API_KEY from the environment
resp = client.chat.completions.create(
    model='gpt-4.1-mini',
    messages=[{'role': 'system', 'content': 'You are a security analyst.'},
              {'role': 'user', 'content': 'Explain CVE-2021-44228 in 3 lines.'}],
    temperature=0)
print(resp.choices[0].message.content)
print(resp.usage.prompt_tokens, resp.usage.completion_tokens)
# Ollama serves the same API locally:
local = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')
''',
  q="How do you keep API keys out of your repository?",
  a="Load them from environment variables or a .env file (python-dotenv) listed in .gitignore, use a secrets manager or CI secrets in deployment, and rotate any key that was ever committed."),

E(C, "RAG in code: LangChain + Chroma",
  "Load, chunk, embed, store and retrieve in a few lines.",
  k="langchain chroma retriever document loader text splitter embeddings rag code",
  u="Prototyping retrieval-augmented generation.",
  x=r'''
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
docs = DirectoryLoader('docs', glob='**/*.md', loader_cls=TextLoader).load()
chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
emb = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
db = Chroma.from_documents(chunks, emb, persist_directory='vector_db')
retriever = db.as_retriever(search_kwargs={'k': 5})
retriever.invoke('remote code execution in a logging library')
''',
  q="What does the retriever return?",
  a="A list of Document objects (chunk text plus metadata) ranked by similarity to the query, which you then put into the prompt.",
  p="LangChain package names change often; match the versions in your requirements."),

E(C, "Ollama: local models",
  "Download and run open models on your own machine.",
  k="ollama local llm pull run list ps llama gguf",
  u="Private data, offline work and free experimentation.",
  x=r'''
ollama pull llama3.2
ollama run llama3.2 "Explain XSS in one line"
ollama list
ollama ps                      # loaded models and their memory
ollama rm llama3.2
curl http://localhost:11434/api/generate -d '{"model": "llama3.2", "prompt": "hi"}'
''',
  q="Why run a model locally?",
  a="Privacy (data stays on the machine), no per-token cost, offline use and free experimentation. The trade-offs are lower quality than frontier models and limits set by your GPU memory.",
  p="A 6 to 8 GB GPU fits roughly 7 to 8B-parameter models only in 4-bit quantisation."),

E(C, "SQL: joins",
  "INNER, LEFT, self and anti joins.",
  k="sql join inner left right full outer self join anti join not exists",
  u="Combining tables in every data role.",
  x=r'''
-- INNER: only rows that match
SELECT o.id, c.name FROM orders o JOIN customers c ON o.customer_id = c.id;
-- LEFT: every order; customer columns are NULL when there's no match
SELECT o.id, c.name FROM orders o LEFT JOIN customers c ON o.customer_id = c.id;
-- customers with no orders (anti-join)
SELECT c.* FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;
-- self join: employee and manager
SELECT e.name, m.name AS manager FROM emp e LEFT JOIN emp m ON e.manager_id = m.id;
''',
  q="Find customers who never placed an order.",
  a="LEFT JOIN orders and keep rows where the order id IS NULL, or use WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id). Avoid NOT IN when the subquery can return NULL: then it returns no rows at all.",
  p="A condition on the right-hand table in WHERE turns a LEFT JOIN into an INNER JOIN; put it in the ON clause instead."),

E(C, "SQL: GROUP BY and HAVING",
  "Aggregate per group; WHERE filters rows, HAVING filters groups.",
  k="sql group by having count sum avg aggregate duplicates execution order",
  u="Summaries, metrics and duplicate checks.",
  x=r'''
SELECT city, COUNT(*) AS n, AVG(amount) AS avg_amount
FROM orders
WHERE status = 'paid'            -- filters rows before grouping
GROUP BY city
HAVING COUNT(*) > 100            -- filters groups after grouping
ORDER BY avg_amount DESC;
-- logical order: FROM > WHERE > GROUP BY > HAVING > SELECT > ORDER BY > LIMIT

-- find duplicate emails
SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
''',
  q="WHERE vs HAVING?",
  a="WHERE filters individual rows before grouping and can't use aggregates. HAVING filters groups after aggregation, for example HAVING COUNT(*) > 1.",
  p="COUNT(column) skips NULLs; COUNT(*) counts every row."),

E(C, "SQL: window functions",
  "Calculations across related rows without collapsing them: ranks, running totals, LAG and LEAD.",
  k="sql window function over partition by row_number rank dense_rank lag lead running total moving average",
  u="Rankings, top-N per group, time comparisons, moving averages.",
  x=r'''
SELECT dept, name, salary,
  ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC) AS rn,
  RANK()       OVER (PARTITION BY dept ORDER BY salary DESC) AS rnk,
  DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS drnk
FROM emp;

SELECT day, revenue,
  SUM(revenue) OVER (ORDER BY day) AS running_total,
  LAG(revenue) OVER (ORDER BY day) AS previous_day,
  AVG(revenue) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS avg_7d
FROM sales;
''',
  q="ROW_NUMBER vs RANK vs DENSE_RANK for salaries 100, 100, 90?",
  a="ROW_NUMBER: 1, 2, 3 (ties broken arbitrarily). RANK: 1, 1, 3 (a gap after the tie). DENSE_RANK: 1, 1, 2 (no gap). For 'second highest salary' with ties, DENSE_RANK = 2 is usually what you want.",
  p="You can't filter on a window function in WHERE; compute it in a CTE or subquery first."),

E(C, "SQL: CTEs and subqueries",
  "Break queries into named steps; classic interview patterns.",
  k="sql cte with subquery correlated second highest salary top n per group",
  u="Readable multi-step queries and interview questions.",
  x=r'''
-- top 3 earners per department
WITH ranked AS (
  SELECT dept, name, salary,
         DENSE_RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS r
  FROM emp)
SELECT * FROM ranked WHERE r <= 3;

-- second highest salary (NULL if there isn't one)
SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp);

-- correlated subquery: earning above their own department's average
SELECT name FROM emp e
WHERE salary > (SELECT AVG(salary) FROM emp WHERE dept = e.dept);
''',
  q="CTE vs subquery?",
  a="Both define intermediate results. A CTE (WITH) is named and readable, can be referenced several times in the query and can be recursive. Performance is usually similar; readability is the main reason to prefer CTEs."),

E(C, "pytest",
  "Write and run tests for data and feature code.",
  k="pytest test assert fixture parametrize raises coverage unit test",
  u="Any code that goes beyond a notebook.",
  x=r'''
# tests/test_features.py
import pytest
from src.features import clean_amount

@pytest.mark.parametrize('raw, expected', [('1,200', 1200.0), (' 50 ', 50.0)])
def test_clean_amount(raw, expected):
    assert clean_amount(raw) == expected

def test_bad_input():
    with pytest.raises(ValueError):
        clean_amount('abc')

# run:  pytest -q   |   pytest -k amount   |   pytest --cov=src
''',
  q="What is a pytest fixture?",
  a="A reusable setup function, decorated with @pytest.fixture, whose return value is passed into any test that names it as an argument, such as a small sample DataFrame or a loaded model."),

E(C, "Plotting with matplotlib and seaborn",
  "The plots you'll draw in every analysis and training run.",
  k="matplotlib seaborn plot histogram boxplot heatmap subplots learning curve eda visualization",
  u="EDA, model diagnostics and reports.",
  x=r'''
import matplotlib.pyplot as plt, seaborn as sns
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
sns.histplot(df['amt'], bins=50, log_scale=True, ax=ax[0])
sns.boxplot(data=df, x='label', y='amt', ax=ax[1])
plt.tight_layout() ; plt.savefig('eda.png', dpi=150)
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt='.2f', cmap='vlag')
plt.figure()
plt.plot(history.history['loss'], label='train')
plt.plot(history.history['val_loss'], label='validation') ; plt.legend()
''',
  q="Which plots do you make first in EDA?",
  a="Distributions of the target and key features (histograms, boxplots), missing-value counts, correlations, the target against important features, and a line over time for time data. For models: learning curves, the confusion matrix, and ROC or PR curves."),

E(C, "Demo apps: Gradio and Streamlit",
  "Turn a model into a shareable web demo in a few lines.",
  k="gradio streamlit demo ui hugging face spaces interface",
  u="Portfolio demos, internal tools and quick user testing.",
  x=r'''
import gradio as gr
def classify(text):
    p = model.predict_proba([text])[0]
    return {'spam': float(p[1]), 'ham': float(p[0])}
gr.Interface(fn=classify, inputs='text', outputs='label').launch()

# app.py, run with: streamlit run app.py
import streamlit as st
text = st.text_area('Email text')
if st.button('Classify'):
    st.write(model.predict([text])[0])
''',
  q="Gradio vs Streamlit vs FastAPI?",
  a="Gradio is the fastest way to demo a model (inputs to outputs, easy to host on Hugging Face Spaces). Streamlit suits data apps and dashboards. FastAPI is for production APIs that other software calls, not for a user interface."),

E(C, "OpenCV basics",
  "Read, convert, resize, draw on and save images and video frames.",
  k="opencv cv2 imread cvtcolor resize canny rectangle videocapture bgr",
  u="Image and video preprocessing.",
  x=r'''
import cv2
img = cv2.imread('photo.jpg')                     # BGR, uint8, (H, W, 3)
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
small = cv2.resize(img, (224, 224), interpolation=cv2.INTER_AREA)
edges = cv2.Canny(gray, 100, 200)
cv2.rectangle(img, (10, 10), (120, 80), (0, 255, 0), 2)
cv2.imwrite('out.jpg', img)
cap = cv2.VideoCapture('video.mp4') ; ok, frame = cap.read()
''',
  q="Why do colours look wrong when you show an OpenCV image with matplotlib?",
  a="OpenCV loads images in BGR order and matplotlib expects RGB, so red and blue are swapped. Convert with cv2.cvtColor(img, cv2.COLOR_BGR2RGB)."),

E(C, "kubectl and AWS CLI quick reference",
  "The commands you'll type most when deploying.",
  k="kubectl aws cli s3 configure get pods logs describe apply rollout",
  u="Deploying and debugging services in the cloud.",
  x=r'''
kubectl get pods,svc,deploy
kubectl describe pod <pod>            # events: why a pod is pending or crashing
kubectl logs <pod> -f --previous      # logs from the crashed container
kubectl apply -f k8s/ ; kubectl rollout status deploy/api
kubectl port-forward svc/api 8000:80
aws configure                         # or use SSO / IAM roles
aws s3 sync ./models s3://bucket/models/
aws ecr get-login-password | docker login --username AWS --password-stdin <account>.dkr.ecr.<region>.amazonaws.com
''',
  q="A pod is stuck in CrashLoopBackOff. How do you debug it?",
  a="kubectl describe pod for events (failed probes, OOMKilled, image pull errors), then kubectl logs --previous for the crashed container's output. Common causes: a missing environment variable or secret, the app crashing at startup, too little memory, or a failing liveness probe."),
]
