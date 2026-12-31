# CS231n Lecture 2: Image Classification with Linear Classifiers

My notes from the Lecture 2 video, put in order and explained, plus the parts I found hard and how they were cleared up.
Course: https://cs231n.stanford.edu/ · Course notes on this topic: https://cs231n.github.io/classification/ and https://cs231n.github.io/linear-classify/

All example numbers in this note are small made-up numbers for practice, except where it says they come from the lecture or the course notes.

Lecture 2 builds two image classifiers:

1. **K-nearest neighbour (KNN)**
2. **Linear classifier**

## 1. The task: image classification

Image classification is a **core task in computer vision**. The computer gets an image and a fixed set of labels, for example `{dog, cat, truck, plane}`, and must pick one label.

```
[ picture of a cat ]  ->  classifier  ->  "cat"
```

### What the computer actually sees

To a computer an image is just a **tensor (grid) of integers** from **0 to 255**.

- An 800 × 600 colour image is **800 × 600 × 3** numbers: height × width × 3 colour channels (**R**ed, **G**reen, **B**lue).
- Humans see "cat"; the computer sees a block of 1,440,000 numbers. The gap between the two is called the **semantic gap**.

### Why it's hard: the challenges

The same object can give very different numbers.

| Challenge | What it means |
| --- | --- |
| **Viewpoint variation** | the camera moves, so every pixel changes, but it's still the same cat |
| **Illumination** | bright light, shadow or night changes the pixel values |
| **Background clutter** | the object blends into a busy background |
| **Scale** | the object can be big or small in the picture |
| **Occlusion** | only part of the object is visible (a cat hiding behind a sofa) |
| **Deformation** | the object bends into different shapes (cats lie in strange poses) |
| **Intra-class variation** | objects of one class look different from each other (many cat breeds) |
| **Context** | what's around the object can help or mislead (a dog in a tiger-striped shadow) |

## 2. Writing the rules by hand doesn't work

The dream is a function like this:

```python
def classify_image(image):
    # some magic here?
    return class_label
```

There's no obvious code to write. Early **attempts** tried hand-made rules:

1. Run **edge detection**.
2. **Find corners** and shapes, then write rules like "a cat has two triangle ears".

This breaks easily and has to be redone for every new class.

## 3. The machine learning way: a data-driven approach

Instead of writing rules, learn from examples:

1. **Collect** a dataset of images **and labels**.
2. **Use machine learning** to train a classifier.
3. **Evaluate** the classifier on **new images**.

So the code has two functions:

```python
def train(images, labels):
    # machine learning!
    return model

def predict(model, test_images):
    # use the model to predict labels
    return test_labels
```

## 4. Nearest neighbour classifier

The simplest data-driven classifier.

- **train:** just **memorise** all the images and their labels.
- **predict:** find the **most similar** training image and return **its** label.

"Most similar" needs a way to measure how far apart two images are: a **distance metric**.

## 5. Distance metrics: L1 and L2

Both compare two images **pixel by pixel**.

### L1 distance (Manhattan distance)

Subtract pixel by pixel, take the **absolute value**, then **add them up**.

$$d_1(I_1, I_2) = \sum_p \left| I_1^p - I_2^p \right|$$

My notebook example, a 2 × 2 image:

```
 test image      training image     |difference|
 | 10 | 20 |     |  6 | 15 |         |  4 |  5 |
 | 30 | 40 |  -  | 20 | 34 |   ->    | 10 |  6 |
```

L1 = 4 + 5 + 10 + 6 = **25**

### L2 distance (Euclidean distance)

Subtract, **square**, add up, then take the **square root**. It's the straight-line distance.

$$d_2(I_1, I_2) = \sqrt{\sum_p \left( I_1^p - I_2^p \right)^2}$$

Same example: L2 = √(4² + 5² + 10² + 6²) = √(16 + 25 + 100 + 36) = √177 ≈ **13.3**

### How fast is nearest neighbour?

| Step | Time | Why |
| --- | --- | --- |
| Training | **O(1)**, fast | it only stores the data |
| Prediction | **O(N)**, slow | it compares the test image with all N training images |

That's the **wrong way round**. We want a classifier that **predicts fast** (it runs on phones and cameras) and we don't mind if **training is slow** (it runs once in a data centre).

## 6. K-nearest neighbours (KNN)

