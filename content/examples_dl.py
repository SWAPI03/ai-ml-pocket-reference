S = {}
def s(t, story, opts, outcome):
    S[t] = [story, [list(o) for o in opts], outcome]

# ---------------- deep learning ----------------
s("Perceptron and MLP",
  "Manav predicts customer churn from 30 numeric features that interact in complex ways.",
  [("A single perceptron", False, "Can only draw a straight-line boundary."),
   ("An MLP with two hidden layers", True, "Learns non-linear interactions between the features."),
   ("A huge transformer", False, "Massive overkill for 30 tabular features.")],
  "He compares the MLP with gradient boosting and keeps whichever wins on validation.")
s("Activation functions",
  "Riya builds a model that tags photos with several labels at once: 'beach', 'sunset', 'people'.",
  [("Softmax output", False, "Forces labels to compete and sum to 1, so one photo can't strongly be several things."),
   ("A sigmoid for each label", True, "Gives every label its own independent probability."),
   ("ReLU output", False, "Not bounded between 0 and 1, so it isn't a probability.")],
  "She uses ReLU in the hidden layers and a sigmoid per label with binary cross-entropy.")
s("Forward pass and backpropagation",
  "Abhinav writes a custom training loop to add a special penalty to the loss.",
  [("Work out the gradients by hand", False, "Error-prone and slow to write."),
   ("tf.GradientTape (automatic backprop)", True, "Records the forward pass and computes every gradient exactly."),
   ("Numerical finite differences", False, "Far too slow for millions of weights.")],
  "He wraps the forward pass in GradientTape, adds his penalty to the loss and applies the gradients.")
s("Loss functions",
  "Naina predicts house prices, and a few mansions have extreme prices.",
  [("MSE", False, "Squaring lets the few mansions dominate training."),
   ("Huber loss", True, "Behaves like MSE for normal errors and like MAE for big ones, so outliers don't take over."),
   ("Cross-entropy", False, "That's for classification, not prices.")],
  "With Huber loss the model fits typical homes better without ignoring the mansions.")
s("Optimizers: SGD, momentum, RMSprop, Adam, AdamW",
  "Kabir is fine-tuning a transformer for text classification.",
  [("Plain SGD", False, "Needs careful tuning and converges slowly here."),
   ("Adam with an L2 penalty", False, "The penalty gets scaled unevenly by Adam's adaptive steps."),
   ("AdamW", True, "The standard for transformers: adaptive steps with weight decay applied properly.")],
  "AdamW with a 2e-5 learning rate and warmup trains stably.")
s("Learning rate and schedules",
  "Simran's loss drops fast for 5 epochs, then bounces around without improving.",
  [("Keep the same learning rate", False, "The steps are now too big to settle into a minimum."),
   ("Lower it over time (cosine decay or ReduceLROnPlateau)", True, "Big steps early, small careful steps later."),
   ("Restart with a tiny learning rate", False, "Training would crawl from the very start.")],
  "ReduceLROnPlateau halves the rate whenever validation loss stalls, and the loss settles lower.")
s("Weight initialisation",
  "Aman trains a 20-layer ReLU network from scratch, and the loss won't move.",
  [("All weights set to zero", False, "Every neuron in a layer learns the same thing."),
   ("Large random weights", False, "Activations explode through 20 layers."),
   ("He initialisation", True, "Scaled for ReLU, so signals keep a steady size through every layer.")],
  "With he_normal, the loss starts falling from the first epoch.")
s("Vanishing and exploding gradients",
  "Deepika trains a 50-layer CNN, and its first layers barely change.",
  [("Sigmoid activations everywhere", False, "Their small gradients make vanishing worse."),
   ("Residual connections plus batch norm", True, "Shortcuts give gradients a direct path back to the early layers."),
   ("Train for longer", False, "Doesn't help when the gradients are nearly zero.")],
  "She switches to a ResNet-style network, and every layer learns.")
s("Batch normalisation and layer normalisation",
  "Mohit builds a small transformer, and his batches are tiny (size 4).",
  [("BatchNorm", False, "Statistics from 4 samples are noisy, and it behaves differently at inference."),
   ("LayerNorm", True, "Normalises each sample on its own, independent of batch size, as transformers do."),
   ("No normalisation", False, "Training becomes unstable.")],
  "He uses LayerNorm, and training is stable even with tiny batches.")
