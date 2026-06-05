# Implementing Backpropagation from Scratch with NumPy

This project implements a simple Artificial Neural Network entirely from scratch using **NumPy** to solve the XOR classification problem.

The objective of this project was not simply to solve XOR, but to understand the mathematics behind **forward propagation**, **backpropagation**, and **gradient descent** by implementing every component manually without relying on deep learning frameworks.

---

## Project Highlights

* Neural Network implemented entirely from scratch
* Manual Forward Propagation
* Sigmoid Activation Function
* Manual Backpropagation using the Chain Rule
* Gradient Descent Optimization
* XOR Classification
* No PyTorch, TensorFlow, or Autograd

---

## Problem Statement

The XOR (Exclusive OR) problem is a classic example of a non-linearly separable dataset.

| Input 1 | Input 2 | Output |
| ------- | ------- | ------ |
| 0       | 0       | 0      |
| 0       | 1       | 1      |
| 1       | 0       | 1      |
| 1       | 1       | 0      |

A single-layer perceptron cannot solve this problem, making it an ideal example for understanding multi-layer neural networks and backpropagation.

---

## Network Architecture

```text
        x₁          x₂
         │           │
         └────┬──────┘
              │
      ┌───────┴────────┐
      │                │
      ▼                ▼
 Hidden Neuron 1   Hidden Neuron 2
   (Sigmoid)         (Sigmoid)
      │                │
      └───────┬────────┘
              │
              ▼
       Output Neuron
         (Sigmoid)
              │
              ▼
         XOR Prediction
```

### Architecture Summary

* Input Layer : 2 Neurons
* Hidden Layer : 2 Neurons
* Output Layer : 1 Neuron
* Activation Function : Sigmoid
* Optimization : Gradient Descent

---

## Mathematical Concepts Implemented

This project manually implements:

* Forward Propagation
* Weighted Sum Calculation
* Sigmoid Activation
* Loss Computation
* Chain Rule
* Backpropagation
* Gradient Computation
* Weight and Bias Updates

The gradients are calculated manually without using automatic differentiation libraries.

---

## Learning Process

The training process follows the standard neural network pipeline:

```text
Forward Pass

Input
   ↓
Weighted Sum
   ↓
Activation
   ↓
Prediction
   ↓
Loss

Backward Pass

Loss
   ↓
Output Gradient
   ↓
Hidden Layer Gradient
   ↓
Weight Gradients
   ↓
Parameter Update
```

This implementation helped build intuition for how modern neural networks learn by propagating gradients backward through the computational graph.

---

## Technologies Used

* Python
* NumPy
* Matplotlib

---

## Project Structure

```text
ANN_FROM_SCRATCH/
│
├── ann_xor.py
├── README.md
├── requirements.txt
└── results.md
```

---

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python ann_xor.py
```

---

## Expected Output

After training, the network learns the XOR mapping:

```text
Input : (0,0) → ~0
Input : (0,1) → ~1
Input : (1,0) → ~1
Input : (1,1) → ~0
```

---

## Motivation

The goal of this project was to understand the derivation of backpropagation and how modern neural networks actually learn.

By implementing every step manually, this project provided a deeper understanding of:

* How neurons perform computations.
* Why the chain rule is used during backpropagation.
* How gradients flow through a network.
* How weight updates gradually minimize prediction error.

---

## Future Improvements

* Support arbitrary network sizes.
* Add multiple hidden layers.
* Implement additional activation functions.
* Visualize the decision boundary.
* Extend the implementation to multiclass classification.

---

## Sample Output

```text
Input (0, 0) -> Prediction: 0.1320
Input (0, 1) -> Prediction: 0.8593
Input (1, 0) -> Prediction: 0.8587
Input (1, 1) -> Prediction: 0.1630
```

The network successfully learns the XOR mapping using manually implemented forward propagation and backpropagation.

## Author

**Vivek**

B.Tech Computer Science and Engineering (AI & ML)

VIT-AP University
