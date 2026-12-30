import numpy as np

# Create a 3x3 matrix representing product sales
sales = np.array([
    [100, 150, 200],
    [250, 300, 350],
    [400, 450, 500]
])
average_price = np.mean(sales)
print("Average Price of Products:", average_price)