s("Dropout",
  "Rekha's image classifier reaches 99% training accuracy but only 80% on validation.",
  [("Add more layers", False, "More capacity means more overfitting."),
   ("Dropout plus data augmentation", True, "Stops the network relying on any one feature and shows it more varied images."),
   ("Train for more epochs", False, "It's already memorising.")],
  "With Dropout(0.5) in the head and augmentation, validation rises to 88%.")
s("Early stopping",
  "Arnav doesn't know how many epochs to train for.",
  [("A fixed 200 epochs", False, "Probably overfits long before 200."),
   ("EarlyStopping with restore_best_weights", True, "Stops when validation stops improving and keeps the best epoch."),
   ("A fixed 5 epochs", False, "May stop before the model has learned enough.")],
  "Training stops at epoch 23 and keeps the weights from epoch 18, the best one.")
s("Convolution layers",
  "Tanya classifies 224 × 224 photos of plant leaves into 10 diseases.",
  [("Dense layers on raw pixels", False, "150,528 inputs per image: huge, slow, and blind to the fact that nearby pixels belong together."),
   ("Convolution layers", True, "Small shared filters spot lesions and edges anywhere on the leaf, with far fewer weights."),
   ("Logistic regression on pixels", False, "Can't learn shapes or textures.")],
  "A small CNN, or better a pretrained one, learns the disease patterns well.")
s("Pooling and global average pooling",
  "Varsha's CNN ends with Flatten and a Dense layer holding 2 million parameters, and it overfits.",
  [("Keep Flatten", False, "A huge dense head that memorises the training images."),
   ("GlobalAveragePooling before Dense", True, "Turns each feature map into one number, cutting the head to about 33,000 parameters."),
   ("Remove the dense head", False, "Then there's no classifier.")],
  "With GAP the head has 98% fewer parameters, and the model generalises better.")
s("Counting parameters",
  "Faizan's model must fit inside a phone app under 20 MB, and he's choosing between two designs.",
  [("Train both and check the file sizes", False, "Hours of training just to measure size."),
   ("Count parameters by formula first", True, "Parameters × 4 bytes (float32) gives the size in seconds."),
   ("Guess", False, "Risky for a hard limit.")],
  "Design A has 3.2M parameters (about 13 MB) and fits; design B has 25M and doesn't.")
s("Transfer learning and fine-tuning",
  "Monika has only 600 labelled X-ray images for detecting pneumonia.",
  [("Train a CNN from scratch", False, "600 images aren't enough to learn good features."),
   ("Fine-tune a pretrained ImageNet model", True, "Reuses learned edges and textures, and only has to adapt to X-rays."),
   ("Classic ML on raw pixels", False, "Can't capture image structure.")],
  "She freezes EfficientNet, trains a new head, then fine-tunes the top layers with a small learning rate.")
s("Data augmentation",
  "Sahil trains a model to read handwritten digits on bank cheques.",
  [("Random horizontal flips", False, "A flipped 2 isn't a 2, and 6 and 9 can swap."),
   ("Small rotations, shifts and stroke-thickness changes", True, "Matches how real handwriting varies."),
   ("No augmentation", False, "The model overfits the limited samples.")],
  "Label-preserving augmentation adds two points of accuracy.")
s("RNNs and backpropagation through time",
  "Pallavi predicts the next hour's electricity load from the last 24 hours.",
  [("A small RNN", True, "24 steps is short, so a small RNN works and is easy to train."),
   ("A transformer", False, "Overkill for one short sequence."),
   ("Ignore the order and use averages", False, "Loses the daily pattern.")],
  "A small RNN beats the 'same as yesterday' baseline; she'd try an LSTM for longer histories.")
s("LSTM and GRU",
  "Nitin predicts machine failure from 500 time steps of sensor data, where early warning signs matter.",
  [("A simple RNN", False, "Forgets signals from hundreds of steps back."),
   ("An LSTM or GRU", True, "Gates keep important early signals across long sequences."),
   ("Average all readings", False, "Throws away when the warning signs happened.")],
  "A GRU, with fewer parameters than an LSTM, matches its accuracy and trains faster.")
s("Seq2seq encoder-decoder",
  "Bhavna builds a model that turns long support emails into one-line summaries.",
  [("A classifier", False, "Outputs a label, not new text."),
   ("An encoder-decoder (seq2seq)", True, "Reads one sequence and writes another of a different length."),
   ("Copy the first sentence", False, "Often misses the actual issue.")],
  "She fine-tunes a pretrained encoder-decoder (T5-style) rather than building one from scratch.")
