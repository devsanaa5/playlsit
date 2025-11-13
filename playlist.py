list3=[5,9,2,7,12,4,6]
sum=0
for i in list3:
  sum=sum+i
print("sum of elements in the", list3,"is", sum)
avg=sum/len(list3)
print("average of elements in the", list3, "is", avg)
list3.sort()
print(list3)
print("minimum number in the list is", list3[0])
print("maximum number in the list is", list3[-1])