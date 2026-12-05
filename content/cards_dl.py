from common import E

C = 'dl'
CARDS = [
E(C, "Perceptron and MLP",
  "Layers of weighted sums with non-linear activations in between.",
  k="neuron dense layer multilayer perceptron universal approximator xor",
  w="A neuron computes a = f(w·x + b). A multilayer perceptron stacks dense layers so it can learn non-linear functions.",
  h="Without non-linear activations, stacked layers collapse into a single linear layer. With them, an MLP can approximate almost any function. A single perceptron can't learn XOR; one hidden layer can.",
  u="Tabular deep learning, and classification heads on top of CNNs and transformers.",
  x=r'''
import tensorflow as tf
model = tf.keras.Sequential([
    tf.keras.Input(shape=(20,)),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(1, activation='sigmoid')])
# params: 20×64 + 64 = 1,344, then 64×1 + 1 = 65 -> 1,409 total
''',
  q="Why do we need non-linear activation functions?",
  a="A chain of linear functions is still linear, so without non-linearities a deep network is no more expressive than logistic regression. Non-linearities let it bend decision boundaries."),

E(C, "Activation functions",
  "Sigmoid, tanh, ReLU, Leaky ReLU, GELU and softmax: what each is for.",
  k="relu sigmoid tanh softmax gelu leaky relu dying relu output layer",
  w="Sigmoid 1/(1+e^(−x)) outputs 0..1. Tanh outputs −1..1 and is zero-centred. ReLU = max(0, x). Leaky ReLU = max(0.01x, x). GELU is a smooth ReLU used in transformers. Softmax turns a vector into probabilities that sum to 1.",
  h="Hidden layers: ReLU, or GELU in transformers. Output layer: sigmoid for binary or multi-label, softmax for single-label multiclass, linear for regression. Sigmoid and tanh saturate, so gradients vanish in deep stacks. ReLU units can 'die' (always output 0) with a high learning rate; Leaky ReLU fixes that.",
  u="Picking the right output activation is a common interview check.",
  x=r'''
softmax([2.0, 1.0, 0.1]) = [0.659, 0.242, 0.099]
relu(-3) = 0      relu(2.5) = 2.5
sigmoid(0) = 0.5  sigmoid(4) = 0.982
''',
  q="Sigmoid or softmax for multi-label classification (an image can have several tags)?",
  a="Sigmoid on each output with binary cross-entropy, because the labels aren't mutually exclusive. Softmax forces the probabilities to compete and sum to 1, which suits single-label multiclass."),

E(C, "Forward pass and backpropagation",
  "Use the chain rule to get every weight's gradient in one backward pass.",
  k="backprop chain rule gradient gradienttape autodiff",
  w="The forward pass computes the outputs and the loss. The backward pass sends ∂L/∂(output) back layer by layer with the chain rule, giving ∂L/∂w for every weight.",
  h="For a layer z = Wx + b, a = f(z): δ = ∂L/∂z = (∂L/∂a) ⊙ f'(z); ∂L/∂W = δ·xᵀ; the error passed to the previous layer is Wᵀδ. Frameworks do this automatically (tf.GradientTape). The backward pass costs about as much as the forward pass.",
  u="Every neural network you train.",
  x=r'''
x = 2, w = 0.5, y = 3
forward:  ŷ = w·x = 1,   L = (ŷ − y)² = 4
backward: dL/dŷ = 2(ŷ − y) = −4,  dŷ/dw = x = 2  ->  dL/dw = −8
update (lr 0.1): w = 0.5 − 0.1 × (−8) = 1.3
new ŷ = 2.6, new L = 0.16
''',
  q="What does tf.GradientTape do?",
  a="It records operations during the forward pass so TensorFlow can compute the gradient of a target (the loss) with respect to variables (the weights) by automatic differentiation. Custom training loops use it to do backprop."),

E(C, "Loss functions",
  "MSE, MAE, Huber, binary and categorical cross-entropy, hinge: match the loss to the task.",
  k="cross entropy bce cce sparse categorical crossentropy from_logits huber hinge log loss",
  w="Regression: MSE (punishes big errors), MAE (robust), Huber (MSE near zero, MAE further out). Binary classification: BCE = −[y·log p + (1−y)·log(1−p)]. Multiclass: categorical cross-entropy = −Σ y·log p. SVMs: hinge = max(0, 1 − y·f(x)).",
  h="In Keras, sparse_categorical_crossentropy takes integer labels and categorical_crossentropy takes one-hot labels. from_logits=True means the model outputs raw scores and the loss applies sigmoid or softmax itself, which is numerically more stable.",
  u="Choosing compile(loss=...) correctly.",
  x=r'''
True class = cat
p(cat) = 0.8 -> CE = −ln(0.8) = 0.223
p(cat) = 0.1 -> CE = −ln(0.1) = 2.303   (confident mistakes cost a lot)

model.compile(loss=tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True))
''',
  q="sparse_categorical_crossentropy vs categorical_crossentropy?",
  a="Same loss, different label format: sparse takes integer class ids like 3; categorical takes one-hot vectors like [0, 0, 0, 1]. Sparse saves memory when there are many classes.",
  p="If the last layer already applies softmax, don't also set from_logits=True."),

E(C, "Optimizers: SGD, momentum, RMSprop, Adam, AdamW",
  "How each optimizer adapts the weight update.",
  k="adam adamw sgd momentum rmsprop adagrad weight decay optimizer",
  w="Momentum keeps a running average of gradients to smooth and speed up descent. RMSprop divides by a running average of squared gradients, giving each parameter its own learning rate. Adam combines both with bias correction. AdamW applies weight decay separately from the gradient update.",
  h="Adam's defaults: lr 0.001, β1 0.9, β2 0.999. Adam converges fast with little tuning; well-tuned SGD with momentum sometimes generalises better on vision tasks. AdamW is the standard for transformers and fine-tuning.",
  u="compile(optimizer=...) in every Keras model; LLM fine-tuning uses AdamW.",
  x=r'''
opt = tf.keras.optimizers.AdamW(learning_rate=3e-4, weight_decay=1e-4)
opt = tf.keras.optimizers.SGD(learning_rate=0.01, momentum=0.9, nesterov=True)
model.compile(optimizer=opt, loss='binary_crossentropy', metrics=['AUC'])
''',
  q="Why use AdamW instead of Adam with an L2 penalty?",
  a="In Adam, an L2 term is added to the gradient and then divided by the adaptive denominator, so weights with large gradients get less regularisation. AdamW subtracts weight decay directly from the weights, which regularises evenly and generalises better."),

E(C, "Learning rate and schedules",
  "The most important hyperparameter, and how to change it during training.",
  k="learning rate schedule cosine decay warmup reducelronplateau step decay nan loss",
  w="Schedules change the learning rate over training: step decay, exponential decay, cosine decay, warmup and ReduceLROnPlateau.",
  h="Warmup (a small learning rate for the first steps) stabilises transformers and large batches. Cosine decay lowers the rate smoothly towards zero. ReduceLROnPlateau cuts it when validation loss stalls. A learning-rate range test (raise the rate until the loss explodes) finds a good maximum.",
  u="Fine-tuning pretrained models (small rates, about 1e-5 to 1e-4) versus training from scratch (about 1e-3).",
  x=r'''
sched = tf.keras.optimizers.schedules.CosineDecay(
    initial_learning_rate=1e-3, decay_steps=10_000)
opt = tf.keras.optimizers.Adam(learning_rate=sched)
cb = tf.keras.callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3)
''',
  q="Your loss turns NaN after a few steps. What do you try?",
  a="Lower the learning rate, check the inputs for NaN, inf and unscaled values, add gradient clipping (clipnorm), make sure the loss can't take log(0) (use from_logits=True), and with mixed precision make sure loss scaling is on."),

E(C, "Weight initialisation",
  "Start weights at a scale that keeps signals and gradients stable through the layers.",
  k="xavier glorot he initialization kernel_initializer symmetry",
  w="Xavier/Glorot: variance 2/(fan_in + fan_out), for tanh and sigmoid. He: variance 2/fan_in, for ReLU.",
  h="All-zero weights make every neuron identical, and the symmetry never breaks. Weights that are too large explode activations; too small and they vanish. Keras Dense layers default to glorot_uniform; use he_normal for deep ReLU networks.",
  u="Training deep networks from scratch.",
  x=r'''
tf.keras.layers.Dense(256, activation='relu', kernel_initializer='he_normal')
# fan_in = 512 -> He std = √(2/512) = 0.0625
''',
  q="Why not initialise all weights to zero?",
  a="Every neuron in the layer would compute the same output and get the same gradient, so they stay identical forever and the layer behaves like a single neuron."),

E(C, "Vanishing and exploding gradients",
  "Gradients shrink or blow up as they're multiplied back through many layers.",
  k="vanishing exploding gradient clipping residual connections clipnorm",
  w="Backprop multiplies many derivatives. If they're mostly below 1 (sigmoid's derivative is at most 0.25), gradients vanish; if they're above 1, gradients explode.",
  h="Fixes for vanishing: ReLU-family activations, He initialisation, batch or layer normalisation, residual connections (ResNet), and LSTM or GRU gates for sequences. Fixes for exploding: gradient clipping, a lower learning rate, normalisation.",
  u="Why deep plain networks and vanilla RNNs were hard to train.",
  x=r'''
10 sigmoid layers: 0.25^10 ≈ 9.5e-7  -> the first layers barely learn

# gradient clipping in Keras
tf.keras.optimizers.Adam(learning_rate=1e-3, clipnorm=1.0)
''',
  q="How do residual connections help?",
  a="y = F(x) + x gives the gradient a direct identity path back to earlier layers, so it doesn't have to pass through every non-linearity and shrink. That's what made networks with 50 to 150 or more layers trainable."),

E(C, "Batch normalisation and layer normalisation",
  "Normalise activations so training is faster and more stable.",
  k="batchnorm layernorm normalization gamma beta moving mean",
  w="BatchNorm normalises each feature or channel over the batch, then applies a learnable scale (γ) and shift (β). LayerNorm normalises over the features of each single sample.",
  h="BatchNorm uses batch statistics in training and running averages at inference, and behaves badly with tiny batches. LayerNorm doesn't depend on batch size, so transformers and RNNs use it. BatchNorm keeps 4 values per channel: γ and β are trainable; the moving mean and variance aren't.",
  u="CNNs (BatchNorm) and transformers (LayerNorm).",
  x=r'''
x = tf.keras.layers.Conv2D(64, 3, padding='same', use_bias=False)(x)
x = tf.keras.layers.BatchNormalization()(x)
x = tf.keras.layers.Activation('relu')(x)
# BatchNorm on 64 channels: 256 params (128 trainable, 128 non-trainable)
''',
  q="Why can you set use_bias=False right before BatchNorm?",
  a="BatchNorm subtracts the mean and then adds its own β shift, so a bias in the previous layer is cancelled out and only wastes parameters.",
  p="When fine-tuning with BatchNorm layers, keep them in inference mode (training=False) or the small new batches wreck their statistics."),

E(C, "Dropout",
  "Randomly zero units during training so the network can't rely on any single one.",
  k="dropout regularization inverted dropout rate",
  w="At each training step, dropout zeroes units with probability p and scales the survivors by 1/(1−p) (inverted dropout). Nothing is dropped at inference.",
  h="It acts like training an ensemble of thinned networks. Typical rates are 0.2 to 0.5 in dense layers, lower in conv layers. Keras applies dropout only when training=True, which fit() handles for you.",
  u="Regularising dense layers and classification heads.",
  x=r'''
x = tf.keras.layers.Dense(256, activation='relu')(x)
x = tf.keras.layers.Dropout(0.5)(x)
# training:  [2.0, 1.0, 3.0, 4.0] -> [4.0, 0, 0, 8.0]  (half zeroed, rest ×2)
# inference: [2.0, 1.0, 3.0, 4.0] unchanged
''',
  q="Why scale by 1/(1−p) during training?",
  a="So each unit's expected output is the same in training and at inference. With inverted dropout the scaling happens during training, so inference needs no change."),

E(C, "Early stopping",
  "Stop training when validation stops improving, and keep the best weights.",
  k="early stopping patience restore_best_weights overfitting callback",
  w="Monitor a validation metric each epoch and stop after it fails to improve for 'patience' epochs.",
  h="It's a regulariser: training stops before the model starts fitting noise. Use restore_best_weights=True, and pair it with ModelCheckpoint so the best model is saved to disk.",
  u="Almost every Keras training run.",
  x=r'''
es = tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5,
                                      restore_best_weights=True)
model.fit(ds_tr, validation_data=ds_va, epochs=100, callbacks=[es])
''',
  q="Is early stopping a form of regularisation?",
  a="Yes. It limits how far the weights move from their starting values, an effect similar to L2, and it chooses model complexity using validation data.",
  p="You've now tuned on that validation set, so report the final score on a separate test set."),

E(C, "Convolution layers",
  "Slide small learned filters over the input to detect local patterns.",
  k="cnn conv2d kernel filter stride padding same valid output size feature map 1x1",
  w="A conv layer has K filters, each F×F×C(in). Each filter produces one feature map. Weight sharing and local connections make it far cheaper than a dense layer on images.",
  h="Output size = ⌊(W − F + 2P) / S⌋ + 1, where W is the input width, F the filter size, P the padding and S the stride. 'same' padding keeps the size at stride 1; 'valid' means no padding. Early layers learn edges; later layers learn textures and parts.",
  u="Images, plus 1D convolutions for audio, sequences and byte streams.",
  x=r'''
Input 64×64×3, Conv2D(32, 3), padding 'valid', stride 1
Output: (64 − 3 + 0)/1 + 1 = 62 -> 62×62×32
Params: (3×3×3)×32 + 32 = 896
''',
  q="What does a 1×1 convolution do?",
  a="It mixes channels at each pixel without looking at neighbours, so it changes depth cheaply, for example cutting 256 channels to 64 before an expensive 3×3 conv (bottleneck blocks in ResNet and Inception).",
  p="C(in) is the number of input channels (1 for grayscale, 3 for RGB, or the previous layer's filter count), not the image size."),

E(C, "Pooling and global average pooling",
  "Downsample feature maps; global average pooling replaces a huge Flatten.",
  k="max pooling average pooling gap globalaveragepooling2d downsampling",
  w="Max pooling keeps the strongest activation in each window; average pooling keeps the mean. Global average pooling (GAP) averages each whole feature map down to one number.",
  h="Pooling layers have no parameters. 2×2 pooling with stride 2 halves the height and width. GAP turns 8×8×128 into 128 values, which shrinks the dense head and its overfitting.",
  u="Almost every CNN classifier.",
  x=r'''
Flatten 8×8×128 = 8,192 -> Dense(256): 8,192×256 + 256 = 2,097,408 params
GAP             -> 128  -> Dense(256):   128×256 + 256 =    33,024 params
''',
  q="Max pooling vs average pooling?",
  a="Max pooling keeps the strongest detected feature and adds some translation invariance, which is good for detecting presence. Average pooling keeps overall intensity and is smoother; GAP at the end of a network is average pooling over the whole map."),

E(C, "Counting parameters",
  "Formulas to count trainable parameters in common layers.",
  k="parameter count params dense conv lstm gru embedding model.summary",
  w="Dense: in×out + out. Conv2D: F×F×C(in)×K + K. BatchNorm: 2×C trainable. Embedding: vocab×dim. LSTM: 4×((x + h)×h + h). GRU in Keras (reset_after=True): 3×((x + h)×h + 2h).",
  h="Pooling, Flatten, Dropout and activation layers have 0 parameters. model.summary() prints the counts; check them by hand to show you understand the architecture.",
  u="Exam numericals, and explaining model size in interviews (a small CNN can be under 1M parameters; ResNet50 is about 25.6M).",
  x=r'''
LSTM(32) on input dim 10:  4 × ((10 + 32)×32 + 32) = 4 × 1,376 = 5,504
Embedding(10,000, 128):    10,000 × 128 = 1,280,000
Conv2D(64, 5) on 32 channels: 5×5×32×64 + 64 = 51,264
''',
  q="Why does an LSTM have 4 times the parameters of a simple RNN with the same size?",
  a="It has four sets of weights and biases (forget, input and output gates plus the candidate cell state), each the same shape as the single set in a vanilla RNN."),

E(C, "Transfer learning and fine-tuning",
  "Reuse a model pretrained on a large dataset: train a new head, then optionally unfreeze.",
  k="transfer learning fine tuning pretrained imagenet resnet freeze feature extraction",
  w="Feature extraction: freeze the pretrained base and train only a new head. Fine-tuning: then unfreeze some top layers and train with a small learning rate.",
  h="Match the base model's preprocessing (resnet50.preprocess_input). Train the head first so its large random gradients don't wreck the pretrained weights, then unfreeze with a learning rate around 1e-5. Keep BatchNorm layers in inference mode. It works best when the source and target domains are related.",
  u="Small labelled datasets such as medical or industrial images. Grayscale images can reuse RGB models by copying the channel three times.",
  x=r'''
base = tf.keras.applications.ResNet50(include_top=False, weights='imagenet',
                                      input_shape=(224, 224, 3))
base.trainable = False
inp = tf.keras.Input((224, 224, 3))
x = tf.keras.applications.resnet50.preprocess_input(inp)
x = base(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
out = tf.keras.layers.Dense(5, activation='softmax')(x)
model = tf.keras.Model(inp, out)
''',
  q="Why train the head before unfreezing the base?",
  a="A new head starts random, so its early gradients are large and would flow into the pretrained layers and destroy useful features. Training the head first, then unfreezing with a small learning rate, adapts the base gently.",
  p="Pretraining doesn't fix a distribution shift: if test data differs fundamentally (new categories), a big pretrained model can fail just like a small one."),

E(C, "Data augmentation",
  "Create label-preserving variations of the training data to improve generalisation.",
  k="augmentation randomflip randomrotation mixup cutout",
  w="Images: flips, rotations, crops, zoom, colour jitter, cutout, mixup. Text: back-translation, synonym swaps. Audio: noise, time shifts.",
  h="Augmentation must preserve the label: flipping a chest X-ray swaps left and right anatomy, and rotating a 6 can make a 9. Apply it to training data only. Keras augmentation layers are active only during training.",
  u="Image classification with limited data, and Kaggle competitions.",
  x=r'''
aug = tf.keras.Sequential([
    tf.keras.layers.RandomFlip('horizontal'),
    tf.keras.layers.RandomRotation(0.05),
    tf.keras.layers.RandomZoom(0.1)])
ds_tr = ds_tr.map(lambda x, y: (aug(x, training=True), y),
                  num_parallel_calls=tf.data.AUTOTUNE)
''',
  q="Would you augment malware images with rotations?",
  a="No. A malware image is a byte sequence laid out row by row; rotating it creates byte orders that never occur in real files. Augmentation has to match real variation in the domain."),

E(C, "RNNs and backpropagation through time",
  "Process a sequence step by step, carrying a hidden state forward.",
  k="rnn recurrent bptt hidden state sequence time series",
  w="h(t) = tanh(Wxh·x(t) + Whh·h(t−1) + b), y(t) = Why·h(t). The same weights are used at every time step.",
  h="Backpropagation through time unrolls the network over the sequence and sums the gradients from every step. Long sequences multiply many Whh terms together, so gradients vanish or explode, which is why vanilla RNNs forget long-range context. Truncated BPTT limits how far back gradients flow.",
  u="Older models for text, time series and speech, now mostly replaced by transformers.",
  x=r'''
Daily sales [9, 7, 6, 10] -> predict the next day
t=1: h1 = tanh(Wx·9  + Wh·h0 + b)
t=2: h2 = tanh(Wx·7  + Wh·h1 + b)
...  prediction comes from the last hidden state
''',
  q="Why do RNNs struggle with long sequences?",
  a="Gradients pass through the same recurrent weight at every step, so over many steps they shrink or grow exponentially and early tokens fade. LSTMs, GRUs and attention address this."),

E(C, "LSTM and GRU",
  "Gated RNNs that learn what to keep, forget and output.",
  k="lstm gru forget gate input gate output gate cell state",
  w="An LSTM has a cell state c(t) and three gates: forget f, input i and output o. A GRU merges these into update and reset gates and has no separate cell state.",
  h="f = σ(Wf·[h(t−1), x(t)] + bf). c(t) = f ⊙ c(t−1) + i ⊙ c̃(t). h(t) = o ⊙ tanh(c(t)). The additive cell update lets gradients flow over long spans. A GRU has fewer parameters and often performs about as well.",
  u="Time series forecasting, sequence labelling, small-data NLP.",
  x=r'''
model = tf.keras.Sequential([
    tf.keras.Input(shape=(30, 1)),     # 30 time steps, 1 feature
    tf.keras.layers.LSTM(64),
    tf.keras.layers.Dense(1)])
# use return_sequences=True when stacking LSTM layers
''',
  q="What does the forget gate do?",
  a="It outputs a value between 0 and 1 for each part of the cell state and multiplies the old cell state by it, so the network learns what to keep (near 1) and what to erase (near 0)."),

E(C, "Seq2seq encoder-decoder",
  "An encoder reads the input sequence; a decoder writes the output sequence.",
  k="seq2seq encoder decoder teacher forcing beam search translation",
  w="The encoder compresses the source into a context (originally its final hidden state). The decoder generates target tokens one at a time, feeding each output back in.",
  h="Teacher forcing feeds the true previous token during training. A single fixed context vector is a bottleneck for long sentences; attention fixed that by letting the decoder look at every encoder state. Decoding uses greedy or beam search.",
  u="Machine translation and summarisation; the ancestor of the transformer.",
  x=r'''
English 'I am happy' -> encoder states h1, h2, h3
Decoder: <start> -> 'Main' -> 'khush' -> 'hoon' -> <end>
''',
  q="What is teacher forcing, and its downside?",
  a="Feeding the ground-truth previous token to the decoder during training, which speeds up learning. At inference the model must use its own predictions, so early mistakes compound (exposure bias)."),

E(C, "Attention and self-attention",
  "Each token builds its representation as a mix of all tokens, weighted by relevance.",
  k="attention self-attention query key value qkv scaled dot product multi-head",
  w="Attention(Q, K, V) = softmax(Q·Kᵀ / √d)·V. Queries ask, keys are matched against queries, and values are what gets mixed.",
  h="Each token is projected into a query, a key and a value. Dot products of a query with every key give scores; dividing by √d keeps them from saturating the softmax; the resulting weights average the values. In self-attention, Q, K and V come from the same sequence. Multi-head attention runs several attentions in parallel to capture different relations. Cost grows with n² in sequence length.",
  u="The core of every transformer and LLM.",
  x=r'''
'The animal didn't cross the street because it was tired'
When encoding 'it', attention puts high weight on 'animal',
so the vector for 'it' carries that meaning.
''',
  q="Why divide by √d in scaled dot-product attention?",
  a="Dot products of d-dimensional vectors grow with d, which pushes the softmax into regions with tiny gradients. Dividing by √d keeps the scores at a stable scale."),

E(C, "Transformer architecture",
  "Stacks of self-attention and feed-forward blocks with residuals and layer norm, and no recurrence.",
  k="transformer positional encoding multi-head causal mask cross attention residual",
  w="Each block has multi-head self-attention, then a position-wise feed-forward network, each wrapped in a residual connection and layer normalisation. Positional encodings (sinusoidal, learned or rotary) supply word order.",
  h="With no recurrence, all positions are processed in parallel, so training scales on GPUs. Decoders use a causal mask so a token can't see future tokens. Encoder-decoder models add cross-attention from the decoder to the encoder outputs.",
  u="LLMs (GPT, Claude, Llama), BERT, vision transformers, speech models.",
  x=r'''
Decoder-only LLM block (pre-norm):
x = x + MaskedMultiHeadAttention(LayerNorm(x))
x = x + FeedForward(LayerNorm(x))
Repeat N times -> linear layer -> softmax over the vocabulary
''',
  q="Why did transformers replace RNNs?",
  a="They process all tokens in parallel instead of step by step, so they train much faster on GPUs, and attention connects any two positions directly, so long-range dependencies don't fade through many recurrent steps."),

E(C, "Encoder-only, decoder-only and encoder-decoder models",
  "BERT, GPT and T5: what each family is good at.",
  k="bert gpt t5 masked language modeling causal encoder decoder",
  w="Encoder-only models (BERT) read the whole input in both directions and are trained with masked language modelling. Decoder-only models (GPT, Llama, Claude) predict the next token with causal masking. Encoder-decoder models (T5, BART) map an input sequence to an output sequence.",
  h="Encoders give strong embeddings for classification, NER and retrieval. Decoders generate text and are what chat LLMs are. Encoder-decoders suit translation and summarisation.",
  u="Picking a model: a small encoder for RAG embeddings, a decoder LLM for generation.",
  x=r'''
Classify CVE descriptions by weakness type -> fine-tune an encoder
Write a triage summary                    -> decoder LLM
Translate an advisory                     -> encoder-decoder or a decoder LLM
''',
  q="Why use an encoder model for embeddings instead of a chat LLM?",
  a="Encoders read text in both directions and are trained (often contrastively) to produce one comparable vector per text, so they're small, fast and accurate for similarity search. A chat LLM is far larger and slower and isn't trained to produce comparable embeddings."),
]