s("Attention and self-attention",
  "Kush translates long legal sentences, and his old seq2seq model forgets how each sentence started.",
  [("A bigger context vector", False, "Still squeezes the whole sentence into one fixed vector."),
   ("Add attention", True, "The decoder looks back at every input word and focuses on the relevant ones."),
   ("Split sentences at random points", False, "Breaks the meaning.")],
  "With attention, long sentences translate correctly; the same idea powers transformers.")
s("Transformer architecture",
  "Megha's team trains a language model on a large text corpus and wants to use many GPUs efficiently.",
  [("An LSTM", False, "Processes tokens one at a time, so it parallelises poorly."),
   ("A transformer", True, "Processes all tokens in parallel and connects distant words directly."),
   ("Bag of words", False, "Ignores word order.")],
  "The transformer trains much faster on GPUs and handles long-range context.")
s("Encoder-only, decoder-only and encoder-decoder models",
  "Ravi needs embeddings for document search and a chatbot that writes answers.",
  [("A decoder LLM for both", False, "Large and slow for embeddings, and not trained to produce comparable vectors."),
   ("An encoder for search, a decoder for answers", True, "Each is built for its job: small, fast embeddings and fluent generation."),
   ("An encoder for both", False, "Encoders can't write long answers.")],
  "He uses a sentence-transformer for retrieval and a decoder LLM to write the answer.")
s("Autoencoders and VAEs",
  "Shalini detects defective parts on a line where defects are rare and each one looks different.",
  [("A supervised classifier", False, "Too few defect examples, and new defect types keep appearing."),
   ("An autoencoder trained only on good parts", True, "Anything it can't reconstruct well gets flagged as unusual."),
   ("Manual inspection only", False, "Slow and inconsistent.")],
  "Parts with reconstruction error above a threshold go to a human for checking.")
s("GANs",
  "Tushar needs to generate many realistic face images per second for a game.",
  [("A diffusion model", False, "Higher quality, but needs many denoising steps per image."),
   ("A GAN (StyleGAN-style)", True, "One forward pass per image, so it's very fast."),
   ("Stock photos", False, "Limited and can't be customised.")],
  "He uses a GAN for speed and accepts a little less variety than diffusion would give.")
s("Diffusion models",
  "Ankita builds a tool that creates product images from text prompts for an online store.",
  [("A GAN", False, "Harder to train and to control with detailed text prompts."),
   ("A text-to-image diffusion model", True, "Follows prompts closely and produces varied, high-quality images."),
   ("Template collages", False, "Can't create new scenes.")],
  "She uses a latent diffusion model fine-tuned on the store's visual style.")

# ---------------- computer vision ----------------
s("Images as data",
  "Rohit deploys a pretrained classifier using OpenCV and gets terrible predictions.",
  [("Retrain the model", False, "The model is fine; the input is wrong."),
   ("Match the training preprocessing: RGB order, size, scaling", True, "OpenCV loads BGR, and the model expects RGB with its own normalisation."),
   ("Add more layers", False, "Has nothing to do with the bug.")],
  "After converting BGR to RGB and using the model's preprocess function, accuracy is back.")
s("CNN architectures",
  "Isha needs an image model that runs in real time on a budget Android phone.",
  [("ResNet152", False, "Accurate, but far too slow and large for the phone."),
   ("MobileNetV3 or EfficientNet-B0", True, "Designed for phones: few parameters and fast inference."),
   ("VGG16", False, "About 138M parameters, so it's large and slow.")],
  "MobileNetV3 runs in real time with acceptable accuracy.")
s("Object detection",
  "Raj counts vehicles in live traffic-camera video for a city dashboard.",
  [("An image classifier", False, "Says 'cars present', not how many or where."),
   ("A real-time detector such as YOLO", True, "Puts a box on every vehicle, fast enough for live video."),
   ("Two-stage Faster R-CNN", False, "Accurate but too slow for many live streams on modest GPUs.")],
  "YOLO counts vehicles in each frame, and tracking stops the same car being counted twice.")
s("IoU, mAP and Dice",
  "Nupur compares two tumour detectors, and doctors need boxes that sit tightly on the tumour.",
  [("Accuracy", False, "Doesn't measure where the boxes are."),
   ("mAP@0.5 only", False, "Loose boxes still count as correct."),
   ("mAP@[0.5:0.95]", True, "Averages over strict IoU thresholds, so it rewards tight boxes.")],
  "Model A wins on strict mAP, even though both look the same at 0.5.")
s("Image segmentation",
  "Aditya measures the exact area of crop damage in drone images for insurance claims.",
  [("Classification", False, "Says 'damaged', not how much."),
   ("Bounding boxes", False, "Boxes include healthy crop around irregular damage."),
   ("Semantic segmentation (U-Net)", True, "Labels every pixel, so the damaged area can be measured precisely.")],
  "U-Net masks give the damaged area in square metres for each field.")
