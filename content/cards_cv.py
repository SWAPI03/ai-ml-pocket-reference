from common import E

C = 'cv'
CARDS = [
E(C, "Images as data",
  "Pixels, channels, normalisation and resizing.",
  k="image pixel channel rgb bgr grayscale normalization resize tensor shape preprocessing",
  w="An image is an array of height × width × channels (3 for RGB, 1 for grayscale), with pixel values from 0 to 255. Video adds a time dimension.",
  h="Resize to the model's input size, scale to 0..1 or standardise with the dataset's mean and std (ImageNet statistics for pretrained models), and keep the channel order the model expects: OpenCV loads BGR, most models expect RGB. TensorFlow batches have shape (batch, height, width, channels).",
  u="Every vision pipeline.",
  x=r'''
img = tf.io.read_file('cat.jpg')
img = tf.image.decode_jpeg(img, channels=3)       # (H, W, 3), uint8
img = tf.image.resize(img, (224, 224)) / 255.0    # float32 in 0..1
batch = tf.expand_dims(img, 0)                    # (1, 224, 224, 3)
''',
  q="A pretrained model performs terribly in production. Which preprocessing bugs would you check?",
  a="Channel order (BGR vs RGB), scaling (0..255 vs 0..1 vs ImageNet normalisation), resize method and aspect ratio, and image orientation (EXIF rotation). Any mismatch with the training preprocessing breaks a pretrained model."),

E(C, "CNN architectures",
  "From LeNet to EfficientNet: the idea each landmark architecture introduced.",
  k="lenet alexnet vgg inception googlenet resnet mobilenet efficientnet densenet convnext backbone depthwise separable",
  w="LeNet (1998): conv + pooling for digits. AlexNet (2012): a deep CNN on GPUs with ReLU and dropout. VGG (2014): stacks of 3×3 convs. Inception: parallel filter sizes and 1×1 bottlenecks. ResNet (2015): residual connections, 50 to 152 layers. MobileNet: depthwise separable convs for phones. EfficientNet: scales depth, width and resolution together.",
  h="The trend is deeper networks made trainable (BatchNorm, residuals) and cheaper layers (1×1 and depthwise convs). ConvNeXt modernised CNNs to compete with vision transformers.",
  u="Choosing a backbone: MobileNet or EfficientNet-B0 for edge devices, ResNet or larger EfficientNets for accuracy, ViTs when you have lots of data or strong pretraining.",
  x=r'''
tf.keras.applications.MobileNetV3Small(weights='imagenet')   # about 2.5M params, phones
tf.keras.applications.EfficientNetB0(weights='imagenet')     # about 5.3M params
tf.keras.applications.ResNet50(weights='imagenet')           # about 25.6M params
''',
  q="What is a depthwise separable convolution?",
  a="A standard convolution split into a depthwise conv (one filter per input channel) and a 1×1 pointwise conv that mixes channels. For 3×3 kernels it cuts computation roughly 8 to 9 times with little accuracy loss, which is why MobileNet uses it."),

E(C, "Object detection",
  "Find which objects are in an image and where, as labelled boxes.",
  k="object detection yolo faster r-cnn ssd retinanet detr anchors bounding box nms",
  w="Detectors output bounding boxes, class labels and confidence scores. Two-stage detectors (Faster R-CNN) propose regions, then classify them. One-stage detectors (YOLO, SSD, RetinaNet) predict boxes in a single pass. DETR uses a transformer and predicts a set of boxes directly.",
  h="Many detectors predict offsets from anchor boxes; newer ones are anchor-free. Non-maximum suppression (NMS) removes duplicate boxes that overlap a higher-scoring box beyond an IoU threshold. The loss combines classification and box regression. YOLO models trade a little accuracy for real-time speed.",
  u="Self-driving, retail shelf monitoring, CCTV analytics, defect inspection, lesion detection.",
  x=r'''
from ultralytics import YOLO
model = YOLO('yolov8n.pt')
results = model('street.jpg', conf=0.25)
for box in results[0].boxes:
    print(box.cls, box.conf, box.xyxy)    # class, score, corners
''',
  q="What does non-maximum suppression do?",
  a="It keeps the highest-scoring box for an object and removes other boxes of the same class that overlap it by more than an IoU threshold (say 0.5), so each object is reported once."),

E(C, "IoU, mAP and Dice",
  "How detection and segmentation results are scored.",
  k="iou intersection over union map mean average precision coco dice coefficient",
  w="IoU = area of overlap / area of union between a predicted and a true box. A detection counts as correct when IoU ≥ a threshold (often 0.5). mAP averages precision over recall levels for each class, then averages over classes.",
  h="mAP@0.5 uses one IoU threshold; COCO's mAP@[0.5:0.95] averages over thresholds from 0.5 to 0.95, which rewards tight boxes. For segmentation, Dice = 2|A∩B| / (|A| + |B|) is common.",
  u="Comparing detectors and segmentation models.",
  x=r'''
Box A: (0,0) to (4,4), area 16      Box B: (2,2) to (6,6), area 16
Overlap: (2,2) to (4,4) = 4
IoU = 4 / (16 + 16 − 4) = 0.143  -> not a match at threshold 0.5
''',
  q="Why can mAP@0.5 look good while the boxes are sloppy?",
  a="At IoU 0.5 a fairly loose box still counts as correct. mAP@[0.5:0.95] averages over stricter thresholds, so it rewards precise localisation."),

E(C, "Image segmentation",
  "Label every pixel: semantic, instance and panoptic segmentation.",
  k="segmentation semantic instance panoptic u-net mask r-cnn sam segment anything dice loss",
  w="Semantic segmentation gives each pixel a class. Instance segmentation also separates individual objects (car 1, car 2). Panoptic segmentation does both.",
  h="U-Net has an encoder that downsamples, a decoder that upsamples, and skip connections that carry fine detail across. Mask R-CNN adds a mask head to Faster R-CNN. Losses: pixel-wise cross-entropy, often combined with Dice loss for small or imbalanced masks. Segment Anything (SAM) produces masks from prompts such as points or boxes.",
  u="Tumour masks in medical images, roads and pedestrians in driving, land use in satellite imagery.",
  x=r'''
Input 256×256×3 -> U-Net -> output 256×256×C (a score per class per pixel)
mask = tf.argmax(pred, axis=-1)    # (256, 256): a class id for every pixel
''',
  q="Why does U-Net use skip connections?",
  a="Downsampling loses spatial detail. Skip connections pass high-resolution encoder features to the matching decoder layers, so the masks have sharp, well-placed boundaries."),

E(C, "Vision transformers and CLIP",
  "Transformers on image patches, and models that match images with text.",
  k="vit vision transformer patch embedding clip zero-shot multimodal image text",
  w="A Vision Transformer (ViT) splits an image into patches (for example 16×16), embeds each patch as a token and runs a transformer encoder. CLIP trains an image encoder and a text encoder so matching image-caption pairs get similar embeddings.",
  h="ViTs need lots of data or pretraining, because they have weaker built-in assumptions about images than CNNs. CLIP enables zero-shot classification: embed the image and prompts like 'a photo of a dog', then pick the closest text. Multimodal LLMs connect a vision encoder to a language model.",
  u="Searching images by text, zero-shot labelling, content moderation, multimodal assistants.",
  x=r'''
224×224 image, 16×16 patches -> (224/16)² = 196 patch tokens + 1 [CLS] token
CLIP zero-shot:
  similarity(image, 'a photo of a cat') = 0.31
  similarity(image, 'a photo of a dog') = 0.22   -> predict 'cat'
''',
  q="When would you choose a CNN over a ViT?",
  a="With small datasets, limited compute or edge deployment, a CNN's built-in locality usually wins. ViTs shine with large-scale pretraining and are strong backbones when fine-tuned from good pretrained weights."),

E(C, "Grad-CAM and shortcut learning",
  "Heatmaps showing which image regions drove a prediction.",
  k="grad-cam saliency map explainability heatmap shortcut learning spurious correlation",
  w="Grad-CAM weights the last conv layer's feature maps by the gradient of the class score, producing a coarse heatmap of the regions that mattered.",
  h="Take the gradients of the target class score with respect to the last conv feature maps, average them per channel to get weights, sum the weighted maps, apply ReLU, and upsample to image size. It often exposes shortcut learning, such as a model looking at a hospital's text marker instead of the lungs.",
  u="Debugging vision models and building trust in medical and safety settings.",
  x=r'''
conv = model.get_layer('conv5_block3_out')
grad_model = tf.keras.Model(model.inputs, [conv.output, model.output])
with tf.GradientTape() as tape:
    maps, preds = grad_model(img)
    score = preds[:, class_id]
grads = tape.gradient(score, maps)                    # (1, 7, 7, 2048)
weights = tf.reduce_mean(grads, axis=(1, 2))          # (1, 2048)
cam = tf.nn.relu(tf.reduce_sum(maps * weights[:, None, None, :], axis=-1))   # (1, 7, 7)
''',
  q="What is shortcut learning?",
  a="When a model relies on a spurious cue that correlates with the label in the training data (a watermark, a scanner marker, a background) instead of the real signal. It scores well on similar data and fails elsewhere; Grad-CAM and out-of-distribution tests help reveal it."),

E(C, "Other vision tasks: OCR, pose, tracking, face recognition",
  "Reading text, finding keypoints, following objects across frames, matching identities.",
  k="ocr tesseract paddleocr pose estimation keypoints tracking deepsort bytetrack kalman face recognition arcface triplet loss",
  w="OCR reads text in images (Tesseract, PaddleOCR, transformer OCR). Pose estimation finds body keypoints. Tracking links detections across video frames (SORT, DeepSORT, ByteTrack). Face recognition compares face embeddings.",
  h="Tracking-by-detection runs a detector on each frame, predicts where existing tracks move (Kalman filter), and matches detections to tracks by IoU and appearance (Hungarian algorithm). Recognition systems use metric learning (triplet loss, ArcFace) so images of the same identity land close together in embedding space.",
  u="Document processing, fitness apps, traffic analytics, cell tracking in microscopy, access control.",
  x=r'''
Tracking-by-detection, each frame:
1. detect boxes
2. predict where each existing track moved (Kalman filter)
3. match detections to tracks by IoU and appearance (Hungarian algorithm)
4. start new tracks, end tracks that stay unmatched
''',
  q="How does face verification work without a classifier for every person?",
  a="A network maps each face to an embedding trained with a metric-learning loss. Two faces belong to the same person if their embeddings are closer than a threshold, so adding a new person needs one reference image, not retraining."),
]
