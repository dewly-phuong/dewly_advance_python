import numpy as np

# Tạo array random 1000–10,000 phần tử
array = np.random.random(1000)

print("shape of array:", array.shape)

# Tính mean, std, variance 
mean = np.mean(array)
print("mean: ", mean)
std = np.std(array)
print("std: ", std)
variance = np.var(array)
print("variance: ", variance)

# Reshape array (1D → 2D)
array_2d = np.reshape(array, (100,10))
print("shape of array:", array_2d.shape)
