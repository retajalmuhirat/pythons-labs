num=int(input("how many numbers?"))
sum=0
for i in range(num):
    value=float(input("enter number:"))
    sum+=value
print("sum =",sum)
print("avg =",sum/num)
