#Linear Regression
#m = sum((xi-mean(x)) * (yi-mean(y))) / sum((xi – mean(x))^2)
#c = mean(y) – m * mean(x)
import numpy as np
import pandas as pd 

data = pd.read_csv("test.csv")

x = data["x"]
y = data["y"]

#Finding Mean values:

def findMean(a):
    return sum(a)/len(a)

meanX = findMean(x)
meanY = findMean(y)

print("Mean X:", meanX)
print("Mean Y:", meanY)

#Manually:

num = 0
den = 0

for i in range(len(x)):
    num = num + ((x[i] - meanX) * (y[i] - meanY))
    den = den + pow((x[i] - meanX), 2)

#Gradient
m = num/den
print("Manually finding values for m and c:")
print("m =", m)

#Y-intercept
c = round(meanY - m * meanX,1)
print("c =", c)


#Through ML Algorithm:
import numpy as np
from sklearn.linear_model import LinearRegression

X = np.array(x).reshape(-1,1)

Y = np.array(y).reshape(-1,1)

reg = LinearRegression()

reg=reg.fit(X,Y)

#Finding Gradient and Y-intercept:
print("Finding values for m and c through ML algo:")
print("m =", reg.coef_)
print("c =", reg.intercept_)