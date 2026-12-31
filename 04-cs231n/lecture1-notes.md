# CS231n Lecture 1: Introduction and History of Computer Vision

My notes from the Lecture 1 video, put in order and explained.
Course: https://cs231n.stanford.edu/

Lecture 1 has two parts. The first is the history of how computers learned to "see", and the second is a map of what the rest of the course covers.

## 1. David Marr's idea: vision happens in stages (1970s–1982)

Marr said a computer, like our brain, should understand an image step by step:

```
Input image  ->  Primal sketch  ->  2½-D sketch  ->  3-D model
```

| Stage | What it finds |
| --- | --- |
| **Input image** | just the pixels |
| **Primal sketch** | edges, bars, ends, curves and boundaries |
| **2½-D sketch** | local surface orientation and depth: how far away each part is and which way it faces, but only from where you are standing |
| **3-D model** | the full 3-D shape of the objects |

### Why seeing in 3-D is hard

- The world is 3-D, but an eye or a camera only gets a flat 2-D picture. Nature's way to get depth back is **more than one eye**: two eyes see from slightly different places, and the brain works out depth from the difference.
- **Language is different.** It is produced by the brain and comes out of the mouth as a **1-D sequence** of words, one after another. Vision has to rebuild a 3-D world from 2-D pictures, which is one reason vision is so hard.

## 2. Early ways to recognise objects

| Idea | Example | What it does |
| --- | --- | --- |
| **Recognition via parts** | Pictorial structures (1973) | An object is a set of parts joined like springs, for example a face is eyes, nose and mouth in roughly the right places. |
| **Edge detection** | Canny edge detector (1986) | Finds the edges in an image, where brightness changes sharply. |
| **Recognition via grouping** | Normalized Cuts (1997) | Groups pixels that belong together into regions, so the image is split into meaningful pieces. |
| **Recognition via matching** | SIFT features (1999) | Finds special points (features) that look the same even when the object is bigger, smaller or turned, then matches them between images. |
| **Face detection** | Viola–Jones (2001) | The first fast face detector. It was used in digital cameras. |

## 3. Neural networks: from the perceptron to deep learning

### Perceptron (1950s)

The **perceptron** is the earliest model of a neuron. It is a **single layer**: it adds up its inputs with weights and decides yes or no. It can only learn simple patterns.

### Neocognitron (1980)

Inspired by how the visual part of the brain works. It stacked two kinds of layers:

- **Simple cells** find simple patterns such as edges. This is the idea behind **convolution**.
- **Complex cells** combine nearby results, so the network still sees the pattern if it moves a little. This is the idea behind **pooling**.

It had the right structure, but no good way to train it.

### Backpropagation (1986)

The paper *Learning representations by back-propagating errors* showed how to train a **multi-layer perceptron (MLP)**, a network with several layers. **Backpropagation** measures the error at the output, then sends it backwards through the layers to work out how to change each weight.

### Convolutional neural network (CNN, 1998)

**LeNet** joined the two ideas: Neocognitron-style convolution and pooling layers, **trained with backpropagation**. It read handwritten digits, such as postcodes and numbers on cheques.

```
Neocognitron (structure) + Backpropagation (training)  ->  Convolutional network
```

### ImageNet and the deep learning boom

- **ImageNet** is a huge dataset of millions of labelled images in 1,000 classes. It ran a yearly contest, the **ImageNet Large Scale Visual Recognition Challenge (ILSVRC)**.
- **AlexNet (2012)** was a deep CNN trained on GPUs. It won ILSVRC by a large margin, and this is when deep learning took off.
- **GoogLeNet** and **VGG (2014)** were deeper CNNs that made the error even lower.

Three things made this possible together: **big data** (ImageNet), **fast hardware** (GPUs) and **better algorithms**.

### What computer vision does now

Object detection, visual recognition, video classification, activity recognition, **relationship detection** (for example "person riding a horse") and **image captioning** (writing a sentence that describes an image, an early step towards generative AI).

## 4. What the course covers

### Part 1: Deep learning basics

**Image classification:** give the computer an image, and it gives back one label, such as "cat".

**Linear classification:** a linear function draws a straight line (in many dimensions, a **hyperplane**) that separates the classes. In my sketch, lines h1 and h2 both separate the two groups of points. Some lines separate them better than others.

**Regularization and optimization:**

- **Optimization** finds the weights that make the error (the loss) as small as possible.
- **Regularization** stops the model from **overfitting**.
- **Overfitting:** the model learns the training data too well, including its noise, and does badly on new images.
- **Underfitting:** the model is too simple to learn the pattern at all.

**Neural networks:** many layers of simple functions, trained with backpropagation.

### Part 2: Perceiving and understanding the visual world

Tasks, from the least detail to the most:

| Task | Output | Note |
| --- | --- | --- |
| **Classification** | one label for the whole image | no spatial extent: it doesn't say *where* the object is |
| **Semantic segmentation** | a label for every pixel | no objects, just pixels: two cats side by side are one "cat" area |
| **Object detection** | a box and a label for each object | finds each object and where it is |
| **Instance segmentation** | an exact outline for each object | tells the two cats apart, pixel by pixel |

Also in this part:

- Video classification
- Multimodal video understanding: video together with sound or text
- Visualization and understanding: looking inside a network to see what it has learned

Models: **CNNs**, **RNNs** (networks for sequences, like video frames) and **Transformers** (the model behind modern AI, built on attention).

### Part 3: Large-scale distributed training

Training very big models across many GPUs at once.

### Part 4: Generative and interactive visual intelligence

- **Self-supervised learning (SSL):** the model learns from unlabelled images by making its own tasks, such as filling in a hidden part of an image.
- **Generative modeling:** models that create new images.
- **Diffusion models:** create images by starting from random noise and removing it step by step. Image generators work this way.
- **Vision-language models (VLMs):** models that understand images and text together, for example answering a question about a photo.
- **3D vision:** understanding and building 3-D shapes and scenes.

## 5. Corrections to my handwritten notes

1. **SIFT belongs to recognition via matching**, not grouping. The example of grouping is Normalized Cuts.
2. **Backpropagation trains multi-layer networks (MLPs).** The perceptron is the earlier single-layer model.
3. **Regularization reduces overfitting.** Optimization is what finds the weights.

## 6. Course map

- [x] Lecture 1: Introduction and history
- [ ] Deep learning basics: image classification, linear classifiers, regularization and optimization, neural networks
- [ ] Perceiving the visual world: CNNs, detection and segmentation, video, visualization, RNNs and Transformers
- [ ] Large-scale distributed training
- [ ] Generative and interactive visual intelligence: SSL, generative models, diffusion, VLMs, 3D vision

Next: Lecture 2, Image Classification with Linear Classifiers.
