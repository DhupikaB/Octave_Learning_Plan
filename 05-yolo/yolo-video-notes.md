# How YOLO works: my notes from the YOLO video

These notes are written up from my handwritten notes on the YOLO video, with the parts I marked "?" answered.
The calculations are worked through step by step here. The same calculations can be tried by hand in
[yolo-calculations.html](yolo-calculations.html), which opens in any browser and needs no internet.

All explanations are in my own words. Main sources:
- YOLOv1 paper, *You Only Look Once* (Redmon et al., 2016): https://arxiv.org/abs/1506.02640
- GIoU paper (Rezatofighi et al., 2019): https://arxiv.org/abs/1902.09630
- DIoU and CIoU paper (Zheng et al., 2020): https://arxiv.org/abs/1911.08287
- Ultralytics YOLO docs: https://docs.ultralytics.com/

---

## 1. Classification vs detection

**Classification** looks at one image and gives one answer: p(y | x), for example "Dog 96%".
It says *what* is in the image, but not *where*.

**Object detection** answers both *what* and *where*, for every object.
The output is a list of (class, box) pairs, for example `[(dog, B1), (human, B2)]`.

Every YOLO prediction answers three questions:

| Question | What the model outputs |
|---|---|
| Where? | box: x_c, y_c, w, h |
| Is there an object? | confidence |
| What is it? | class probabilities |

---

## 2. Box formats

There are two common ways to write the same box:

| Format | Values | Meaning |
|---|---|---|
| Centre format | (x_c, y_c, w, h) | centre point, then width and height |
| Corner format | (x_min, y_min, x_max, y_max) | top-left corner and bottom-right corner |

Converting between them:

```
x_min = x_c - w/2      x_max = x_c + w/2
y_min = y_c - h/2      y_max = y_c + h/2

x_c = (x_min + x_max)/2     w = x_max - x_min
y_c = (y_min + y_max)/2     h = y_max - y_min
```

The model's prediction is written with a hat: B̂ = (x̂, ŷ, ŵ, ĥ). The true box (the ground truth) has no hat.

**Worked example** (used all through these notes). The image is 448 × 448 pixels.
- Ground truth, corner format: (100, 120, 260, 320).
  - In centre format: x_c = 180, y_c = 220, w = 160, h = 200.
- Prediction, centre format: (190, 210, 140, 210).
  - In corner format: (120, 105, 260, 315).

---

## 3. How YOLOv1 splits the image into cells

1. The image is divided into an S × S grid. YOLOv1 uses S = 7.
2. The cell that contains the **centre** of an object is responsible for predicting that object.
3. Each cell predicts B boxes (B = 2 in YOLOv1). Each box has 5 numbers: x, y, w, h and a confidence C.

> **Correction to my notes:** I wrote "x, y → inside box". It should be **x, y are the offsets of the
> box centre inside its grid cell** (between 0 and 1). w and h are fractions of the **whole image**,
> which matches what I wrote for them.

**Worked example.** The image is 448 px and S = 7, so each cell is 448 / 7 = 64 px.
- The GT centre is (180, 220).
  - Column = floor(180 / 64) = 2, and row = floor(220 / 64) = 3. So cell (row 3, col 2) is responsible.
  - x = (180 − 2·64) / 64 = **0.8125**, and y = (220 − 3·64) / 64 = **0.4375**.
  - w = 160 / 448 = **0.357**, and h = 200 / 448 = **0.446**.

---

## 4. Confidence and class-specific score

The confidence of a box is:

```
C = Pr(Object) × IoU(truth, pred)
```

- If there is no object in the cell, C should be 0.
- If there is an object, C should equal how well the predicted box overlaps the true box.

Each cell also predicts class probabilities Pr(Class_i | Object). At test time, these are multiplied together:

```
Pr(Class_i | Object) × Pr(Object) × IoU(truth, pred) = Pr(Class_i) × IoU
                                                    = class-specific score
```

In short: **score = confidence × Pr(class | object)**.

Example: with confidence 0.7 and Pr(dog | object) = 0.8, the dog score is 0.7 × 0.8 = **0.56**.

---

## 5. The feature map chain (the "?" next to it)

My notes have this chain:

```
224×224, 3 ch → 112×112, 32 ch → 56×56, 64 ch → 28×28, 128 ch → 14×14, 256 ch → 7×7, 256 ch
```

Here is what it means:
- At each step, a layer with **stride 2** (a conv layer or a max-pool) halves the width and height.
  - 224 → 112 → 56 → 28 → 14 → 7 is five halvings, so the network shrinks the image by 2⁵ = 32 overall.
- At the same time, the number of **channels** (feature maps) grows.
  - Early layers find simple things such as edges.
  - Later layers combine those into object parts, so they need more channels.
- The last map is **7 × 7**, which is exactly the S × S grid.
  - Each of the 49 positions holds a feature vector that "looks at" one cell's area of the image, plus the area around it.
