from common import E

C = 'stats'
CARDS = [
E(C, "Probability and Bayes' theorem",
  "Update a belief with evidence: P(A|B) = P(B|A)·P(A) / P(B).",
  k="bayes theorem conditional probability prior posterior likelihood base rate fallacy",
  w="Conditional probability P(A|B) is the probability of A given that B happened. Bayes' theorem turns P(B|A) into P(A|B) using the prior P(A).",
  h="Prior: belief before the evidence. Likelihood: how probable the evidence is if the hypothesis is true. Posterior: belief after the evidence. Ignoring the prior (the base rate) is the classic mistake: a very accurate test for a rare condition still produces mostly false positives.",
  u="Spam filters (naive Bayes), medical tests, fraud alerts, intrusion-detection alert triage.",
  x=r'''
Disease affects 1% of people. Test: 95% sensitivity, 5% false positive rate.
P(positive)            = 0.95 × 0.01 + 0.05 × 0.99 = 0.059
P(disease | positive)  = 0.95 × 0.01 / 0.059      = 0.161   -> only 16%
''',
  q="A fraud model is '99% accurate', yet most of its alerts are wrong. How?",
  a="Base rates. If only 0.1% of transactions are fraud, a 1% false positive rate produces about 10 false alarms for every real fraud. By Bayes' theorem the posterior depends on the prior, not just the test's accuracy."),

E(C, "Probability distributions",
  "Normal, binomial, Poisson, uniform, exponential: the shapes data usually takes.",
  k="normal gaussian binomial bernoulli poisson uniform exponential log-normal pdf pmf cdf",
  w="Normal: a symmetric bell set by the mean and standard deviation. Bernoulli and binomial: the number of successes in n yes/no trials. Poisson: the count of events in a fixed interval. Uniform: every value equally likely. Exponential: the waiting time between Poisson events.",
  h="In a normal distribution about 68% of values lie within 1 standard deviation of the mean, 95% within 2 and 99.7% within 3. Skewed data (income, transaction amounts) is often log-normal, so taking logs brings it closer to normal. A PMF gives probabilities for discrete values; a PDF gives densities for continuous ones.",
  u="Choosing models and losses, simulating data, setting anomaly thresholds, A/B test maths.",
  x=r'''
from scipy import stats
stats.norm(loc=100, scale=15).cdf(130)   # P(IQ < 130)              = 0.977
stats.binom(n=10, p=0.5).pmf(7)          # P(7 heads in 10 flips)   = 0.117
stats.poisson(mu=3).pmf(0)               # P(0 attacks | avg 3/hr)  = 0.050
''',
  q="Which distribution would you use for the number of login attempts per minute?",
  a="Poisson, as a first model for counts of independent events in a fixed interval. If the variance is much larger than the mean (bursty traffic), a negative binomial fits better."),

E(C, "Central limit theorem and standard error",
  "Averages of many samples are roughly normal, whatever the original distribution.",
  k="clt central limit theorem standard error sampling distribution law of large numbers",
  w="The central limit theorem says the mean of n independent samples is approximately normal for large n (often n ≥ 30), with standard error SE = σ / √n.",
  h="That's why confidence intervals and many tests work even for skewed data. The standard error shrinks with √n: four times the data halves the uncertainty. The law of large numbers says the sample mean converges to the true mean.",
  u="Confidence intervals for metrics, A/B tests, error bars on scores averaged across folds or seeds.",
  x=r'''
Session time standard deviation σ = 120 s
n = 100 -> SE = 120 / √100 = 12 s
n = 400 -> SE = 120 / √400 = 6 s    (4× the data, half the error)
''',
  q="Why does the central limit theorem matter in machine learning?",
  a="It justifies error bars on averaged metrics, such as the mean score over cross-validation folds or over many test examples, and it underlies A/B testing. It also tells you how many samples you need for a given precision."),

E(C, "Hypothesis testing and p-values",
  "Measure how surprising your data would be if nothing were really going on.",
  k="hypothesis test null alternative p-value significance alpha multiple testing bonferroni",
  w="The null hypothesis H0 says there's no effect. The p-value is the probability of seeing data at least this extreme if H0 were true. If p < α (often 0.05), reject H0.",
  h="Steps: state H0 and H1, choose α, pick a test, compute the statistic and the p-value, decide. A small p-value says nothing about how large or important the effect is, and p > 0.05 doesn't prove there's no effect. Testing many hypotheses inflates false positives, so correct with Bonferroni or Benjamini-Hochberg.",
  u="Comparing two models' scores, A/B tests, checking whether a feature matters.",
  x=r'''
from scipy import stats
a = [0.81, 0.83, 0.80, 0.82, 0.84]   # model A, 5 folds
b = [0.84, 0.85, 0.83, 0.86, 0.86]   # model B, the same 5 folds
stats.ttest_rel(a, b)                # paired t-test: t = -7.48, p = 0.002
''',
  q="What does a p-value of 0.03 mean?",
  a="If there were truly no effect, data at least this extreme would appear about 3% of the time. It is not the probability that the null hypothesis is true, and it doesn't measure the size of the effect."),

E(C, "Type I and II errors and statistical power",
  "False positives, false negatives, and the chance of detecting a real effect.",
  k="type i error type ii error power alpha beta sample size minimum detectable effect",
  w="Type I error: rejecting a true null hypothesis (a false positive), with probability α. Type II error: missing a real effect (a false negative), with probability β. Power = 1 − β.",
  h="Power rises with sample size, effect size and α, and falls with noise. Before an experiment, choose the smallest effect worth detecting and compute the sample size for, say, 80% power at α = 0.05.",
  u="Sizing A/B tests; it's the same trade-off as precision versus recall in a classifier.",
  x=r'''
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
h = proportion_effectsize(0.11, 0.10)          # detect a 10% -> 11% conversion lift
NormalIndPower().solve_power(effect_size=h, alpha=0.05, power=0.8)
# ≈ 14,750 users per group
''',
  q="Which is worse, a Type I or a Type II error?",
  a="It depends on the costs. In disease screening a missed case (Type II) is usually worse; for an expensive product launch a false positive (Type I) may be worse. Choose α and the sample size to reflect those costs."),

E(C, "Confidence intervals and the bootstrap",
  "A range that would contain the true value in, say, 95% of repeated experiments.",
  k="confidence interval ci bootstrap resampling margin of error uncertainty",
  w="A 95% confidence interval for a mean ≈ mean ± 1.96 × SE. For metrics without a simple formula (F1, AUC), use the bootstrap: resample the test set with replacement many times and take percentiles of the metric.",
  h="A wider interval means more uncertainty. If two models' intervals overlap heavily, the difference may be noise. The '95%' describes the procedure, not a 95% chance that this particular interval contains the true value (that's a Bayesian credible interval).",
  u="Reporting model metrics honestly, especially on small test sets.",
  x=r'''
import numpy as np
from sklearn.metrics import f1_score
rng = np.random.default_rng(0)
scores = []
for _ in range(1000):
    idx = rng.integers(0, len(y_te), len(y_te))   # resample with replacement
    scores.append(f1_score(y_te[idx], pred[idx]))
print(np.percentile(scores, [2.5, 97.5]))          # 95% CI for F1
''',
  q="Model A scores F1 0.82 and model B 0.80 on 200 test samples. Is A better?",
  a="Not necessarily. On 200 samples the interval for F1 is several points wide, so a 0.02 gap may be noise. Bootstrap both models on the same resamples, or use a paired test, before naming a winner."),

E(C, "Choosing a statistical test",
  "t-test, chi-square, ANOVA, Mann-Whitney: which test answers which question.",
  k="t-test welch paired chi-square anova mann-whitney wilcoxon non-parametric which test",
  w="Two means: t-test (independent or paired). Three or more means: ANOVA. Two categorical variables: chi-square test of independence. Non-normal data or ranks: Mann-Whitney U (independent) or Wilcoxon signed-rank (paired).",
  h="Use paired tests when the same units are measured twice (same users, same folds); they're more powerful. t-tests assume roughly normal means (the central limit theorem helps for large n). Prefer Welch's t-test, which doesn't assume equal variances.",
  u="Did a change affect behaviour? Is a category related to churn? Is model B better across folds?",
  x=r'''
from scipy import stats
stats.ttest_ind(a, b, equal_var=False)                 # Welch's t-test
stats.chi2_contingency(pd.crosstab(df.plan, df.churned))
stats.f_oneway(g1, g2, g3)                             # one-way ANOVA
stats.mannwhitneyu(a, b)                               # non-parametric
''',
  q="How would you test whether churn depends on the subscription plan?",
  a="Build a contingency table of plan × churned and run a chi-square test of independence. If it's significant, compare churn rates per plan (or the residuals) to see which plans differ."),

E(C, "A/B testing",
  "Randomly split users between variants and test whether the difference is real.",
  k="ab test experiment control treatment conversion peeking sample ratio mismatch guardrail",
  w="An A/B test randomly assigns users to control (A) or treatment (B), measures a pre-chosen metric, and uses a statistical test to decide whether B beats A.",
  h="Choose the metric and minimum detectable effect, compute the sample size, randomise by user, and run for whole weeks to cover weekly patterns. Don't stop early when results look good (peeking inflates false positives). Then test, and check guardrail metrics such as latency and errors. Watch for novelty effects and sample ratio mismatch.",
  u="Shipping a new ranking model, a prompt change or a UI change.",
  x=r'''
from statsmodels.stats.proportion import proportions_ztest
conversions = [530, 600]
users = [5000, 5000]
stat, p = proportions_ztest(conversions, users)
# A 10.6%, B 12.0% -> z = 2.21, p = 0.027
''',
  q="Your new model wins offline. How do you prove it helps users?",
  a="Run an online A/B test on the business metric (clicks, conversion, resolution rate) with a pre-computed sample size, randomised by user, with guardrail metrics, and ship only if it wins there. Offline gains often don't carry over one-to-one."),

E(C, "Correlation vs causation",
  "Two variables moving together doesn't mean one causes the other.",
  k="correlation causation pearson spearman confounder simpson's paradox causal inference",
  w="Pearson correlation measures linear association, from −1 to 1. Spearman correlation measures monotonic association using ranks and is robust to outliers.",
  h="Correlation can come from a confounder (ice cream sales and drownings both rise in summer), reverse causation, or chance. Causal claims need randomised experiments or causal methods (difference-in-differences, instrumental variables, causal graphs). Simpson's paradox: a trend inside every group can reverse when the groups are combined.",
  u="Feature analysis, and explaining why feature importance isn't a causal claim.",
  x=r'''
df[['ads', 'sales']].corr(method='pearson')
df[['ads', 'sales']].corr(method='spearman')
# r = 0.8 between ad spend and sales; both may be driven by the festive season
''',
  q="Customers who use feature X churn less. Should we push everyone to use X?",
  a="Not on that evidence alone: engaged customers may both use X and churn less (a confounder). Run an experiment, such as promoting X to a random group, to measure the causal effect."),

E(C, "Linear algebra for ML",
  "Vectors, dot products, matrix multiplication and decompositions: the language of models.",
  k="linear algebra vector matrix dot product transpose eigenvalue eigenvector svd rank norm",
  w="A dataset is a matrix X (n rows × d features). A dense layer is a matrix multiplication plus a bias. A dot product measures how aligned two vectors are; a norm measures length.",
  h="Multiplying (n×d)·(d×k) gives (n×k): the inner dimensions must match. Eigenvectors of the covariance matrix are PCA's directions. SVD factorises any matrix as UΣVᵀ and underlies PCA, recommenders and low-rank tricks such as LoRA. L2 norm ‖x‖ = √Σx²; L1 norm = Σ|x|.",
  u="Reading model code, and understanding attention (Q·Kᵀ), embeddings and PCA.",
  x=r'''
import numpy as np
X = np.random.rand(32, 20)    # batch of 32, 20 features
W = np.random.rand(20, 64)    # dense layer weights
(X @ W).shape                 # (32, 64)
u, v = np.array([1, 2]), np.array([3, 4])
u @ v                         # 1×3 + 2×4 = 11
np.linalg.norm(u)             # √5 = 2.236
''',
  q="In attention with 10 tokens of dimension 64, what shape is Q·Kᵀ?",
  a="Q and K are 10×64, so Kᵀ is 64×10 and Q·Kᵀ is 10×10: one score for every pair of tokens."),

E(C, "Calculus for ML",
  "Derivatives, partial derivatives, gradients and the chain rule.",
  k="calculus derivative partial derivative gradient chain rule jacobian hessian",
  w="A derivative is a rate of change. A partial derivative changes one variable and holds the rest fixed. The gradient ∇f is the vector of all partial derivatives and points uphill.",
  h="Training moves the weights opposite the gradient. The chain rule, d/dx f(g(x)) = f'(g(x))·g'(x), is what backpropagation applies layer by layer. Handy derivatives: x² gives 2x; sigmoid gives σ(1 − σ); tanh gives 1 − tanh²; ReLU gives 1 if x > 0, else 0.",
  u="Understanding backprop, optimizers and why some activations cause vanishing gradients.",
  x=r'''
f(w)  = (3w − 6)²
f'(w) = 2(3w − 6) × 3 = 18w − 36
at w = 1: f' = −18  -> increasing w lowers f
minimum where f' = 0: w = 2
''',
  q="Why is the sigmoid's derivative a problem in deep networks?",
  a="σ' = σ(1 − σ) is at most 0.25, so multiplying it through many layers shrinks gradients towards zero: vanishing gradients."),

E(C, "Maximum likelihood (MLE) and MAP",
  "Fit parameters by maximising the likelihood of the data, optionally with a prior.",
  k="maximum likelihood estimation mle map maximum a posteriori prior negative log likelihood",
  w="Maximum likelihood estimation picks the parameters that make the observed data most probable. MAP (maximum a posteriori) also multiplies in a prior over the parameters.",
  h="Minimising MSE is MLE under Gaussian noise; minimising cross-entropy is MLE for classification. A Gaussian prior on the weights turns MAP into L2 regularisation; a Laplace prior gives L1. In practice we minimise the negative log-likelihood, because sums of logs are numerically stable.",
  u="Explaining where loss functions and regularisation come from.",
  x=r'''
Coin: 7 heads in 10 flips
MLE:                    p = 7/10 = 0.70
MAP, Beta(2, 2) prior:  p = (7 + 1) / (10 + 2) = 0.667   (pulled towards 0.5)
''',
  q="Why does L2 regularisation correspond to a Gaussian prior?",
  a="With a Gaussian prior on the weights, the log-prior is −Σw²/(2σ²). Maximising the posterior therefore adds a penalty proportional to Σw², which is exactly the L2 term."),

E(C, "Entropy, cross-entropy and KL divergence",
  "Information measures behind classification losses, tree splits and distillation.",
  k="entropy cross entropy kl divergence information theory bits nats",
  w="Entropy H(p) = −Σ p·log p measures uncertainty. Cross-entropy H(p, q) = −Σ p·log q is the cost of describing p using q. KL divergence = H(p, q) − H(p) ≥ 0 measures how far q is from p.",
  h="Classifiers minimise cross-entropy between true labels and predictions. Decision trees use entropy for splits. KL divergence appears in VAEs, the RLHF penalty and knowledge distillation. KL isn't symmetric: KL(p‖q) ≠ KL(q‖p).",
  u="Understanding losses, tree splits, VAEs and RLHF.",
  x=r'''
Fair coin:          H = −(0.5·log2 0.5 + 0.5·log2 0.5) = 1 bit
Coin with p = 0.9:  H = 0.469 bits (less uncertain)
True [1, 0], predicted [0.8, 0.2]: cross-entropy = −ln 0.8 = 0.223
''',
  q="How are cross-entropy and KL divergence related?",
  a="H(p, q) = H(p) + KL(p‖q). With fixed true labels H(p) is constant, so minimising cross-entropy is the same as minimising the KL divergence from the true distribution."),
]