Plain nearest neighbour looks at only the **one** closest image, so one odd or mislabelled image can cause a mistake. KNN looks at the **K** closest images, and they **vote**: the most common label wins.

## 7. Hyperparameters and how to choose them

A **hyperparameter** is a choice I make **before** training, not something the model learns. For KNN:

- What's the best value of **K**?
- What's the best **distance**, L1 or L2?

These **depend on the dataset**, so I have to try them out. There are three ways:

| Idea | Verdict |
| --- | --- |
| 1. Choose what works best on the **training data** | ❌ Bad. K = 1 always gets 100% on the training data, because each image's nearest neighbour is itself |
| 2. Choose what works best on the **test data** | ❌ Bad, and a kind of cheating. The test score no longer tells me how the model does on new data, so I can't tell whether it **generalises** |
| 3. Split into **train → validation → test**, and choose on **validation** | ✅ Good. Train on train, pick hyperparameters on validation, and use test **once** at the very end |

### Cross-validation (for small datasets)

1. Split the training data into **folds**, for example 5.
2. Use each fold **in turn** as the validation set and train on the other 4.
3. **Average** the 5 results.

This uses the data better, but it's expensive, so in deep learning people usually use a single validation split.

### CIFAR-10

CIFAR-10 is the dataset used in the lecture. It has 10 classes, 50,000 training images and 10,000 test images, each **32 × 32 × 3**.

### KNN is never used on raw pixels

**Distance metrics on pixels are not informative.** A shifted, darkened or partly covered copy of an image can be the same L2 distance from the original. So pixel distance doesn't match what humans call "similar". KNN is also slow at prediction time.

## 8. Linear classifier

This is the **parametric approach**. Instead of keeping all the training images, it keeps a small set of learned numbers, the **parameters** or **weights W**.

```
image x  ->  f(x, W)  ->  10 numbers, one class score each
```

$$f(x, W) = Wx + b$$

Shapes for CIFAR-10:

| Part | Shape | Meaning |
| --- | --- | --- |
| x | 3072 × 1 | the image, flattened: 32 × 32 × 3 = 3072 numbers |
| W | 10 × 3072 | one row of weights per class |
| b | 10 × 1 | the bias, one number per class |
| f(x, W) | 10 × 1 | one score per class; the highest score wins |

A linear classifier is also called a **linear layer**. Neural networks are built by stacking them, like Lego blocks.

### My notebook example: 4 pixels and 3 classes

```
image          flatten        W (3 × 4)        x       b        scores
| 56 | 231 |                  [ cat row  ]   | 56  |   [ ]      cat score
| 24 |   2 |   ->  x  =       [ dog row  ] · | 231 | + [ ]  =   dog score
                              [ ship row ]   | 24  |   [ ]      ship score
                                             |  2  |
```

Parameters to learn: W has 3 × 4 = 12 numbers, plus 3 in b, so **15** in total.

### Seeing it as lines

With only 2 pixels, each class score is a straight line on a graph. The "car classifier" line splits the space. One side scores > 0 (more car), and the other side scores < 0 (less car). With 3072 pixels it's the same idea with a flat sheet (a hyperplane) in 3072 dimensions.

### What's hard for a linear classifier

A linear classifier can only cut the space with **straight lines**, so it fails on data where one class sits inside a ring of another class, or on opposite corners (like XOR).

## 9. Loss function

W gives scores, but how good is a given W? To choose a good W:

1. **Define a loss function**: one number that says how bad the scores are. Low loss is good.
2. **Efficiently find the parameters that minimise** the loss. This is called **optimisation** and is the next lecture.

## 10. Softmax classifier (multinomial logistic regression)

Softmax turns raw scores into **probabilities** that are all positive and add up to 1:

1. **exp** each score, which makes them all positive.
2. **Divide** each by the total, which makes them add up to 1.
3. **Loss** = −log(probability of the **correct** class).

$$L_i = -\log P(Y = y_i \mid X = x_i) = -\log \frac{e^{s_{y_i}}}{\sum_j e^{s_j}}$$

The log here is the natural log, ln.

Lecture example, where the correct class is **cat**:

| Class | Score | exp(score) | Probability |
| --- | --- | --- | --- |
| **cat** ✓ | 3.2 | 24.5 | **0.13** |
| car | 5.1 | 164.0 | 0.87 |
| frog | −1.7 | 0.18 | 0.00 |
| total | | 188.7 | 1.00 |

Loss = −ln(0.13) ≈ **2.04**. That's high, because the model gave the right answer only 13%.

