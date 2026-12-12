import matplotlib.pyplot as plt

#line graph = plot()
time = [1,5,8,10,12]
temp = [32,30,28,24,18]
plt.plot(time,temp)
plt.title("Temperature report")
plt.xlabel("time")
plt.ylabel("temp")
plt.show()