s("Vision transformers and CLIP",
  "Sakshi must sort 100,000 product photos into 40 new categories, with no labelled examples.",
  [("Train a CNN", False, "Needs labelled images she doesn't have."),
   ("CLIP zero-shot", True, "Compares each photo with text like 'a photo of a sofa', with no training needed."),
   ("Label them by hand", False, "Weeks of work.")],
  "CLIP labels most photos correctly, and she hand-checks only the low-confidence ones.")
s("Grad-CAM and shortcut learning",
  "Yuvraj's pneumonia model scores 97%, but he worries it's using the wrong clues.",
  [("Trust the accuracy", False, "High scores can come from shortcuts such as hospital markers."),
   ("Run Grad-CAM on many predictions", True, "Shows whether the model looks at the lungs or at text in the corner."),
   ("Add more data blindly", False, "Won't reveal what the model relies on.")],
  "Grad-CAM shows attention on a corner marker, so he crops it out and retrains.")
s("Other vision tasks: OCR, pose, tracking, face recognition",
  "Mansi automates reading invoice numbers and totals from scanned PDFs.",
  [("An image classifier", False, "Can't read text."),
   ("OCR plus a layout-aware extractor", True, "OCR reads the text; a layout model or LLM works out which number is the total."),
   ("Manual data entry", False, "Slow and error-prone at scale.")],
  "Most invoices are processed automatically, and unclear ones are flagged for a person.")

# ---------------- NLP ----------------
s("Text preprocessing",
  "Ritu builds two text models: TF-IDF spam detection and BERT sentiment analysis.",
  [("Heavy cleaning for both", False, "Removing 'not' and casing hurts BERT."),
   ("Heavy cleaning for TF-IDF, minimal for BERT", True, "TF-IDF benefits from normalising; BERT's tokenizer expects near-raw text."),
   ("No cleaning for either", False, "TF-IDF picks up noise from URLs and numbers.")],
  "Each model gets the preprocessing it needs, and both improve.")
s("Bag of words and TF-IDF",
  "Ajay must route 10,000 support tickets a day to 8 teams, and he has 50,000 labelled tickets.",
  [("TF-IDF + logistic regression", True, "A strong, fast, explainable baseline to start with."),
   ("A large LLM for every ticket", False, "Costly at 10,000 tickets a day."),
   ("Keyword rules", False, "Break as wording changes.")],
  "TF-IDF + logistic regression reaches 89% accuracy; he'll try fine-tuned BERT only if that's not enough.")
s("Word embeddings: Word2Vec, GloVe, FastText",
  "Komal analyses product reviews full of misspellings like 'gr8' and 'awsum'.",
  [("Word2Vec", False, "Has no vector for words it never saw."),
   ("FastText", True, "Builds vectors from sub-word pieces, so misspellings still get sensible vectors."),
   ("One-hot words", False, "No idea that words can be similar.")],
  "FastText handles the noisy text well as a lightweight option.")
s("Core NLP tasks",
  "Harish must pull company names, dates and amounts out of contracts.",
  [("Text classification", False, "Gives one label per document, not the details inside it."),
   ("Named entity recognition", True, "Labels each token, so it extracts every name, date and amount."),
   ("Summarisation", False, "Rewrites the text instead of extracting exact fields.")],
  "He fine-tunes an NER model and checks its extractions against a small labelled set.")
s("Text generation metrics: BLEU, ROUGE, perplexity",
  "Prachi evaluates a model that summarises news articles.",
  [("BLEU", False, "Built for translation, and focused on precision."),
   ("ROUGE plus human or LLM-judge review", True, "ROUGE measures coverage of key content; review catches factual errors that word overlap misses."),
   ("Perplexity", False, "Measures how surprised a language model is, not summary quality.")],
  "She tracks ROUGE-L automatically and reviews 50 sampled summaries for accuracy every release.")
s("Fine-tuning a BERT-style classifier",
  "Jatin detects phishing emails with 20,000 labelled examples, and TF-IDF has plateaued.",
  [("A bigger TF-IDF model", False, "Already plateaued; it can't capture subtle wording."),
   ("Fine-tune DistilBERT", True, "Understands context such as urgent requests, and is small enough to serve cheaply."),
   ("Prompt a large LLM for every email", False, "Costly and slower at this volume.")],
  "DistilBERT raises F1 by 6 points and runs on a CPU server.")
