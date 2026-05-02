print ("welcome to saturday class week 4")
print (5 > 3)
print (5 < 3)
print (5 == 5)
print (5 == 3)
print (5 != 3)
print (str("Apple") < str("Banana"))
print ("apple" < "banana")
print ("apple" > "banana")

age = 20
is_girl = True
if age >= 20 and is_girl:
    print (" ok for lunch ")

if age <= 19 and is_girl:
    print (" no dinner ")

if age <= 19 or is_girl:
    print ("bankai")

raining = False
if not raining:
    print("go outside")

# learning about if statement
score = 49
if score >= 50:
    print ("you pass")
# learning bout else
if score >= 50:
    print ("you pass")
else:
    print ("you fail")
#learning bout elif
if score >= 90:
    print("A")
elif score >= 80 or score >= 89:
    print("B")
elif score >= 70 or score >= 79:
    print("C")
elif score >= 60 or score >= 69:
    print("D")
elif score >= 60 or score >= 59:
    print("E")
elif score >= 50 or score >= 49:
    print("F")
else :
    print("G")
# learning about nested if
if score >= 90:
    print("A")
    if score == 91:
        print('you got 91')
    elif score == 92:
        print('you got 92')
    elif score == 93:
        print('you got 93')
    elif score == 94:
        print('you got 94')
    elif score == 95:
        print('you got 95')
    elif score == 96:
        print('you got 96')
    elif score == 97:
        print('you got 97')
    elif score == 98:
        print('you got 98')
    elif score == 99:
        print('you got 99')
    elif score == 100:
        print('you got 100')

elif score >= 80 or score >= 89:
    print("B")
elif score >= 70 or score >= 79:
    print("C")
elif score >= 60 or score >= 69:
    print("D")
elif score >= 60 or score >= 59:
    print("E")
elif score >= 50 or score >= 49:
    print("F")
else :
    print("G")
week_4= input("enter week 4")