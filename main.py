
x = [1,2,3,4,5,6,7,8,9,10]
y = [4,5,6,7,8,9,10,11,12,13]

def findMean(e):
    return sum(e)/len(e)


Xmean = findMean(x)
Ymean = findMean(y)

print("Mean of x", Xmean)
print("Mean of y:", Ymean)

Num = 0
Den = 0

for i in range(len(x)):
    num = Num + ((x[i] - Xmean) * (y[i] - Ymean))
    den = Den + pow((x[i] - Xmean), 2)


m = round(num/den,1)
print("Manually finding values for m and c:")
print("m =", m)

c = round(Ymean - m * Xmean,1)
print("c =", c)

import numpy as np
from sklearn.linear_model import LinearRegression

greg = LinearRegression()

X = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
Y = np.array([[4],[5],[6],[7],[8],[9],[10],[11],[12],[13]])

reg=greg.fit(X,Y)

print("Finding values for m and c through ML algo:")
print("m =", reg.coef_)
print("c =", reg.intercept_)

#drawing graph:

import matplotlib.pyplot as plt

plt.plot(x,y,"b-", label = f'y = {m}x + {c}', linewidth = 4)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Equation Graph")
plt.legend()
plt.show()