| Probability of the correct class | Loss |
| --- | --- |
| 1.0 (perfect) | 0 |
| 0.5 | 0.69 |
| 0.13 | 2.04 |
| near 0 | very large |

**Sanity check.** At the start, all scores are about equal, so each class gets 1/C:

- With 3 classes: 0.33 each, so loss = ln 3 ≈ 1.10.
- With CIFAR-10's 10 classes: loss ≈ ln 10 ≈ **2.30**. If my first loss is far from this, something is wrong.

**Other names for the same idea**, from my notes:

- **Maximum likelihood estimation:** minimising this loss = making the correct labels as likely as possible.
- **Kullback–Leibler (KL) divergence:** a way to measure how far the predicted probabilities are from the true ones (the true answer is 1 for the correct class and 0 for the rest).
- **Cross-entropy:** the name of the loss itself. Softmax + −log is usually called **cross-entropy loss**.

---

## 11. The parts I found hard, and how they were cleared up

### 11.1 What are features and feature maps?

- A **feature** is a useful pattern, such as an edge, a corner, a colour or a texture.
- A **feature map** shows **where** that pattern appears in the image and **how strongly**.

Example: a 6 × 6 image with value 10 in the top-left 3 × 3 square and 0 everywhere else.

```
image (6 × 6)                 filter (3 × 3): finds a vertical edge
10 10 10  0  0  0             1  0 -1
10 10 10  0  0  0             1  0 -1
10 10 10  0  0  0             1  0 -1
 0  0  0  0  0  0
 0  0  0  0  0  0
 0  0  0  0  0  0
```

Slide the filter over the image. At each spot, multiply and add. That gives a 4 × 4 feature map:

```
feature map (vertical edges)
 0 30 30  0
 0 20 20  0
 0 10 10  0
 0  0  0  0
```

The big numbers sit exactly on the **right side** of the square, where bright changes to dark. The **horizontal** filter (the same filter turned on its side) gives the transpose and lights up the **bottom side**.

**32 filters give 32 feature maps, which is 32 channels.** Each channel answers one question: "where is *this* pattern?"

### 11.2 L1 vs L2: is L2 always better?

**No. It depends on the data.** That's why the distance is a hyperparameter.

For the point (3, 4): L1 = 3 + 4 = **7** and L2 = √(9 + 16) = **5**.

Here L1 and L2 pick **different** nearest images:

| | Pixels | Differences from the test image | L1 | L2 |
| --- | --- | --- | --- | --- |
| Test image | 10 20 30 40 | | | |
| Image A | 5 15 25 35 | 5 5 5 5 | 20 | **10** ← L2 picks A |
| Image B | 10 20 30 24 | 0 0 0 16 | **16** ← L1 picks B | 16 |

**Why:** L2 **squares** the differences, so one big difference (16) counts a lot more than many small ones. L1 treats every unit of difference the same. That makes L1 **less affected by outliers**, such as one very wrong pixel.

**Circle and diamond:** all points at distance 1 from the centre make a **circle** with L2 and a **diamond** with L1. That's what the two little drawings in my notes show.

- (5, 0) and (3, 4) both have L2 = 5, so both are on the same circle.
- With L1 they're 5 and 7, so not on the same diamond.

From the course notes, nearest neighbour on CIFAR-10 got about **38.6%** with L1 and **35.4%** with L2, so on that data L1 was a little better. Source: https://cs231n.github.io/classification/

### 11.3 KNN is not K-means

I expected "seeds" and "clusters", but those belong to **K-means**, which is a different algorithm.

| | KNN (K-nearest neighbours) | K-means |
| --- | --- | --- |
| Type | **classification** (supervised: uses labels) | **clustering** (unsupervised: no labels) |
| What K means | how many neighbours vote | how many clusters to make |
| How it works | store all labelled points; for a new point, find the K nearest, and the most common label wins | start with K seed points, then repeatedly move them to the middle of their group |
| Training | O(1): just store | iterate until the groups stop changing |
| Prediction | O(N): compare with every point | find the nearest cluster centre |

### 11.4 Who draws the KNN borders?

**Nobody draws them.** Every spot on the map takes the colour of its nearest training points. The **border** is simply where the answer changes from one colour to another.

```
K = 1                         K = 5
o o o o o o                   o o o o o o
o o o o o o                   o o o o o o
o o [B] o o     ->            o o  o  o o      (orange wins 4 to 1 here)
o o o o o o                   o o o o o o
```

