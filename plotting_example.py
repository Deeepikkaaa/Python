import matplotlib.pyplot as plt
x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.xlabel("Age")
plt.ylabel("Weight")
plt.title("Age Vs Weight")
plt.plot(x,y,color='blue' ,alpha=0.8)
plt.show()
# To save a plot to a file in Matplotlib, you use the plt.savefig() function.
# to print a scatter plot you use plt.scatter()


