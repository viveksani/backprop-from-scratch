# Model Architecture

This project implements a simple feedforward Artificial Neural Network from scratch using NumPy.

## Network Structure

Input Layer:
- 2 Neurons

Hidden Layer:
- 2 Neurons
- Sigmoid Activation

Output Layer:
- 1 Neuron
- Sigmoid Activation

## Architecture Diagram
''' text
    x₁          x₂
     │           │
     └────┬──────┘
          │
  ┌───────┴────────┐
  │                │
  ▼                ▼
  Hidden Neuron 1  Hidden Neuron 2
  │                 │
  └───────┬─────────┘
          │
          ▼
     Output Neuron
          │
          ▼
     XOR Prediction
'''
## Training Process

1. Forward Propagation
2. Loss Calculation
3. Backpropagation
4. Gradient Descent
5. Weight Update

No automatic differentiation libraries were used.