- The detection head turns each position into the prediction numbers: B·5 + C values per cell.
  - In YOLOv1 this is B = 2 boxes and C = 20 classes (Pascal VOC), so 2·5 + 20 = **30**.
  - The final output tensor is therefore **7 × 7 × 30**. This is the "detection tensor out" in my drawing.

> The video's numbers are a simplified example. The real YOLOv1 takes 448 × 448 input and has 24 conv
> layers, ending in 7 × 7 × 1024 before the head. The idea is the same.

You can change the input size and the number of steps in the HTML page to see the shapes change.

---

## 6. IoU and the better versions (the "?" on GIoU, DIoU, CIoU)

**IoU (Intersection over Union)** measures how much two boxes overlap:

```
IoU = area(B ∩ B̂) / area(B ∪ B̂)        0 ≤ IoU ≤ 1
union = area(B) + area(B̂) − intersection
```

**Worked example**
- The intersection is 140 × 195 = 27,300.
- The areas are 160 × 200 = 32,000 and 140 × 210 = 29,400.
- The union is 32,000 + 29,400 − 27,300 = 34,100.
- IoU = 27,300 / 34,100 = **0.8006**.

The problem with plain IoU as a loss: when two boxes **don't overlap at all**, IoU is 0 however far
apart they are. Then the loss gives no hint about which way to move the box. The three versions below fix this.

Each of them is used as a loss in the form **loss = 1 − (that IoU)**.

### GIoU: Generalized IoU (2019)
1. Find **C**, the smallest box that encloses both boxes.
2. Subtract the fraction of C that is empty (inside C but outside the union):
   ```
   GIoU = IoU − (area(C) − union) / area(C)        −1 ≤ GIoU ≤ 1
   ```
3. When the boxes are far apart, C is large and mostly empty, so GIoU goes negative.
   That gives the model a signal to move the boxes closer.

Example: C = (100, 105, 260, 320), so area(C) = 160 × 215 = 34,400.
GIoU = 0.8006 − (34,400 − 34,100) / 34,400 = **0.7919**.

### DIoU: Distance IoU (2020)
GIoU can be slow when one box is inside the other, because then C equals the bigger box and the extra term is 0.
DIoU directly penalises the **distance between the two centres**:

```
DIoU = IoU − ρ² / c²
```

- ρ = distance between the two box centres.
- c = length of the diagonal of the enclosing box C.

Example:
- ρ² = (180 − 190)² + (220 − 210)² = 200.
- c² = 160² + 215² = 71,825.
- DIoU = 0.8006 − 200 / 71,825 = **0.7978**.

### CIoU: Complete IoU (2020)
CIoU is DIoU plus a third term for **aspect ratio** (the shape of the box):

```
CIoU = IoU − ρ²/c² − α·v
v = (4/π²) · (arctan(w/h) − arctan(ŵ/ĥ))²      how different the shapes are
α = v / ((1 − IoU) + v)                          how much weight the shape term gets
```

So CIoU checks three things: overlap, centre distance and shape.

Example: v = 0.00305 and α = 0.0151, so CIoU = 0.7978 − 0.000046 = **0.7978**.
The two boxes have almost the same shape, so the shape term is tiny.

YOLOv4 and YOLOv5 use CIoU for the box loss, which matches the "v4, v5 2020 → CIoU box loss" line in my notes.

---

## 7. The loss

### The simple version (from my notes)

```
loss = (x − x̂)² + (y − ŷ)²   ← moves the box
     + (w − ŵ)² + (h − ĥ)²   ← resizes the box
```

This is a good way to see the idea. The real YOLOv1 loss has the five parts I listed:
centre, size, object confidence, no-object confidence and classification.

### The real YOLOv1 loss

```
loss = λ_coord · Σ_obj [ (x − x̂)² + (y − ŷ)² ]                    centre
     + λ_coord · Σ_obj [ (√w − √ŵ)² + (√h − √ĥ)² ]                size
     + Σ_obj (C − Ĉ)²                                              object confidence
     + λ_noobj · Σ_noobj (C − Ĉ)²                                  no-object confidence
     + Σ_cells with obj  Σ_classes (p(c) − p̂(c))²                  classification
```

Three things differ from the simple version:
1. **√w and √h.** An error of 10 px matters much more on a small box than on a big one.
   The square root makes the same pixel error count more for small boxes.
2. **λ_coord = 5.** Box position errors are weighted up, so the model takes the box seriously.
3. **λ_noobj = 0.5.** Most cells contain no object. Without this weight, their "confidence should be 0"
   error would swamp the loss.

Σ_obj sums over the box predictor that is "responsible": the one, in the cell with the object, whose box has the
**highest IoU** with the truth. That matches "highest IoU predictor responsible" in my training flow.
The target for C in that predictor is the IoU itself.

