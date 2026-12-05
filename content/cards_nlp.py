from common import E

C = 'nlp'
CARDS = [
E(C, "Text preprocessing",
  "Tokenise and normalise text: lowercasing, stopwords, stemming, lemmatisation.",
  k="text preprocessing tokenization stopwords stemming lemmatization regex nltk spacy cleaning",
  w="Classic NLP pipelines clean text before turning it into features: split it into tokens, lowercase it, strip punctuation and URLs, remove stopwords, and reduce words to a root. Stemming chops suffixes; lemmatisation maps to the dictionary form.",
  h="Stemming is crude and fast ('studies' becomes 'studi'); lemmatisation is accurate but slower ('studies' becomes 'study'). Transformer models need far less cleaning: use their own tokenizer on near-raw text, because stopwords and casing can carry meaning ('not', 'US' vs 'us').",
  u="TF-IDF baselines, search engines, topic models.",
  x=r'''
import spacy
nlp = spacy.load('en_core_web_sm')
doc = nlp('The attackers were exploiting unpatched servers')
[t.lemma_ for t in doc if not t.is_stop and t.is_alpha]
# ['attacker', 'exploit', 'unpatched', 'server']
''',
  q="Should you remove stopwords before sentiment analysis?",
  a="Be careful: 'not' and 'no' are on many stopword lists but flip sentiment ('not good'). For transformer models, don't remove stopwords at all."),

E(C, "Bag of words and TF-IDF",
  "Represent documents as word counts, weighted by how rare each word is.",
  k="bag of words tf-idf tfidf countvectorizer tfidfvectorizer n-grams sparse matrix",
  w="Bag of words counts each word in a document and ignores order. TF-IDF multiplies term frequency by inverse document frequency, idf = log(N / df), so words common to every document get low weight.",
  h="n-grams (pairs or triples of words) capture short phrases like 'not good'. The result is a large sparse matrix that works very well with linear models (logistic regression, linear SVM) as a fast, strong baseline. It doesn't capture meaning: 'car' and 'automobile' look unrelated.",
  u="Spam and ticket classification baselines, keyword search, document similarity.",
  x=r'''
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, max_features=50_000)
X = vec.fit_transform(texts)            # sparse matrix (n_docs, n_terms)
clf = LogisticRegression(max_iter=1000).fit(X, labels)
''',
  q="Why is TF-IDF plus logistic regression still worth trying?",
  a="It trains in seconds, is easy to explain (the top-weighted words), and often comes close to much bigger models on simple classification. It sets the baseline any transformer must beat to justify its cost."),

E(C, "Word embeddings: Word2Vec, GloVe, FastText",
  "Dense vectors where words used in similar contexts get similar vectors.",
  k="word2vec glove fasttext word embeddings skip-gram cbow analogy static embeddings",
  w="Word2Vec learns vectors by predicting a word from its neighbours (CBOW) or the neighbours from a word (skip-gram). GloVe factorises word co-occurrence counts. FastText adds sub-word pieces, so it handles rare and misspelled words.",
  h="Embeddings capture relations: vector('king') − vector('man') + vector('woman') ≈ vector('queen'). Each word gets one vector whatever the context, so 'bank' (river) and 'bank' (money) share a vector. Contextual models like BERT fixed that.",
  u="Features for older NLP models, similarity search, and the idea behind every modern embedding.",
  x=r'''
from gensim.models import Word2Vec
m = Word2Vec(sentences=tokenized_docs, vector_size=100, window=5,
             min_count=2, sg=1)          # sg=1 -> skip-gram
m.wv.most_similar('malware', topn=3)
''',
  q="What's the difference between Word2Vec and BERT embeddings?",
  a="Word2Vec gives one static vector per word. BERT produces contextual vectors, so the same word gets a different vector in each sentence depending on its meaning there."),

E(C, "Core NLP tasks",
  "Classification, NER, POS tagging, question answering, summarisation, translation.",
  k="ner named entity recognition pos tagging text classification question answering summarization translation sentiment bio tags",
  w="Text classification gives one label per document (sentiment, topic, spam). Token classification gives one label per token (named entities, parts of speech). Extractive QA returns a span of the context. Generation tasks produce summaries, translations or answers.",
  h="Most tasks now start from a pretrained transformer: an encoder with a classification head for labelling, or a decoder or encoder-decoder for generation. NER usually uses BIO tags (B-ORG, I-ORG, O). Prompting an LLM zero-shot is a strong baseline before fine-tuning.",
  u="Pulling product and vendor names from documents (NER), routing support tickets (classification), summarising reports.",
  x=r'''
from transformers import pipeline
ner = pipeline('ner', aggregation_strategy='simple')
ner('Apache Log4j is used by Minecraft servers')
# a list of entities, each with a group such as ORG or MISC, the text and a score
''',
  q="How would you extract vendor and product names from security advisories?",
  a="Bootstrap labels with an LLM prompt or a pretrained NER model, correct a few hundred examples by hand, then fine-tune a token-classification model with BIO tags for speed and consistency, evaluating with entity-level F1."),

E(C, "Text generation metrics: BLEU, ROUGE, perplexity",
  "How generated text is scored automatically, and where those scores fall short.",
  k="bleu rouge perplexity bertscore meteor generation metrics summarization translation evaluation",
  w="BLEU measures n-gram precision against reference translations. ROUGE measures n-gram recall (ROUGE-L uses the longest common subsequence) and is common for summaries. Perplexity = exp(average negative log-likelihood): how surprised a language model is by text. BERTScore compares contextual embeddings.",
  h="N-gram metrics reward word overlap, not meaning, so a correct paraphrase can score low. Perplexity compares language models on the same tokenizer and data, not task quality. For LLM outputs, rubric-based evaluation by humans or an LLM judge is now common.",
  u="Translation and summarisation benchmarks; tracking language-model training.",
  x=r'''
Reference: 'the patch fixes the overflow'
Candidate: 'the patch fixes the buffer overflow'
Unigram precision = 5/6, unigram recall = 5/5  -> high ROUGE-1 recall
Mean NLL = 2.1 nats/token -> perplexity = exp(2.1) = 8.2
''',
  q="Why isn't BLEU enough to evaluate a chatbot?",
  a="It only counts n-gram overlap with reference answers, so it penalises correct answers worded differently and can reward fluent wrong ones. Chatbots need rubric-based human or LLM-judge evaluation of correctness, groundedness and helpfulness."),

E(C, "Fine-tuning a BERT-style classifier",
  "Put a classification head on a pretrained encoder and train it on labelled text.",
  k="bert distilbert fine tuning text classification kerashub keras_hub transformers",
  w="The [CLS] token's final hidden state (or a pooled output) feeds a small classification layer, and the whole model is fine-tuned with a small learning rate for 2 to 4 epochs.",
  h="Tokenise with the model's own tokenizer (truncate and pad to a maximum length), use a learning rate around 2e-5 to 5e-5, and evaluate on a held-out set. DistilBERT is about 40% smaller and 60% faster while keeping most of BERT's accuracy.",
  u="Ticket routing, toxicity detection, intent classification, phishing email detection.",
  x=r'''
import keras_hub
clf = keras_hub.models.DistilBertTextClassifier.from_preset(
    'distil_bert_base_en_uncased', num_classes=2)
clf.fit(x=train_texts, y=train_labels, batch_size=16, epochs=3)
clf.predict(['Your account is locked, click here to verify'])
''',
  q="Why use a small learning rate when fine-tuning BERT?",
  a="The pretrained weights already encode useful language knowledge. Large updates would overwrite it (catastrophic forgetting) and make training unstable, so small rates adapt the model gently.",
  p="Recent Hugging Face Transformers releases are dropping TensorFlow model classes; for Keras, KerasHub is the maintained route."),
]
