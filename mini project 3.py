Q1=int(input("What is the value of 56%3?"))
points=0
if Q1==2:
    points+=1
else:
    print("The right answer is 2")


Q2=input("Is 2028 is a leap year?")
if Q2=="yes":
    points+=1
else:
    print("The right answer is yes")


Q3=int(input("How many countries are in the world?"))

if Q3==195:
    points+=1
else:
    print("The right answer is 195")


if points==3:
    print("Conguratulation!You got full points")
elif points==2:
    print("Conguratulation!You got two points")
elif points==1:
    print("Conguratulation!You got one point")
else:
    print("Your score is zero.Better luck next time")
