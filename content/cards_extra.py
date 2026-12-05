from common import E

CARDS = [
# ---------- machine learning extras ----------
E('ml', "Ensembles: voting, stacking and blending",
  "Combine different models so their errors cancel out.",
  k="ensemble stacking blending voting averaging meta-learner out-of-fold kaggle",
  w="Voting or averaging combines predictions directly. Stacking trains a meta-model on the out-of-fold predictions of several base models. Blending is stacking with a single holdout set.",
  h="Ensembles work best when the base models are accurate but make different errors (a boosted tree model, a neural net, a linear model). Build the meta-model's training data from out-of-fold predictions, or it learns from leaked, overconfident outputs.",
  u="Kaggle leaderboards, and production systems that need the last few points of accuracy.",
  x=r'''
from sklearn.ensemble import StackingClassifier
stack = StackingClassifier(
    estimators=[('rf', RandomForestClassifier()),
                ('xgb', xgb.XGBClassifier()),
                ('lr', LogisticRegression(max_iter=1000))],
    final_estimator=LogisticRegression(), cv=5)
stack.fit(X_tr, y_tr)
''',
  q="Why must stacking use out-of-fold predictions?",
  a="If base models predict on the same rows they were trained on, their predictions are overconfident and the meta-model learns to trust them too much. Out-of-fold predictions show how each base model behaves on unseen data."),

E('ml', "Probability calibration",
  "Make predicted probabilities match how often things actually happen.",
  k="calibration platt scaling isotonic temperature scaling reliability diagram brier score ece",
  w="A model is calibrated if, among predictions of 0.8, about 80% turn out positive. Platt scaling fits a sigmoid to the scores; isotonic regression fits a free monotonic curve; temperature scaling divides a neural net's logits by a learned T.",
  h="Check with a reliability diagram, the Brier score or expected calibration error. Boosted trees, SVMs, naive Bayes, and models trained with resampling or class weights are often miscalibrated. Calibrate on data the model wasn't trained on.",
  u="Credit and medical risk scores, and any decision that uses the probability itself (expected cost, thresholds).",
  x=r'''
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
cal = CalibratedClassifierCV(base_model, method='isotonic', cv=5).fit(X_tr, y_tr)
frac_pos, mean_pred = calibration_curve(y_te, cal.predict_proba(X_te)[:, 1], n_bins=10)
# perfectly calibrated: frac_pos ≈ mean_pred in every bin
''',
  q="Does calibration change ROC-AUC?",
  a="Monotonic calibration (Platt, isotonic, temperature) keeps the ranking, so ROC-AUC barely changes (isotonic can create ties). It fixes the probability values, which matters when decisions use them directly."),

E('ml', "Time series forecasting",
  "Predict future values from past ones, without leaking the future.",
  k="time series forecasting arima sarima stationarity seasonality trend lag features prophet backtesting adf",
  w="A time series has trend, seasonality and noise. Classical models: ARIMA (autoregression, differencing, moving average), SARIMA (adds seasonality), exponential smoothing. The ML approach builds lag and rolling features and uses gradient boosting; deep options include LSTMs and temporal transformers.",
  h="Many classical methods need stationarity (constant mean and variance), so difference the series and check with the ADF test. Validate with walk-forward backtesting: train on the past, test on the next window, roll forward. Never shuffle, and compute rolling features from past values only.",
  u="Demand and sales forecasting, capacity planning, traffic baselines for anomaly detection.",
  x=r'''
df['lag_1'] = df['sales'].shift(1)
df['lag_7'] = df['sales'].shift(7)
df['roll_mean_7'] = df['sales'].shift(1).rolling(7).mean()   # past values only
from sklearn.model_selection import TimeSeriesSplit
for tr_idx, te_idx in TimeSeriesSplit(n_splits=5).split(df):
    ...   # train on the past (tr_idx), test on the future (te_idx)
''',
  q="Why can't you use a random train/test split for time series?",
  a="It lets the model train on the future and test on the past, so information leaks through trends and autocorrelation and the score is far too optimistic. Use forward-only splits that mimic real forecasting."),

E('ml', "Recommender systems",
  "Collaborative filtering, content-based and two-stage recommendation.",
  k="recommender system collaborative filtering matrix factorization content-based two-tower cold start implicit feedback ranking",
  w="Collaborative filtering uses user-item interactions (people who liked X also liked Y). Content-based filtering uses item features. Matrix factorisation learns user and item vectors whose dot product predicts preference. Two-tower neural models embed users and items for retrieval at scale.",
  h="Production systems use two stages: candidate retrieval (nearest-neighbour search over embeddings), then ranking with a richer model. Common problems: cold start (new users or items with no history, handled with content features), popularity bias, and implicit feedback (a click isn't a rating). Evaluate with precision@k, recall@k, nDCG and online A/B tests.",
  u="E-commerce, streaming, news feeds, job matching.",
  x=r'''
Ratings matrix R (users × items) ≈ U · Vᵀ
user u = [0.9, 0.1]   (likes action)
item i = [0.8, 0.3]   (an action film)
predicted score = 0.9 × 0.8 + 0.1 × 0.3 = 0.75
''',
  q="How do you handle the cold-start problem?",
  a="For new items, use content features (text, category, embeddings). For new users, use popular or trending items, onboarding questions and context (location, device), then switch to collaborative signals as interactions build up."),

E('ml', "Reinforcement learning",
  "An agent learns a policy by acting and collecting rewards.",
  k="reinforcement learning mdp q-learning dqn policy gradient ppo actor critic reward exploration exploitation bellman epsilon greedy",
  w="An RL problem is a Markov decision process: states, actions, rewards, transitions and a discount factor γ. The goal is a policy that maximises the expected discounted return.",
  h="Value-based methods learn Q(s, a), the expected return of taking action a in state s. Q-learning updates Q(s, a) ← Q(s, a) + α[r + γ·max Q(s', a') − Q(s, a)]; DQN uses a neural network for Q. Policy-gradient methods (REINFORCE, PPO) adjust the policy directly; actor-critic methods combine both. ε-greedy or entropy bonuses balance exploration and exploitation.",
  u="Games, robotics, ad bidding and recommendations, and RLHF for LLMs (PPO).",
  x=r'''
Q(s, a) = 2.0, reward r = 1, γ = 0.9, max Q(s', ·) = 3.0, α = 0.1
target = 1 + 0.9 × 3.0 = 3.7
new Q  = 2.0 + 0.1 × (3.7 − 2.0) = 2.17
''',
  q="What is the exploration-exploitation trade-off?",
  a="The agent must exploit actions it already knows are good to earn reward, but also explore untried actions that might be better. ε-greedy picks a random action with probability ε and the best-known action otherwise."),

E('ml', "ML system design",
  "A framework for designing an ML system end to end, as asked in interviews.",
  k="ml system design interview framework requirements metrics serving architecture fraud feed ranking",
  w="System design questions ('design a fraud detection system', 'design a feed ranker') test whether you can turn a business problem into a working ML system.",
  h="1) Clarify the goal, users, scale and latency. 2) Frame it as an ML task with offline and online metrics. 3) Data: sources, labels, leakage risks, splits. 4) Features. 5) Model: a simple baseline first, then something stronger. 6) Serving: batch or real-time, latency budget, caching. 7) Monitoring, drift, retraining and feedback loops. 8) Risks: fairness, privacy, abuse.",
  u="ML engineer and data scientist interviews.",
  x=r'''
Fraud detection, quick sketch
Goal:       block fraud at checkout, decision in under 100 ms
Labels:     chargebacks, arriving 30 to 90 days later
Features:   amount, velocity (transactions in the last hour), device, merchant risk
Model:      gradient-boosted trees; threshold set by the review team's capacity
Serving:    real-time API + feature store for velocity counts
Monitoring: drift, alert rate, precision on reviewed cases
''',
  q="What do you clarify first in an ML system design question?",
  a="The business objective and how success is measured, the scale (users, requests per second), the latency budget, where labels come from and how delayed they are, and constraints such as privacy or explainability. These drive almost every later choice."),

E('ml', "Fairness and responsible AI",
  "Check that a model doesn't systematically harm groups, and document its limits.",
  k="fairness bias responsible ai demographic parity equal opportunity equalized odds model card proxy",
  w="Bias can enter through historical data, sampling, labels or proxy features (a pin code standing in for income or community). Fairness metrics compare groups: demographic parity (equal positive rates), equal opportunity (equal true positive rates), equalised odds (equal TPR and FPR).",
  h="Measure performance per group, look for proxy features, rebalance or reweight data, review thresholds, and document the model in a model card (intended use, data, metrics by group, limitations). Different fairness definitions can't all hold at once, so choosing one is a product and policy decision.",
  u="Lending, hiring, healthcare, content moderation and other regulated areas.",
  x=r'''
Loan model recall by group
Group A: 0.82
Group B: 0.64   -> qualified applicants in B are rejected far more often
Next: inspect features and labels, compare thresholds, record it in the model card
''',
  q="Doesn't removing the sensitive attribute fix bias?",
  a="No. Other features often act as proxies (location, school, name), so the model can still discriminate. You have to measure outcomes by group and address the data, features or thresholds."),

# ---------- deep learning extras ----------
E('dl', "Autoencoders and VAEs",
  "Compress input into a small code and rebuild it; VAEs turn the code into a distribution you can sample.",
  k="autoencoder vae variational autoencoder latent space reconstruction error anomaly detection denoising",
  w="An autoencoder has an encoder (input to a small latent vector) and a decoder (latent vector to reconstruction), trained to minimise reconstruction error. A VAE's encoder outputs a mean and variance, samples the latent vector with the reparameterisation trick, and adds a KL term so the latent space is smooth.",
  h="Uses: dimensionality reduction, denoising, and anomaly detection (normal data reconstructs well, anomalies don't). VAE loss = reconstruction + KL(q(z|x) ‖ N(0, I)). Sampling z from N(0, I) and decoding it generates new data.",
  u="Fraud and intrusion anomaly detection, image denoising, and the latent space of latent diffusion models.",
  x=r'''
inp = tf.keras.Input((784,))
z = tf.keras.layers.Dense(32, activation='relu')(inp)        # encoder -> 32-d code
out = tf.keras.layers.Dense(784, activation='sigmoid')(z)   # decoder
ae = tf.keras.Model(inp, out)
ae.compile(optimizer='adam', loss='mse')
ae.fit(X_normal, X_normal, epochs=20)                       # learn normal data only
err = ((ae.predict(X_new) - X_new) ** 2).mean(axis=1)       # high error = anomaly
''',
  q="How can an autoencoder detect anomalies?",
  a="Train it only on normal data. It learns to reconstruct normal patterns well, so unusual inputs reconstruct poorly. Flag samples whose reconstruction error is above a threshold chosen on validation data."),

E('dl', "GANs",
  "A generator and a discriminator trained against each other.",
  k="gan generative adversarial network generator discriminator mode collapse dcgan stylegan cyclegan wasserstein",
  w="The generator turns random noise into fake samples; the discriminator tries to tell real from fake. They play a minimax game until the fakes are hard to tell apart.",
  h="Training alternates: update the discriminator on real and fake batches, then update the generator to fool it. GANs sample fast and produce sharp images, but training is unstable and prone to mode collapse. Variants: DCGAN, conditional GANs, CycleGAN (unpaired image translation), StyleGAN.",
  u="Image synthesis, super-resolution, data augmentation, and the deepfakes that detection systems target.",
  x=r'''
for real in data:
    z = noise(batch_size)
    fake = G(z)
    d_loss = bce(D(real), 1) + bce(D(fake), 0)   # train D to spot fakes
    g_loss = bce(D(G(z)), 1)                     # train G to make D say 'real'
''',
  q="What is mode collapse?",
  a="The generator finds a few outputs that fool the discriminator and keeps producing them, so samples lack diversity. Fixes include Wasserstein losses, minibatch discrimination and careful balancing of the two networks."),

E('dl', "Diffusion models",
  "Learn to remove noise step by step, then generate by denoising pure noise.",
  k="diffusion ddpm stable diffusion latent diffusion denoising text-to-image classifier-free guidance sampler",
  w="The forward process adds Gaussian noise to an image over many steps until it's pure noise. A network (a U-Net or a transformer) learns to predict the noise at each step. Generation starts from random noise and denoises it repeatedly.",
  h="Training is stable: pick a random step, add known noise, and train the network to predict that noise (MSE loss). Latent diffusion (Stable Diffusion) works in a compressed VAE latent space for speed. Text conditioning uses a text encoder and cross-attention, and classifier-free guidance strengthens how closely the output follows the prompt. Sampling takes many steps, so faster samplers reduce them.",
  u="Text-to-image, inpainting and image editing, video and audio generation.",
  x=r'''
Training step
x0 = real image, t = random step, ε = random Gaussian noise
xt = √ᾱt · x0 + √(1 − ᾱt) · ε        # noisy image at step t
loss = MSE(ε, model(xt, t, text))     # learn to predict the noise
''',
  q="Why did diffusion models overtake GANs for image generation?",
  a="Their training is stable (a simple noise-prediction loss rather than an adversarial game), they cover the data distribution better with less mode collapse, and they condition well on text. The cost is slower, multi-step sampling."),

# ---------- MLOps and data extras ----------
E('ops', "ETL, ELT and data pipelines",
  "Move data from sources to where it's used: extract, transform, load.",
  k="etl elt data pipeline airflow prefect dagster orchestration batch streaming kafka idempotent backfill dbt",
  w="ETL transforms data before loading it into the warehouse; ELT loads raw data first and transforms it inside the warehouse (common with cloud warehouses and dbt). Orchestrators (Airflow, Prefect, Dagster) schedule and monitor pipelines as DAGs of tasks.",
  h="Batch pipelines run on a schedule (hourly, nightly); streaming pipelines process events continuously (Kafka, Spark Structured Streaming, Flink). Good pipelines are idempotent (rerunning gives the same result), include data-quality checks, and can backfill history cleanly.",
  u="Feeding training data and features to models, and powering analytics dashboards.",
  x=r'''
Nightly Airflow DAG
extract_orders (API -> s3://raw/)  ->  validate_schema  ->  transform (dedupe, join users)
->  load_to_warehouse  ->  build_features  ->  retrain_if_drift
''',
  q="What does it mean for a pipeline to be idempotent, and why does it matter?",
  a="Running it twice on the same input gives the same output with no duplicates. Failures and retries are normal, so idempotent steps (overwrite a partition, upsert by key) make reruns and backfills safe."),

E('ops', "Warehouses, lakes and star schemas",
  "Where analytical data lives and how it's organised.",
  k="data warehouse data lake lakehouse star schema snowflake schema fact table dimension table oltp olap normalization parquet delta iceberg",
  w="OLTP databases run applications (many small writes, normalised tables). Data warehouses (BigQuery, Snowflake, Redshift) serve analytics with columnar storage for big scans. Data lakes store raw files cheaply (Parquet on S3); lakehouses (Delta Lake, Apache Iceberg) add tables and transactions on top of the lake.",
  h="A star schema has a central fact table of events with numeric measures (order amount) linked to dimension tables (customer, product, date). A snowflake schema normalises the dimensions further. Normal forms (1NF, 2NF, 3NF) remove redundancy for OLTP; warehouses often denormalise for fast reads.",
  u="Designing analytics tables and assembling training datasets.",
  x=r'''
fact_orders (order_id, date_key, customer_key, product_key, quantity, amount)
dim_customer(customer_key, name, city, segment)
dim_product (product_key, name, category)
dim_date    (date_key, date, month, quarter, is_weekend)
''',
  q="Star schema vs snowflake schema?",
  a="Both centre on a fact table. In a star schema each dimension is one denormalised table, so queries need fewer joins and run fast. A snowflake schema splits dimensions into normalised sub-tables, saving space and redundancy at the cost of more joins."),

E('ops', "Apache Spark",
  "Distributed processing for data too big for one machine.",
  k="spark pyspark distributed dataframe lazy evaluation partitions shuffle broadcast join databricks emr",
  w="Spark splits data into partitions processed in parallel across a cluster. PySpark DataFrames look like pandas but are distributed and lazily evaluated.",
  h="Transformations (select, filter, groupBy, join) only build a plan; nothing runs until an action (count, collect, write). Shuffles (groupBy, join) move data between machines and are the main cost. Use Parquet, filter early, broadcast small tables in joins, and never collect() a large dataset to the driver.",
  u="Feature engineering on billions of rows, and ETL on Databricks or EMR.",
  x=r'''
from pyspark.sql import SparkSession, functions as F
spark = SparkSession.builder.appName('features').getOrCreate()
df = spark.read.parquet('s3://bucket/orders/')
out = (df.filter(F.col('status') == 'paid')
         .groupBy('user_id')
         .agg(F.count('*').alias('n_orders'), F.sum('amount').alias('total')))
out.write.mode('overwrite').parquet('s3://bucket/features/user_orders/')
''',
  q="What is lazy evaluation in Spark, and why does it help?",
  a="Transformations only build a logical plan, and execution waits for an action. Spark can then optimise the whole plan (push filters down, drop unused columns, choose join strategies) before running anything."),

E('ops', "Cloud services for ML",
  "What AWS, GCP and Azure offer for storage, compute and managed ML.",
  k="aws gcp azure s3 ec2 sagemaker vertex ai azure ml lambda bedrock iam gpu spot instances cloud",
  w="Storage: S3, Google Cloud Storage, Azure Blob. Compute: VMs with GPUs (EC2), serverless functions (Lambda). Containers: ECS, EKS, Cloud Run, GKE. Managed ML: SageMaker, Vertex AI, Azure ML (training jobs, endpoints, pipelines, registries). Managed LLM APIs: Bedrock, Vertex AI, Azure OpenAI.",
  h="A typical setup keeps data in object storage, trains on GPU instances or managed jobs, registers models, serves them on a managed endpoint or containers, and grants access through IAM roles rather than hard-coded keys. Control costs by stopping idle GPUs and using spot instances for fault-tolerant training.",
  u="Deploying models beyond a laptop; most ML job descriptions name at least one cloud.",
  x=r'''
aws s3 cp model.keras s3://my-bucket/models/v3/
aws s3 ls s3://my-bucket/models/
aws sts get-caller-identity              # which account and role am I using?

import boto3
boto3.client('s3').download_file('my-bucket', 'models/v3/model.keras', 'model.keras')
''',
  q="How should an application on EC2 access S3 securely?",
  a="Attach an IAM role with least-privilege permissions to the instance, so the SDK picks up temporary credentials automatically. Never put access keys in code or container images."),
]
