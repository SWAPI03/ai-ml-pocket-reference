from common import E

C = 'ml'
CARDS = [
E(C, "Supervised, unsupervised and reinforcement learning",
  "The three ways a model learns, defined by the feedback it gets.",
  k="types of machine learning self-supervised semi-supervised",
  w="Supervised learning learns from labelled pairs (input, correct output). Unsupervised learning finds structure in unlabelled data. Reinforcement learning learns by acting in an environment and receiving rewards.",
  h="Supervised models minimise a loss between predictions and labels: regression for numbers, classification for categories. Unsupervised methods group or compress data (clustering, PCA). An RL agent learns a policy that maximises long-term reward by trial and error. Self-supervised learning, used to pretrain LLMs, creates labels from the data itself, such as the next token.",
  u="Spam filters and price prediction (supervised); customer segments and anomaly detection (unsupervised); game playing, robotics and RLHF for chatbots (reinforcement).",
  x=r'''
Email + label spam/not spam      -> supervised classifier
Purchase history, no labels      -> K-means finds 4 customer segments
Chatbot answer rated by humans   -> reward signal for RLHF
''',
  q="Which type of learning is LLM pretraining?",
  a="Self-supervised: the label is the next token in the text itself, so no human labelling is needed. Instruction fine-tuning afterwards is supervised, and RLHF adds a reinforcement learning step.",
  p="Semi-supervised (few labels plus many unlabelled rows) and self-supervised are separate terms; don't force everything into three boxes."),

E(C, "Bias-variance tradeoff",
  "Why a model can be too simple (high bias) or too sensitive to its training data (high variance).",
  k="underfitting overfitting generalization error",
  w="Expected test error = bias² + variance + irreducible noise. Bias is error from wrong assumptions; variance is how much the model changes when trained on a different sample.",
  h="Simple models (a straight line on curved data) have high bias: they underfit and do badly on train and test. Flexible models (deep trees) have low bias but high variance: they fit noise, so train error is low and test error high. Regularisation, more data and ensembling move you along the tradeoff.",
  u="Choosing tree depth, polynomial degree, regularisation strength or network size.",
  x=r'''
Train acc 99%, val acc 70%  -> high variance (overfitting)
Train acc 72%, val acc 70%  -> high bias (underfitting)
Train acc 92%, val acc 90%  -> reasonable balance
''',
  q="Your model has 99% train accuracy and 70% validation accuracy. What do you do?",
  a="That's high variance. First rule out leakage or a train/validation mismatch. Then add data or augmentation, add regularisation (L2, dropout), simplify the model, use early stopping, or ensemble.",
  p="Bagging mainly reduces variance; boosting mainly reduces bias. Interviewers like to check that you don't mix them up."),

E(C, "Learning curves",
  "Plot train and validation scores against data size or epochs to diagnose what's wrong.",
  k="diagnose underfit overfit more data",
  w="A learning curve shows training and validation performance as the training set grows (or as epochs pass).",
  h="Both curves low and close together: underfitting; more data won't help much, so add capacity or features. A big gap with train high: overfitting; more data or regularisation helps. Validation loss falling then rising over epochs: stop at the minimum (early stopping).",
  u="Deciding whether to collect more data or change the model.",
  x=r'''
from sklearn.model_selection import learning_curve
sizes, tr, va = learning_curve(model, X, y, cv=5,
    train_sizes=[0.1, 0.3, 0.5, 0.7, 1.0], scoring='f1')
print(tr.mean(axis=1))   # train score per size
print(va.mean(axis=1))   # validation score per size
''',
  q="Will more data fix an underfitting model?",
  a="Usually not. If train and validation scores are both low and already close, the model lacks capacity or useful features. More data helps when there's a gap between them (high variance)."),

E(C, "Train, validation and test sets",
  "Fit on train, tune on validation, report once on test.",
  k="split holdout stratify",
  w="The training set fits parameters, the validation set picks hyperparameters and models, and the test set gives one final unbiased estimate.",
  h="Typical splits are 70/15/15 or 80/10/10. Tuning on the test set leaks it into your choices and makes the reported score optimistic. Use stratify=y with imbalanced classes so every split keeps the class ratio.",
  u="Every model you'll report a number for.",
  x=r'''
from sklearn.model_selection import train_test_split
X_tr, X_tmp, y_tr, y_tmp = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42)
X_va, X_te, y_va, y_te = train_test_split(
    X_tmp, y_tmp, test_size=0.5, stratify=y_tmp, random_state=42)
# 1,000 rows -> 700 train, 150 val, 150 test
''',
  q="Why do we need a validation set if we already have a test set?",
  a="Every time you choose a hyperparameter or model by looking at a score, that set becomes part of training. The validation set absorbs those decisions, so the test set stays untouched for one honest final number.",
  p="A random split is wrong when rows are related (same patient, client or malware family) or time-ordered. Use group or time splits."),

E(C, "Cross-validation",
  "Rotate which part of the data is held out to get a more reliable score.",
  k="k-fold stratifiedkfold groupkfold timeseriessplit cv",
  w="K-fold cross-validation splits data into k folds, trains on k−1 and validates on the remaining fold, k times, then averages the scores.",
  h="StratifiedKFold keeps class ratios in each fold. GroupKFold keeps every row of one group (patient, client, family) in the same fold. TimeSeriesSplit only trains on the past and validates on the future. Report the mean and the standard deviation across folds.",
  u="Model selection on small or medium datasets; Kaggle validation setups.",
  x=r'''
from sklearn.model_selection import cross_val_score, StratifiedKFold, GroupKFold
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(model, X, y, cv=cv, scoring='f1_macro')
print(scores.mean(), scores.std())

# grouped data: no client in both train and validation
scores = cross_val_score(model, X, y, cv=GroupKFold(5), groups=client_id)
''',
  q="When is plain k-fold cross-validation wrong?",
  a="When samples aren't independent. Grouped data (several rows per user or patient) needs GroupKFold, and time series need forward-only splits. Otherwise the model sees near-copies of validation rows and the score is inflated.",
  p="Fit preprocessing (scaling, imputing) inside each fold. A Pipeline does this for you."),

E(C, "Data leakage",
  "Information the model wouldn't have at prediction time sneaks into training.",
  k="target leakage contamination duplicates group leakage temporal",
  w="Leakage makes validation scores look great and real-world performance poor.",
  h="Common types: target leakage (a feature derived from the label, such as 'refund_issued' when predicting fraud), train/test contamination (scaling or imputing on the full dataset before splitting), group leakage (the same patient or client on both sides), temporal leakage (using future data), and duplicate leakage (near-identical samples across splits).",
  u="Checking any surprisingly high score before you believe it.",
  x=r'''
# WRONG: the scaler sees the test data
X = StandardScaler().fit_transform(X)
X_tr, X_te, y_tr, y_te = train_test_split(X, y)

# RIGHT: fit inside a pipeline, on train only
pipe = Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression())])
pipe.fit(X_tr, y_tr)
''',
  q="Your model scores 0.99 AUC on validation. What do you check first?",
  a="Leakage: features that encode the label or come from after prediction time, preprocessing fitted before the split, duplicates or the same entity on both sides, and time order. Then test on a split that mimics deployment, such as a group or time holdout.",
  p="Duplicates count too: many public datasets contain near-identical samples, so deduplicate across splits with exact and perceptual hashes."),

E(C, "Feature scaling",
  "Put features on comparable ranges so distance- and gradient-based models behave.",
  k="standardization normalization standardscaler minmaxscaler robustscaler z-score",
  w="Standardisation: z = (x − mean) / std, giving mean 0 and std 1. Min-max normalisation: (x − min) / (max − min), giving the range 0 to 1. Robust scaling uses the median and IQR.",
  h="KNN, K-means, SVM, PCA, regularised linear models and neural networks are sensitive to scale. Tree models (decision trees, random forest, XGBoost) aren't, because each split only compares values within one feature.",
  u="Before KNN, SVM, PCA, logistic regression and neural nets.",
  x=r'''
from sklearn.preprocessing import StandardScaler
sc = StandardScaler().fit(X_tr)          # fit on train only
X_tr_s, X_te_s = sc.transform(X_tr), sc.transform(X_te)
# income 20k..200k and age 18..70 are now on the same scale
''',
  q="Do you need to scale features for a random forest?",
  a="No. Trees split on thresholds within each feature, so rescaling a feature doesn't change which splits are possible. Scaling matters for distance-based and gradient-based models.",
  p="Use RobustScaler when there are strong outliers; min-max gets squashed by a single extreme value."),

E(C, "Encoding categorical variables",
  "Turn categories into numbers without inventing a fake order.",
  k="one-hot ordinal label encoding target encoding high cardinality onehotencoder",
  w="One-hot encoding makes one binary column per category. Ordinal encoding maps ordered categories to integers. Target encoding replaces a category with the mean target for that category.",
  h="Use one-hot for nominal categories with few levels (city, colour). Use ordinal only when the order is real (low < medium < high). For high-cardinality columns (thousands of pin codes) use target encoding computed out-of-fold, or hashing. CatBoost and LightGBM handle categoricals natively.",
  u="Any tabular dataset with text categories.",
  x=r'''
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
ohe = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
ohe.fit_transform(df[['city']])
# Delhi -> [1,0,0], Lucknow -> [0,1,0], Pune -> [0,0,1]
oe = OrdinalEncoder(categories=[['low', 'medium', 'high']])
''',
  q="Why is label encoding a nominal feature bad for linear models?",
  a="It invents an order and spacing (Delhi=0 < Lucknow=1 < Pune=2), so the model treats Pune as 'twice' Lucknow. One-hot encoding avoids that. Trees cope better with label encoding, but one-hot or native categorical support is still safer.",
  p="Target encoding leaks the label unless it's computed out-of-fold."),

E(C, "Missing values",
  "Decide whether to drop, fill or flag missing data, and ask why it's missing.",
  k="imputation simpleimputer knnimputer mcar mar mnar nan null",
  w="Missingness can be MCAR (completely at random), MAR (depends on other observed columns) or MNAR (depends on the missing value itself).",
  h="Options: drop rows or columns (only when little is missing), impute with the median (numeric) or most frequent value (categorical), model-based imputation (KNNImputer, IterativeImputer), and a 'was_missing' indicator, which often carries signal. Fit imputers on train only.",
  u="Real datasets: forms, sensors, medical records.",
  x=r'''
df.isna().mean().sort_values(ascending=False)   # share missing per column
from sklearn.impute import SimpleImputer
imp = SimpleImputer(strategy='median', add_indicator=True)
X_tr_i = imp.fit_transform(X_tr)
X_te_i = imp.transform(X_te)
''',
  q="Mean or median imputation for income?",
  a="Median, because income is skewed and the mean is pulled up by a few very high values. Also add a missing indicator: people who skip the income question may differ systematically.",
  p="Dropping rows biases the data when missingness isn't random."),

E(C, "Outliers",
  "Find extreme values, then decide whether they're errors or the signal itself.",
  k="iqr z-score isolation forest winsorize anomaly",
  w="Outliers are points far from the bulk of the data. They can be data errors or exactly the events you care about (fraud, attacks).",
  h="IQR rule: outside Q1 − 1.5×IQR to Q3 + 1.5×IQR. Z-score: |z| > 3 for roughly normal data. Many features at once: Isolation Forest or Local Outlier Factor. Handle them by fixing errors, capping (winsorising), log-transforming, or using robust models and losses (Huber, MAE).",
  u="Cleaning sensor data; fraud and intrusion detection, where the outliers are the target.",
  x=r'''
q1, q3 = df['amt'].quantile([0.25, 0.75])
iqr = q3 - q1
ok = df['amt'].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print((~ok).sum(), 'outliers')
from sklearn.ensemble import IsolationForest
flags = IsolationForest(contamination=0.01, random_state=0).fit_predict(X)  # -1 = outlier
''',
  q="Should you always remove outliers?",
  a="No. Remove clear errors (age 250), but in fraud or security data the outliers are often the positives you're trying to catch. Prefer robust methods and check the effect on validation."),

E(C, "Linear regression",
  "Fit a line (or hyperplane) that minimises squared error.",
  k="ols least squares normal equation coefficients vif multicollinearity line assumptions",
  w="ŷ = w·x + b. Ordinary least squares picks the weights that minimise MSE. Closed form: w = (XᵀX)⁻¹Xᵀy.",
  h="Assumptions (LINE): Linear relationship, Independent errors, Normal residuals, Equal variance of residuals. Multicollinearity makes coefficients unstable (check VIF). Each coefficient is the change in y for a one-unit change in that feature, holding the others fixed.",
  u="Price and demand baselines, and understanding feature effects.",
  x=r'''
from sklearn.linear_model import LinearRegression
m = LinearRegression().fit(X_tr, y_tr)
print(m.coef_, m.intercept_, m.score(X_te, y_te))   # score = R²
# price = 50,000 + 3,000 × area -> a 100 m² flat predicts 350,000
''',
  q="Normal equation or gradient descent?",
  a="The normal equation is exact, but inverting XᵀX costs about O(n³) in the number of features, so it suits small feature counts. Gradient descent scales to many features and huge datasets, and can learn online.",
  p="Training R² always rises when you add features; compare models with adjusted R² or validation error."),

E(C, "Logistic regression",
  "A linear model plus a sigmoid that outputs a class probability.",
  k="sigmoid log loss odds threshold classification baseline",
  w="p = σ(w·x + b), where σ(z) = 1 / (1 + e^(−z)). It's trained with binary cross-entropy (log loss), not MSE.",
  h="The linear part gives log-odds; the sigmoid maps them to 0..1. A threshold (default 0.5) turns probabilities into classes, and moving it trades precision for recall. e^w is the odds multiplier for a one-unit increase in a feature. Multiclass uses softmax.",
  u="Credit default, churn, click prediction: a strong, explainable baseline.",
  x=r'''
from sklearn.linear_model import LogisticRegression
clf = LogisticRegression(C=1.0, class_weight='balanced', max_iter=1000)
clf.fit(X_tr, y_tr)
proba = clf.predict_proba(X_te)[:, 1]
pred = (proba >= 0.3).astype(int)    # lower threshold -> higher recall
''',
  q="Why not use MSE as the loss for logistic regression?",
  a="With a sigmoid, MSE gives a non-convex loss with flat regions and weak gradients when the model is confidently wrong. Log loss is convex for logistic regression and punishes confident mistakes heavily.",
  p="In scikit-learn, C is the inverse of regularisation strength: smaller C means stronger regularisation."),

E(C, "Regularisation: L1, L2 and ElasticNet",
  "Penalise large weights to reduce overfitting.",
  k="lasso ridge elasticnet weight decay penalty lambda alpha",
  w="L2 (Ridge) adds λΣw² to the loss; L1 (Lasso) adds λΣ|w|; ElasticNet mixes both.",
  h="L2 shrinks all weights smoothly towards zero and handles correlated features well. L1 drives some weights exactly to zero, so it also selects features. Larger λ means a simpler model: bias goes up and variance goes down. In neural nets, L2 is called weight decay; dropout and early stopping are other regularisers.",
  u="Many correlated features (Ridge), feature selection (Lasso), text models with thousands of features.",
  x=r'''
from sklearn.linear_model import Ridge, Lasso
Ridge(alpha=1.0).fit(X_tr, y_tr)
lasso = Lasso(alpha=0.1).fit(X_tr, y_tr)
print((lasso.coef_ == 0).sum(), 'features dropped')
# Keras: Dense(64, kernel_regularizer=tf.keras.regularizers.l2(1e-4))
''',
  q="Why does L1 produce exact zeros but L2 doesn't?",
  a="The L1 penalty pushes with a constant force (±λ) all the way to zero, so it can set a weight exactly to zero; geometrically its constraint region has corners on the axes. L2's push (2λw) weakens as the weight shrinks, so weights get small but rarely reach zero.",
  p="Scale features first, or the penalty hits them unevenly."),

E(C, "Gradient descent",
  "Repeatedly step the weights against the gradient of the loss.",
  k="sgd mini-batch batch learning rate optimization",
  w="w ← w − η·∇L(w), where η is the learning rate.",
  h="Batch GD uses the whole dataset per step (stable, slow). Stochastic GD uses one sample (noisy, fast, can escape shallow minima). Mini-batch GD (32 to 512 samples) is the standard compromise and uses GPUs well. Too large a learning rate diverges; too small crawls.",
  u="Training linear models at scale, and every neural network.",
  x=r'''
# one weight, MSE loss, data y = 2x
x = np.array([1, 2, 3]); y = np.array([2, 4, 6])
w, lr = 0.0, 0.05
for epoch in range(100):
    grad = -2 * ((y - w * x) * x).mean()
    w -= lr * grad
print(w)   # converges to 2.0
''',
  q="Why shuffle the data every epoch in mini-batch training?",
  a="So batches aren't ordered in a biased way (for example all of one class), which would give misleading gradients and cyclic behaviour. Shuffling makes each mini-batch a fairer sample of the data."),

E(C, "Decision trees",
  "Split the data with if/else questions chosen to make the child nodes purer.",
  k="gini entropy information gain pruning cart max_depth",
  w="At each node the tree picks the feature and threshold that most reduce impurity: Gini or entropy for classification, variance for regression.",
  h="Gini = 1 − Σp². Entropy = −Σp·log2(p). Information gain = parent impurity minus the weighted impurity of the children. Trees grow until a stopping rule (max_depth, min_samples_leaf); unpruned trees overfit badly. They need no scaling and handle mixed feature types.",
  u="Interpretable rules, and the building block of random forests and boosting.",
  x=r'''
Node: 10 samples, 5 fraud + 5 normal -> Gini = 1 - (0.5² + 0.5²) = 0.5
Split on amount > 900:
  left  4 fraud, 0 normal -> Gini 0
  right 1 fraud, 5 normal -> Gini = 1 - ((1/6)² + (5/6)²) = 0.278
Weighted Gini = 0.4×0 + 0.6×0.278 = 0.167 -> gain = 0.333
''',
  q="How do you stop a decision tree from overfitting?",
  a="Limit max_depth, set min_samples_leaf or min_samples_split, prune with ccp_alpha, or move to an ensemble such as a random forest.",
  p="Impurity-based feature importances favour high-cardinality features; prefer permutation importance."),

E(C, "Random forest and bagging",
  "Many decorrelated trees trained on bootstrap samples, then averaged.",
  k="bagging bootstrap out-of-bag oob max_features ensemble",
  w="Bagging (bootstrap aggregating) trains each tree on a sample drawn with replacement. A random forest also picks a random subset of features at each split.",
  h="Averaging many high-variance trees cuts variance. Random feature subsets (max_features, often √p for classification) make the trees less correlated, which is what makes averaging work. Out-of-bag samples (about 37% of rows are left out of each bootstrap) give a free validation estimate.",
  u="A strong tabular baseline with little tuning, plus feature importance.",
  x=r'''
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators=300, max_features='sqrt',
    min_samples_leaf=2, oob_score=True, n_jobs=-1, random_state=42)
rf.fit(X_tr, y_tr)
print(rf.oob_score_)
''',
  q="Does increasing n_estimators make a random forest overfit?",
  a="No. More trees make the average more stable and the error levels off; they only cost time and memory. Overfitting is controlled by tree depth, min_samples_leaf and max_features."),

E(C, "Boosting",
  "Build models in sequence, each one fixing the errors of the ones before.",
  k="adaboost gradient boosting residuals learning rate sequential",
  w="AdaBoost reweights the samples that were misclassified. Gradient boosting fits each new tree to the negative gradient of the loss (the residuals, for MSE).",
  h="The prediction is a sum of many shallow trees, each scaled by a learning rate. A lower learning rate with more trees generalises better. Boosting mainly reduces bias and can overfit if it runs too long, so use early stopping on a validation set.",
  u="The winning approach for most tabular problems and tabular Kaggle competitions.",
  x=r'''
Target 100, first tree predicts 80 -> residual 20
lr = 0.1: second tree fits the residual 20
new prediction = 80 + 0.1 × 20 = 82
Repeat: each tree nudges predictions towards the target
''',
  q="Bagging vs boosting?",
  a="Bagging trains independent models in parallel on bootstrap samples and averages them, which reduces variance. Boosting trains models one after another, each correcting the previous ones, which reduces bias. Random forest is bagging; XGBoost and LightGBM are boosting."),

E(C, "XGBoost, LightGBM and CatBoost",
  "Fast, regularised gradient boosting libraries for tabular data.",
  k="xgboost lightgbm catboost gbdt early stopping scale_pos_weight",
  w="XGBoost adds L1/L2 regularisation on leaf weights, uses second-order gradients and handles missing values. LightGBM grows trees leaf-wise with histogram binning and is very fast on large data. CatBoost handles categorical features well.",
  h="Key settings: n_estimators with early stopping, learning_rate (0.01 to 0.1), max_depth or num_leaves, subsample and colsample_bytree for randomness, min_child_weight, reg_lambda. scale_pos_weight helps with class imbalance.",
  u="Fraud, credit scoring, CTR prediction and most tabular Kaggle wins.",
  x=r'''
import xgboost as xgb
m = xgb.XGBClassifier(n_estimators=2000, learning_rate=0.05, max_depth=6,
    subsample=0.8, colsample_bytree=0.8, eval_metric='aucpr',
    early_stopping_rounds=100)
m.fit(X_tr, y_tr, eval_set=[(X_va, y_va)], verbose=200)
print(m.best_iteration)
''',
  q="How does XGBoost handle missing values?",
  a="At each split it learns a default direction for missing values (whichever side reduces the loss more), so you don't have to impute.",
  p="In XGBoost 2.x, early_stopping_rounds goes in the constructor, not in fit()."),

E(C, "Support vector machines",
  "Find the boundary with the widest margin between classes.",
  k="svm svc margin kernel trick rbf gamma c hinge support vectors",
  w="An SVM maximises the margin between classes. Only the points on or inside the margin (the support vectors) define the boundary.",
  h="C controls the soft margin: a large C fits the training points tightly (low bias, high variance); a small C allows more violations. The kernel trick (RBF, polynomial) computes similarity in a higher-dimensional space without building it, giving non-linear boundaries. In the RBF kernel, gamma sets how far one point's influence reaches.",
  u="Small to medium datasets with clear margins, and text classification.",
  x=r'''
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
svm = make_pipeline(StandardScaler(), SVC(kernel='rbf', C=1.0, gamma='scale'))
svm.fit(X_tr, y_tr)
''',
  q="Why don't kernel SVMs scale to millions of rows?",
  a="Training cost grows roughly between O(n²) and O(n³) in the number of samples, and the kernel matrix is large. For big data use LinearSVC or SGDClassifier with hinge loss, or tree ensembles.",
  p="Always scale features before an SVM."),

E(C, "K-nearest neighbours",
  "Predict from the k most similar training points.",
  k="knn distance euclidean cosine lazy learner curse of dimensionality",
  w="A lazy learner: there's no training step. It stores the data and, for a new point, votes (classification) or averages (regression) over the k nearest neighbours.",
  h="Distance is usually Euclidean or cosine. A small k gives a jagged, high-variance boundary; a large k smooths it. Prediction is slow on big data unless you use KD-trees, ball trees or approximate nearest-neighbour indexes, the same idea that powers vector databases.",
  u="Recommendations, simple baselines, and the core idea behind similarity search in RAG.",
  x=r'''
from sklearn.neighbors import KNeighborsClassifier
knn = make_pipeline(StandardScaler(),
                    KNeighborsClassifier(n_neighbors=7, weights='distance'))
knn.fit(X_tr, y_tr)
''',
  q="Why does KNN suffer from the curse of dimensionality?",
  a="In high dimensions, distances between points become nearly equal, so 'nearest' stops meaning much, and you need exponentially more data to cover the space. Reduce dimensions (PCA) or use learned embeddings."),

E(C, "Naive Bayes",
  "Bayes' rule plus the 'naive' assumption that features are independent given the class.",
  k="multinomial gaussian bernoulli laplace smoothing spam text classification",
  w="P(class | x) ∝ P(class) × Π P(xi | class).",
  h="Multinomial NB suits word counts, Bernoulli NB binary features, Gaussian NB continuous features. Laplace smoothing (alpha) avoids zero probabilities for unseen words. Despite the unrealistic independence assumption, it ranks classes well and is extremely fast.",
  u="Spam filtering and quick text classification baselines.",
  x=r'''
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
nb = make_pipeline(TfidfVectorizer(), MultinomialNB(alpha=1.0))
nb.fit(train_texts, train_labels)
nb.predict(['win a free iphone now'])
''',
  q="Why use Laplace smoothing?",
  a="Without it, a word never seen with a class gets probability 0, which zeroes out the whole product. Adding alpha to every count keeps all probabilities above zero.",
  p="Its probabilities are poorly calibrated even when its ranking is good."),

E(C, "K-means clustering",
  "Group data into k clusters by repeatedly assigning points to the nearest centroid.",
  k="kmeans centroid inertia elbow silhouette clustering segmentation",
  w="K-means minimises the within-cluster sum of squares (inertia).",
  h="1) Pick k starting centroids (k-means++). 2) Assign each point to its nearest centroid. 3) Move each centroid to the mean of its points. 4) Repeat until nothing changes. Choose k with the elbow method or the silhouette score. It assumes roughly round, similar-sized clusters and needs scaled features.",
  u="Customer segmentation, colour quantisation, grouping documents.",
  x=r'''
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
for k in range(2, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(X_s)
    print(k, round(km.inertia_), round(silhouette_score(X_s, km.labels_), 3))
''',
  q="When does K-means fail?",
  a="On non-round or nested shapes, clusters of very different sizes or densities, strong outliers, and unscaled features. DBSCAN or Gaussian mixture models handle some of these."),

E(C, "Hierarchical clustering and DBSCAN",
  "Clustering without fixing k in advance: a merge tree, or density-based groups.",
  k="agglomerative dendrogram linkage dbscan eps min_samples density noise",
  w="Agglomerative clustering merges the closest clusters step by step into a tree (dendrogram). DBSCAN grows clusters from dense regions and marks sparse points as noise.",
  h="Hierarchical: the linkage (ward, complete, average) defines the distance between clusters; cut the dendrogram at a height to get clusters. DBSCAN: eps is the neighbourhood radius and min_samples the density required. It finds arbitrary shapes and outliers but struggles when densities vary.",
  u="Taxonomies (hierarchical); geographic hotspots and anomaly detection (DBSCAN).",
  x=r'''
from sklearn.cluster import DBSCAN, AgglomerativeClustering
labels = DBSCAN(eps=0.5, min_samples=5).fit_predict(X_s)       # -1 = noise
groups = AgglomerativeClustering(n_clusters=4, linkage='ward').fit_predict(X_s)
''',
  q="DBSCAN vs K-means?",
  a="K-means needs k, assumes round clusters and assigns every point to a cluster. DBSCAN needs eps and min_samples, finds arbitrary shapes and labels outliers as noise, but is sensitive to eps when densities vary."),

E(C, "PCA",
  "Rotate the data onto its directions of greatest variance and keep the top few.",
  k="principal component analysis dimensionality reduction eigenvectors svd explained variance",
  w="Principal components are orthogonal directions (eigenvectors of the covariance matrix). Each explains a share of the variance (its eigenvalue).",
  h="Standardise the features, compute the components (in practice with SVD), and keep enough to explain, say, 95% of the variance. Components are linear mixes of the original features, so they're harder to interpret. PCA is unsupervised: it ignores the label.",
  u="Reducing dimensions before KNN or clustering, 2D plots of high-dimensional data, removing multicollinearity.",
  x=r'''
from sklearn.decomposition import PCA
pca = PCA(n_components=0.95).fit(X_tr_s)      # keep 95% of variance
print(pca.n_components_, pca.explained_variance_ratio_[:3])
X_tr_p = pca.transform(X_tr_s)
''',
  q="Why must you scale before PCA?",
  a="PCA follows variance, so a feature in large units (income in rupees) would dominate the first component just because of its scale.",
  p="PCA keeps variance, not class separation: a low-variance direction can still be the one that predicts the label."),

E(C, "Precision, recall, F1 and the confusion matrix",
  "Count TP, FP, FN and TN, then pick the metric that matches your costs.",
  k="confusion matrix precision recall f1 macro micro weighted accuracy tp fp fn tn",
  w="Precision = TP / (TP + FP): of everything flagged, how much was right. Recall = TP / (TP + FN): of the real positives, how many we caught. F1 = 2PR / (P + R).",
  h="Raising the threshold usually raises precision and lowers recall. Macro-F1 averages each class's F1 equally (good when classes are imbalanced); weighted F1 weights by class size; micro-F1 pools all counts (equal to accuracy for single-label multiclass).",
  u="Fraud and disease screening (recall matters); spam filters (precision matters).",
  x=r'''
100 transactions, 10 fraud. The model flags 8: 6 fraud, 2 normal.
TP = 6, FP = 2, FN = 4, TN = 88
Precision = 6/8  = 0.75
Recall    = 6/10 = 0.60
F1        = 2 × 0.75 × 0.60 / 1.35 = 0.667
Accuracy  = 94/100 = 0.94   (looks great, misses 40% of fraud)
''',
  q="Why is accuracy misleading for fraud detection?",
  a="With 1% fraud, predicting 'not fraud' for everything scores 99% accuracy and catches nothing. Use recall, precision, F1 or PR-AUC, chosen by the cost of a missed fraud versus a false alarm.",
  p="With several imbalanced classes, report macro-F1 so that small classes count as much as large ones."),

E(C, "ROC-AUC vs PR-AUC",
  "Threshold-free ranking metrics; PR-AUC is the honest one when positives are rare.",
  k="roc auc auroc pr curve average precision tpr fpr",
  w="The ROC curve plots TPR (recall) against FPR at every threshold; its AUC is the chance a random positive is scored above a random negative. The PR curve plots precision against recall.",
  h="ROC-AUC of 0.5 is random and 1.0 is perfect. With rare positives, FPR stays tiny even with many false positives, so ROC-AUC can look great while precision is poor. PR-AUC's baseline is the positive rate (for example 0.01), so it exposes that.",
  u="Comparing classifiers; out-of-distribution detection (how well a confidence score separates known from unseen classes).",
  x=r'''
from sklearn.metrics import roc_auc_score, average_precision_score
roc_auc_score(y_te, proba)            # ROC-AUC
average_precision_score(y_te, proba)  # PR-AUC (average precision)
''',
  q="ROC-AUC is 0.95, but the fraud team says most alerts are false. How?",
  a="With very few positives, even a small false-positive rate produces far more false alarms than there are true frauds, so precision is low. Report PR-AUC, or precision at the threshold you'll actually use."),

E(C, "Regression metrics: MAE, MSE, RMSE, R²",
  "How far off the predictions are, and which metric tells the truth.",
  k="mae mse rmse r2 r-squared mape regression error",
  w="MAE = mean |y − ŷ|. MSE = mean (y − ŷ)². RMSE = √MSE, in the target's units. R² = 1 − SS(residual) / SS(total).",
  h="MSE and RMSE punish large errors heavily; MAE is robust to outliers. R² is the share of variance explained: 1 is perfect, 0 equals always predicting the mean, and on test data it can go negative when the model is worse than the mean. MAPE is a percentage but breaks near zero targets.",
  u="Forecasting, pricing and demand estimation.",
  x=r'''
y  = [100, 200, 300]
ŷ  = [110, 190, 330]
errors = [-10, 10, -30]
MAE  = (10 + 10 + 30) / 3        = 16.7
MSE  = (100 + 100 + 900) / 3     = 366.7
RMSE = √366.7                    = 19.1
''',
  q="Can R² be negative?",
  a="Yes, on held-out data. It means the model predicts worse than always guessing the mean. A common cause is a model that memorised entities seen in training and is now tested on new ones."),

E(C, "Class imbalance",
  "When one class is rare, change the loss, the data or the threshold, and the metric.",
  k="imbalanced smote oversampling undersampling class_weight focal loss scale_pos_weight",
  w="Imbalance (say 1% positives) makes models favour the majority class.",
  h="Options: class weights (class_weight='balanced', scale_pos_weight), resampling (undersampling, oversampling, SMOTE on train only), threshold tuning on validation, and focal loss for deep nets. Evaluate with PR-AUC, recall at a fixed precision, or macro-F1, never plain accuracy.",
  u="Fraud, medical diagnosis, intrusion and malware detection.",
  x=r'''
from imblearn.over_sampling import SMOTE
X_res, y_res = SMOTE(random_state=0).fit_resample(X_tr, y_tr)   # train only!

# Keras: weight the rare class more
model.fit(X_tr, y_tr, class_weight={0: 1.0, 1: 20.0})
''',
  q="Why must SMOTE be applied only after the split?",
  a="SMOTE creates synthetic points by interpolating between neighbours. Run it before splitting and synthetic near-copies of test points land in training, which leaks and inflates the score.",
  p="Resampling distorts predicted probabilities; recalibrate or retune the threshold afterwards."),

E(C, "Hyperparameter tuning",
  "Search the settings a model can't learn itself, using validation scores.",
  k="grid search random search bayesian optuna gridsearchcv randomizedsearchcv",
  w="Grid search tries every combination; random search samples combinations; Bayesian optimisation (for example Optuna) uses past results to choose promising ones.",
  h="Random search beats grid search when only a few hyperparameters really matter, because it tries more distinct values of each. Use cross-validation or a fixed validation set, a log scale for learning rates and regularisation, and pruning or early stopping for bad trials.",
  u="Tuning XGBoost, SVM C and gamma, and learning rates.",
  x=r'''
from sklearn.model_selection import RandomizedSearchCV
from scipy.stats import loguniform
search = RandomizedSearchCV(LogisticRegression(max_iter=2000),
    {'C': loguniform(1e-3, 1e2)}, n_iter=30, cv=5,
    scoring='f1', random_state=0)
search.fit(X_tr, y_tr)
print(search.best_params_, search.best_score_)
''',
  q="Parameter vs hyperparameter?",
  a="Parameters are learned from the data during training (weights, tree splits). Hyperparameters are set before training and control how learning happens (learning rate, depth, C, number of layers)."),

E(C, "Feature importance and SHAP",
  "Explain which features drive predictions, overall and for one prediction.",
  k="shap permutation importance explainability interpretability xai",
  w="Permutation importance measures how much the score drops when one feature is shuffled. SHAP gives each feature a contribution to one prediction, based on Shapley values from game theory.",
  h="Impurity importance from trees is fast but biased. Permutation importance works for any model but is misleading with correlated features. SHAP values add up to (this prediction − the average prediction), giving local explanations and global summaries; TreeExplainer is fast for tree models.",
  u="Explaining credit decisions, and spotting leakage (one suspiciously dominant feature).",
  x=r'''
from sklearn.inspection import permutation_importance
r = permutation_importance(model, X_va, y_va, n_repeats=10, random_state=0)
import shap
explainer = shap.TreeExplainer(xgb_model)
shap.summary_plot(explainer.shap_values(X_va), X_va)
''',
  q="Does a high SHAP value mean the feature causes the outcome?",
  a="No. SHAP explains the model, not the world. It shows what the model relies on, including proxies and leaks, but says nothing about causal effects."),

E(C, "Group, time and out-of-distribution splits",
  "Test a model on the kind of data it will meet after deployment, not on near-copies.",
  k="generalization unseen family disjoint client holdout distribution shift ood",
  w="A random split assumes future data looks like past data. Group splits hold out whole entities, time splits hold out the future, and out-of-distribution tests hold out whole categories.",
  h="Pick the split that mimics deployment: new clients (GroupKFold by client), new days (train on the past, test on the future), new malware families (family-disjoint). The gap between the random-split score and the realistic-split score measures memorisation.",
  u="CTR and recommendation models (new users or clients), forecasting (future periods), security (new malware families), LLM evaluation (data published after the model's training cutoff).",
  x=r'''
Same model, same data, only the split changes:
Random split            F1 0.95
New-customer holdout    F1 0.61   -> the model memorised customers
''',
  q="How would you check that a model generalises before deploying it?",
  a="Ask what will be new at deployment time (users, time, categories) and hold exactly that out in validation with a group, time or category-disjoint split. Compare with a random split; a large drop means the model memorised entities rather than learning the task."),
]
