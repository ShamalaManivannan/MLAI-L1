#Linear Regression
#m = sum((xi-mean(x)) * (yi-mean(y))) / sum((xi – mean(x))^2)
#c = mean(y) – m * mean(x)

x = [1,2,3,4,5]
y = [1,3,2,3,5]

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

X = np.array([[1],[2],[3],[4],[5]])
Y = np.array([[1],[3],[2],[3],[5]])

reg = LinearRegression()

reg=reg.fit(X,Y)

#Finding Gradient and Y-intercept:
print("Finding values for m and c through ML algo:")
print("m =", reg.coef_)
print("c =", reg.intercept_)