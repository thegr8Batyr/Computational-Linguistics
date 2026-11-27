import math
import random
import numpy as np
import pandas as pd
import statistics
import matplotlib.pyplot as plt

def dot(a, b):
    total = 0
    for i in range(len(a)):
        total += a[i] * b[i]
    return total

x = [[41, 51, 35, 45, 52, 35, 31, 57, 45, 51, 60, 64, 63],
     [1.00, 1.25, 1.50, 1.75, 2.00, 2.25, 2.50, 2.75, 3.00, 3.25, 3.50, 3.75, 4.00]]
y = [33, 49, 41, 54, 52, 45, 36, 58, 45, 69, 55, 56, 68]


n_iters = 100000
num_features = 2
weights = [random.random() for j in range(num_features)]
bias = 0
num_samples = len(y)
linear_loss = []
lr = 0.00011
for i in range(n_iters):
    y_est = [(bias + (weights[0]* x[0][i]) +(weights[1] * x[1][i])) for i in range (num_samples)]              # for each student k: bias, plus each feature times its weight

    errors = [(y_est[i] - y[i]) for i in range (num_samples)] #(yestimate[i] - yreal[i] in loop)
    print ("Current errors:", errors)
    loss = sum(errors[i] ** 2 for i in range(num_samples)) / num_samples
    linear_loss.append(loss)

    dw1 = dot(x[0], errors) / num_samples                 # as before, using x[0]
    dw2 = dot(x[1],  errors) / num_samples                # as before, using x[1]
    db = sum(errors) / num_samples
    weights[0] = weights[0] - (dw1 * lr)
    weights[1] = weights[1] - (dw2 * lr)
    bias = bias - lr * db
    print ("Current bias:", bias)

plt.plot(range(1, n_iters), linear_loss[1:],)
plt.xlabel("number of epochs")
plt.ylabel("loss")
plt.show()

print("First loss:", linear_loss[0])
print("Last loss:", linear_loss[-1])
print("Weights:", weights)
print("Bias:", bias)
print("Loss type:", type(linear_loss[0]))