**Worked example** (one object cell, normalised values from section 3)
- Truth: x = 0.8125, y = 0.4375, w = 0.357, h = 0.446.
- Prediction: x̂ = 0.969, ŷ = 0.281, ŵ = 0.3125, ĥ = 0.469, Ĉ = 0.7.
- Two other predictors with no object: Ĉ = 0.1 and 0.2.
- Classes predicted (dog, cat, person) = (0.8, 0.15, 0.05); truth = dog.

| Part | Calculation | Value |
|---|---|---|
| Centre | 5 × [(0.8125 − 0.969)² + (0.4375 − 0.281)²] | 0.2441 |
| Size | 5 × [(√0.357 − √0.3125)² + (√0.446 − √0.469)²] | 0.0088 |
| Object confidence | (0.8006 − 0.7)² | 0.0101 |
| No-object confidence | 0.5 × (0.1² + 0.2²) | 0.0250 |
| Classification | (1 − 0.8)² + (0 − 0.15)² + (0 − 0.05)² | 0.0650 |
| **Total** | | **0.3531** |

The centre error is the biggest part, because the predicted centre is off by about 10 px, which is 0.16 of a 64 px cell.

### Later YOLO versions changed the loss
- YOLOv3 used binary cross-entropy for objectness and classes, instead of squared error.
- YOLOv4 and YOLOv5 used CIoU for the box.
- YOLOv8 and later use CIoU + DFL (distribution focal loss) for the box and BCE for classes.
- YOLO26 removes DFL. See the Ultralytics notebook, section A2.

---

## 8. Training and inference flow

**Training**
1. image
2. CNN features
3. S × S grid
4. centre picks the cell
5. cell predicts boxes, confidence and classes
6. the predictor with the highest IoU is responsible
7. losses
8. backprop: update the network (backpropagation and gradient descent)

**Inference (test time)**
1. one forward pass
2. decode boxes (turn cell offsets back into pixels)
3. class-specific scores
4. threshold (drop low scores)
5. NMS
6. detections

---

## 9. NMS: Non-Maximum Suppression (the "?" on the long name)

**NMS = Non-Maximum Suppression.** "Suppression" means removing; "non-maximum" means the boxes that are
not the best one. It removes duplicate boxes on the same object:

1. Take the box b with the highest score and keep it.
2. Remove every other box of **the same class** whose IoU(b, box) > threshold. The threshold in my notes is 0.5.
3. Repeat with the highest remaining box, until no boxes are left.

The HTML page lets you step through NMS on a small example, and move the threshold.

---

## 10. Measuring a detector: precision, recall, AP, mAP

A detection counts as a **true positive (TP)** if it has IoU ≥ 0.5 with a ground-truth box of the same class.
That ground-truth box must not already be matched.
Otherwise the detection is a **false positive (FP)**. A ground-truth box that is never matched is a **false negative (FN)**.

```
Precision = TP / (TP + FP)     of my detections, how many are right
Recall    = TP / (TP + FN)     of the real objects, how many did I find
```

- **AP (Average Precision)** for one class:
  1. Sort the detections by score.
  2. Go down the list, and after each one write down precision and recall.
  3. AP is the area under that precision–recall curve.
- **mAP (mean Average Precision)** is the average of AP over all classes.
  - mAP@0.5 uses an IoU threshold of 0.5.
  - mAP@0.5:0.95 (the COCO metric) averages over IoU thresholds 0.5, 0.55, …, 0.95.

> **Correction to my notes:** I wrote "mean Average mean precision". It is just **mean Average Precision**.

---

## 11. YOLO versions timeline

| Version | Year | What changed |
|---|---|---|
| v1 | 2016 | One network, grid cells, no anchors |
| v2 | 2017 | Anchor boxes (preset box shapes that the model adjusts) |
| v3 | 2018 | Predicts at three scales (small, medium, large objects) |
| v4, v5 | 2020 | CIoU box loss, many training tricks |
| v8 | 2023 | Anchor-free head (Ultralytics) |
| v10 | 2024 | NMS-free (one box per object, so no NMS step) |
| YOLO26 | 2025–26 | NMS-free and no DFL (Ultralytics) |

> **Corrections to my notes:**
> - I wrote "v1 2016 → three scale"; it should be **v3, 2018**.
> - The number beside "anchor free" is hard to read in my notes, and I've put v8.
>   YOLOX (2021) went anchor-free earlier. YOLOv1 also had no anchors; it predicted boxes directly from each cell.

---

## 12. Limitations of YOLOv1 (this heading was empty in my notes)

- **Each cell predicts only B = 2 boxes and one class**, so it struggles with small objects that are close
  together, such as a flock of birds.
- **Coarse grid**: a 7 × 7 grid on a downsampled image gives rough box positions.
- **Unusual shapes**: the model learns box shapes from the training data, so new aspect ratios are harder.
- **Same loss for small and big boxes**: even with √w and √h, small errors on small boxes still hurt IoU a lot.
- Later versions fixed most of these with anchors, three scales and better losses.

---


