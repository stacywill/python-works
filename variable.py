course1=int(input("enter marks for course1: "))
course2=int(input("enter marks for course2: "))
course3=int(input("enter marks for course3: "))
sum=course1+course2+course3
print("total marks:",sum)
average=sum/3
print("average marks:",average)


number=int(input("enter a number:,"))
if number%2==0:
    print("even number")
else:
    print("odd number")

marks = int(input("enter marks: "))

if marks >= 70:
    print("A")
elif marks >= 60:
    print("B")
elif marks >= 50:
    print("C")
elif marks >= 40:
    print("D")
else:
    print("F")