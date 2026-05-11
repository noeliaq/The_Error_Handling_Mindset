number_1 = 0
number_2v= 0
number_3 = 0
try:
    number_1=(int(input( "Enter number 1:")))
    if number_1 < 0: 
        print ("Please do not enter negative number")
        exit()
except ValueError:
    print ("That is not a valid number. Using 0 instead ")
    exit()
try:
    number_2 =(int(input( "Enter number 2:")))
    if number_1 < 0: 
        print ("Please do not enter negative number")
        exit()
except ValueError:
    print ("That is not a valid number. Using 0 instead ")
    exit()
try:
    number_3=(int(input( "Enter number 3:")))
    if number_1 < 0: 
        print ("Please do not enter negative number")
        exit()
except ValueError:
    print ("That is not a valid number. Using 0 instead ")
    exit()
#calculation
sum = float(number_1 + number_2 + number_3)
average = float( sum/3 )

print (f"Your numbers are: {number_1},{number_2}, {number_3}")

print(f"The sum is {round(sum)}")
print(f"The total average is {average}")