- **K = 1:** one odd **blue** point among orange ones makes a small blue **island** around it.
- **K = 5:** near that point, its 5 nearest neighbours are 4 orange and 1 blue, so **orange wins** and the island disappears.
- The blue point **keeps its own label**. Only the **predicted region** around it changes. That's why a bigger K gives smoother borders and ignores noisy points.

### 11.5 Choosing K with the mean and standard deviation

With 5-fold cross-validation, each K gets 5 accuracy numbers:

| K | Fold accuracies (%) | Mean | Standard deviation |
| --- | --- | --- | --- |
| 5 | 26, 34, 30, 28, 32 | 30 | **2.8** (jumps around) |
| 7 | 29, 30, 31, 30, 30 | 30 | **0.6** (steady) |

- The **mean** chooses K. Higher is better for accuracy, and **lower** is better for a loss.
- The **standard deviation (SD)** shows how **steady** the result is. It helps when the means are close.
- Here the means are equal, so pick **K = 7**, because it's steadier.
- But the mean comes first: **35% ± 1 beats 31% ± 0.2**, because a clearly higher mean wins even if it's a bit less steady.

### 11.6 Softmax, step by step

```
scores  ->  exp  ->  divide by the total  ->  probabilities  ->  loss = -ln(probability of the correct class)
```

The worked example is in section 10.

- Three equal scores give 0.33 each, so the loss is ln 3 = 1.10.
- The starting loss on CIFAR-10 should be about ln 10 = 2.30.

### 11.7 A linear classifier uses the score, not the distance

Unlike KNN, it doesn't measure the distance to training points. It computes a **score** and looks at its sign. Example line for "car": **score = 3x + 4y − 24**

| New point | Score | Result |
| --- | --- | --- |
| (6, 4) | 18 + 16 − 24 = **10** | positive, so **car** |
| (2, 2) | 6 + 8 − 24 = **−10** | negative, so **not car** |
| (4, 3) | 12 + 12 − 24 = **0** | exactly **on the line** |

- **Distance to the line = |score| / 5**, where 5 = √(3² + 4²). So (6, 4) is 2 units from the line.
- **Further from the line means more sure.**
- **W is classes × pixels.** With 4 pixels and 3 classes, W is 3 × 4 = 12 numbers, plus 3 biases = **15 parameters**.

### 11.8 Four classes: the highest score wins

| Class | Score formula | At (6, 7) | At (6, 5.5) |
| --- | --- | --- | --- |
| cat | −x + y − 2 | −1 | −2.5 |
| **dog** | x + y − 12 | **1** | **−0.5** |
| train | −x − y + 8 | −5 | −3.5 |
| ship | x − y − 2 | −3 | −1.5 |

- At (6, 7) **dog** wins with 1. After softmax that's about **86%** dog.
- At (6, 5.5) **every score is below 0**, but **dog still wins** with −0.5, because only the **highest** score matters.
- So the final borders between classes are where the **two highest scores are equal**, not where one score is 0.

---

## 12. Corrections to my handwritten notes

| I wrote | Correct |
| --- | --- |
| "3072 total" next to 32 × 32 × 3 | Right: 32 × 32 × 3 = 3072 |
| f(x, W) = Wx with W 10 × 3072 | Right, plus the bias b (10 × 1): f(x, W) = Wx + b |
| Lᵢ = −log(p value) | Right: the probability of the **correct** class, using the natural log |
| "Kullback-Leibler divergence" | Spelled **Kullback–Leibler** |
| "Resolution" (crossed out) in the challenges | Crossing it out was right; the lecture's word is **Scale** |
| "SD method?" | This is the mean and standard deviation of the cross-validation folds (section 11.5) |
| "feature maps?" | Answered in section 11.1 |

## 13. What I learned

- Image classification means turning a grid of 0–255 numbers into one label, which is hard because of viewpoint, lighting, occlusion and other changes.
- The data-driven approach: collect labelled data, train, then evaluate on new data.
- KNN with L1 or L2 distance: fast to train but slow to predict, and never used on raw pixels.
- Hyperparameters (K, distance) are chosen on a validation set or with cross-validation, never on the test set.
- A linear classifier f(x, W) = Wx + b gives one score per class from learned weights.
- Softmax turns scores into probabilities, and cross-entropy loss = −ln(probability of the correct class).
