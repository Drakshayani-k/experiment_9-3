#24331A05D4
#Generating 20 random numbers and writing it to a file
import random
f=open("num.txt","w")
for i in range(20):
    num=random.randint(1,100)
    f.write(str(num)+"\n")
f.close()
print("The 20 random numbers are generated in the range of 1 to 100 and is written to a file named num.txt")