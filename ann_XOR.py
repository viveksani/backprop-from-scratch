"""
Simple feedforward neural network implemented from scratch
to understand backpropagation and gradient descent.

Architecture:
2 Inputs -> 2 Hidden Neurons -> 1 Output Neuron
Activation: Sigmoid
Dataset: XOR
"""

import numpy as np

def percp(x_arr,y_arr,epoches,yrr):
    np.random.seed(42)
    w1=np.random.randn()
    w2=np.random.randn()
    w3=np.random.randn()
    w4=np.random.randn()
    w5=np.random.randn()
    w6=np.random.randn()
    b1=0
    b2=0
    b3=0
    lr=0.1
    for i in range(0,epoches):
        for j in range(0,len(x_arr)):
            z1=x_arr[j]*w1+y_arr[j]*w2+b1
            h1=1/(1+np.exp(-z1))
            z2=x_arr[j]*w3+y_arr[j]*w4+b2
            h2=1/(1+np.exp(-z2))
            output=h1*w5+h2*w6+b3
            out=1/(1+np.exp(-output))
            #for output layer
            delta=(out-yrr[j])*(1-out)*(out)
            dw5=lr*delta*h1
            dw6=lr*delta*h2
            db3=lr*delta
            w5=w5-dw5
            w6=w6-dw6
            b3=b3-db3
            dh1=delta*h1*(1-h1)*w5
            dh2=delta*h2*(1-h2)*w6
            dw1=dh1*x_arr[j]*lr
            dw2=dh1*y_arr[j]*lr
            dw3=dh2*x_arr[j]*lr
            dw4=dh2*y_arr[j]*lr
            db1=dh1*lr
            db2=dh2*lr
            w1=w1-dw1
            w2=w2-dw2
            w3=w3-dw3
            w4=w4-dw4
            b1=b1-db1
            b2=b2-db2
    for j in range(len(x_arr)):
        z1 = x_arr[j]*w1 + y_arr[j]*w2 + b1
        h1 = 1/(1+np.exp(-z1))
        z2 = x_arr[j]*w3 + y_arr[j]*w4 + b2
        h2 = 1/(1+np.exp(-z2))
        output = h1*w5 + h2*w6 + b3
        out = 1/(1+np.exp(-output))
        print(f"Input ({x_arr[j]}, {y_arr[j]}) -> Prediction: {out:.4f}")
    return(w1,w2,w3,w4,w5,w6,b1,b2,b3)
print(percp(np.array([0,0,1,1]),np.array([0,1,0,1]),5000,np.array([0,1,1,0])))