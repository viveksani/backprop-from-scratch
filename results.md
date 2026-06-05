# Results

After training, the network successfully learns the XOR relationship using manually implemented forward propagation and backpropagation.

| Input  | Expected Output | Model Prediction |
| ------ | --------------- | ---------------- |
| (0, 0) | 0               | 0.1320           |
| (0, 1) | 1               | 0.8593           |
| (1, 0) | 1               | 0.8587           |
| (1, 1) | 0               | 0.1630           |

## Concepts Demonstrated

* Forward Propagation
* Sigmoid Activation Function
* Backpropagation
* Chain Rule
* Gradient Descent
* Manual Weight and Bias Updates

## Learning Outcome

The primary goal of this project was not to achieve perfect predictions, but to understand the mathematical foundations of backpropagation and how modern neural networks learn. By implementing every computation manually using NumPy, this project helped build intuition for gradient flow, error propagation, and parameter updates without relying on deep learning frameworks.
