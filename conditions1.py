"""
3.1
str_age = input("Whats your age?: ")
age = int(str_age)
print(age)
"""

"""
3.2
secret_str = "kuk"
guess = input("Guess what the secret word is, it is male atonomy. ") .lower()
if guess == secret_str:
    print("Correct guess")
else:
    print("incorrect!")
"""

"""
3.3
n_str = input("Assign the value N: ")
m_str = input("Assign the value M: ")
mm = int(m_str)
nn = int(n_str)

if mm == 0:
    print("Error")
else:
    print(nn/mm)
"""


"""
3.4
str_num = input("Insert a number!: ")
num = int(str_num)

if num%2==0:
    print("It is even! ")
else: 
    print("It is odd! ")
"""



"""
3.5
age_str = input("How old are you? ")
age= int(age_str)
salary_str = input("How much do you earn? ")
salary = int(salary_str)
if salary >= 10000 and age >= 16:
    print("You have to declare taxes!")
else:
    print("No taxes needed! ")
"""


"""
3.6
name = input("What is the name? ") .lower()
gender = input("What is the gender? ") .lower()

if gender == "girl" and name.startswith(("a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m")):
    print("Group A")
elif gender == "boy" and name.startswith(("n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z")):
    print ("Group A")
else:
    print("Group B")
"""

"""
3.7
score_str = input("What did the student score on the test?: ")
score = int(score_str)
if score > 80:
    print("Your grade is A! ")
elif score >= 60:
    print("Your grade is B! ")
elif score >= 50:
    print("Your grade is C! ")
elif score >= 45:
    print("Your grade is D! ")
elif score >= 25:
    print("Your grade is E! ")
else:
    print("You got an F:(")
"""


"""
counter = 0
while counter <= 10:
    print("10")
    counter = counter+1
"""

#for loops gör en ny variabel.

"""
for i in range(5):  #range is function for every number until specified number.     range(stop), range(start, stop)
    print("integration:", i)
this will print integration 0, integration 1 ... tills integration 4.    
"""

"""
3.8
number = int(input("Select a number: "))
if number >= 0:
    print(number)
else:
    print(number-number-number)
    """
"""
3.9
age = int(input("Whats your age?: "))
if age < 4:
    price = "free"
elif 4 <= age < 18:
    price = "150 SEK"
else:
    price = "180 SEK"

print(price)
"""

#sök upp loop table, loops inuti en annan loop.


"""
3.10
diet = input("Are you vegetarian? ").lower()
if diet == "yes" or diet == "y":
    print("You can choose between peppers and anchokies")
else:
    print("You can choose between ham, pepperoni and salamon.")

    
    3.11
pass = input("Pass: ")
if pass in ["password "]:
    print("OK")
else
    print("ERROR ")
    """

"""
4.1
for i in range(10):
    print("röv")
    

4.2
for x in range(4,11,2):
    print(x)
    
4.3
n=0
star="*"
while n< 5:
    print(star)
    n+=1
    star+="*"

4.4 
n= int(input("what number do you want to multiply?"))
for x in range(1,11):
    print(x*n)

    eller        

for x in range(1,11):
    for y in range(1,11):
        print(x,"*", y, x*y)


4.5
for x in range(1,21):
    if x%2==0 or x%3==0:
        continue
    else:
        print(x)

denna krävdes hjälp med comparison.


4.6
password = "hej"
guess = str(input("Guess the password, Hint: it's a swedish greeting!: ")).lower()
while guess != password:
    guess = str(input("Wrong guess, try again: (q to quit)")).lower()
    if guess == "q":
        exit()
print("Good job!!")



4.7
roten ur
num = int(input("Skriv ditt nummer (1-10000): "))
prim = 1
for x in range(1,101):
    for y in range(1,101):
        if x==y and x**2==num:
            print("primtal")
            prim = 2
if prim == 1:
    print("inte primtal")
    
#4.11 Write a program that given a word, it reverses the word.
word = input("Skriv ditt ord här: ")
for x in reversed(word):
    print(x, end="")


# 4.12 Given a sentence and a word, write a program that counts the number of times that word appears in the sentence.
sentance = input("Paste a sentance you want to read: ").lower().split()
word = input("What word do you want to count? ").lower()
score=0

for x in (sentance):

    if x == word:
        score += 1

print(score)



# 4.13 Write a program that echoes what the user inputs until the string "end" is found
shout = 1
while shout:
    shout = input("What will you shout? ")
    print(shout)
    end = input("Press enter if you want to end ")
    if end=="":
        break
    


# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #

for x in range(1,7):
    for y in range(1,7):
        print(end="# ")
    print()


multiplikationstabell
for x in range(1,11):
    print(x,"*",x, "=", x*x)


#Use for loop to iterate from 0 to 100 and print only even numbers

for x in range(1,101):
    if x%2==0:
        print(x)

#Use for loop to iterate from 0 to 100 and print only odd numbers
for x in range(1,101):
    if x%2!=0:
        print(x)

#Use for loop to iterate from 0 to 100 and print the sum of all numbers.
summa = 0
for x in range(1,101):
    summa+=x
print("Summan är:",summa)


#Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.
jamna=0
udda=0
for x in range(1,101):
    if x%2==0:
        jamna+=x
    else:
        udda+=x
print("jämna är:", jamna)
print("udda är:", udda)
#5.1 Printa en list
frukter = ["äpple", "banan", "päron"]
print(frukter)

#5.2 Write a program that prints every element of a list in different lines.
frukter = ["äpple", "banan", "päron"]
for x in frukter:
    print(x)
    
#5.3 Write a program that given 4 courses, it asks the user for the marks on every course and finally prints the course together with the mark.
k1 = input("Vad är din första kurs?: ")
k2 = input("Vad är din andra kurs?: ")
k3 = input("Vad är din tredje kurs?: ")
k4 = input("Vad är din fjärde kurs?: ")
kurser = [k1, k2, k3, k4]


b1 = input("Vad är betyget i din första kurs?: ")
b2 = input("Vad är betyget i din andra kurs?: ")
b3 = input("Vad är betyget i din tredje kurs?: ")
b4 = input("Vad är betyget i din fjärde kurs?: ")
betyg = [[k1, b1],[k2, b2],[k3, b3],[k4, b4]]
print(betyg)


lista i lista!
l = [1,2,3,["T"]]
for item in l:
    if item == "T":
        print("found")
    if type(item) == list:
        for item2 in item:
            if item2 == "T":
                print("found")





Behåll ett värde från tidigare i loopen.
prev= 0
for i in range(6):
    prev=i+prev   
    print(prev)

#kalkylera 1*2*3*4....
n= int(input("hur långt? "))
prev=1
for i in range(1,n+1):
    prev=i*prev
    print(prev)


#5.3 Write a program that given 4 courses, it asks the user for the marks on every course and finally prints the course together with the mark.
kurser = ["Matte", "Svenska", "Programmering", "Juridik"]
resultat =[]
for i in range(4):
    resultat.append(input(f"Vad fick du i kursen: {kurser[i]}? "))
tillsammans= list(zip(kurser, resultat))
print(tillsammans)

#5.4Write a program that given a list of numbers split by commas (,) it sorts (ascending order) and outputs that list.
x = 1
thislist =[]  
while x:
    thislist.insert(1, int(input("Enter a number for the list or enter -1 to finish making the list: ")))    
    
    if -1 in thislist:
        thislist.remove(-1)
        x = 0
thislist.sort()
print(thislist)

#5.5 Write a program that prints a list of numbers from 1..10 in reverse order split by commas (,).
l1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
l1.reverse()
print(l1)


#5.6 We say that a course is passed if the mark is at least 5 (up to 10). Write a program that given 4 courses, it asks the user for the marks on every course and removes the ones the student passed
kurser = ["Juridik", "Datoradmin", "kriminologi", "programmering"]
gu = []
x = 0
while x <=3:
    score = int(input(f"Vad fick du i kursen {kurser[x]}? "))
    if score > 10:
        print("Keep the score between 1-10! ")
    
    elif score >= 5:
        gu.append("Godkänt")
        x+=1
    else:
        gu.append("Underkänt")
        x+=1
k=0
tillsammans = list(zip(kurser, gu))
for item in tillsammans[:]:
    
    if type(item) == tuple:
        for item2 in item:
            if item2 == "Godkänt":
                del tillsammans[k]
                k-=1
                continue
        else:
            k+=1

                
print(tillsammans)
        

#5.7Given a list with all the letters of the alphabet, write a program the removes those letters whose position is multiple of 3.
alphabet=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
x= 0


for i in alphabet:
    if x%3 == 0:
        alphabet[x-1] = 0
    x+=1
print(alphabet)
for x in alphabet:
    if x == 0:
        alphabet.remove(x)


print(alphabet) 

#P5.8 Write a program that checks whether a word is palindrome or not (no loops). samma bak- och frmlänges.

word = input("Enter your palindrome word!: ")
rev = word[::-1]
if rev == word:
    print("Your word is a palindrome!")
else:
    print("Your word is not a palindrome!")

#P5.9 Write a program that given a sentence, counts the number of appearance of every vowel in the sentence.
vokaler = ["a", "e", "i", "o", "u", "y", "å", "ä", "ö"]
sentance = input("paste in your sentance: ").lower()

for i in vokaler:
    counter = 0
    for x in sentance:
        if i == x:
            counter+=1
    print(f"You have {counter} {i}")

#P5.10 Given a list of numbers, write a program that prints the lowest and the largest numbers

li = []
n = int(input("How many items do you want in your list? "))
for x in range(n):
    li.append(int(input("input here: ")))
li.sort()
lowest= li[0]
highest = li[-1]
print(f"Your lowest number is {lowest} and your highest is {highest}")

#P5.12 Write a program that generates a Fibonacci sequence.

fib = [0, 1]
n = 0
while n <= 0:
    n = int(input("how many elements: "))



for x in range(n-1):

    fib.append(fib[-1]+fib[-2])
    
print(fib)

#P6.1 Write a program that given a sentence, counts the number of appearance of every vowel in the sentence and stores it in a dictionary.
storage = {"a": 0,
           "e": 0, 
           "i": 0, 
           "o": 0, 
           "u": 0, 
           "y": 0, 
           "å": 0, 
           "ä": 0, 
           "ö": 0}

sentance = input("Paste or write your sentance: ").lower()

for i in storage:
    counter = 0
    for x in sentance:
        if i == x:
            counter +=1
    storage[i] = counter
print(storage)

#P6.2 Write a program that stores the name, age, address, and phone number of a user and stores it into a dictionary. Later it has to print "<name> is <age> years old, lives in <address> and the phone number is <phone>".

user = {}
user["namn"] = input("Vad är ditt namn: ").lower()
user["ålder"] = int(input("Vad är din ålder: "))
user["address"] = input("Vart bor du: ").lower()
user["nummer"] = int(input("Vad är ditt telefonnummer: "))

namn = user["namn"]
ålder = user["ålder"]
address = user["address"]
nummer = user["nummer"]
print(f"Ditt namn är {namn}, du är {ålder} år, din adress är {address} och ditt telefonnummer är {nummer}!")
print(user)

#P6.3 Write a program that stores all the values of the table above. Later, given a fruit and the weight (kg), it outputs the price of the purchase.
price_chart = {
    "banana": 1.35,
    "apple": 0.80,
    "pear": 0.85,
    "orange": 0.70
    }

user_input = input("What did you buy? ").lower()
ammount = float(input("Whats the weight (kg)? "))
price=price_chart[user_input]*ammount
print(f"That will be {price}$")

#P6.4 Write a program that given a date (dd/mm/aaaa) it replaces the month by its name and shows the string: "The <dd> of <month_name>, <aaaa>"
date = input("Whats the date? (dd/mm/yyyy): ")
day, month, year = date.split("/")

months = {
    "01": "January",
    "02": "February",
    "03": "March",
    "04": "April",
    "05": "May",
    "06": "June",
    "07": "July",
    "08": "August",
    "09": "September",
    "10": "October",
    "11": "November",
    "12": "December",
}
print(f"The {day} of {months[month]}, {year}.")

#P6.5 Write a program that given a dictionary (e.g., {’Python’: 6, ’JavaScript’: 4, ’Pascal’: 5}) prints every subject together with the number of credits. Finally it should also show the sum of all the credits

dict = {
    "python": 6,
    "javascript": 4,
    "pascal": 5,
    "java": 6,
    "css": 3
}
sum = 0
for x in dict:
    sum += dict[x]
    print(f"{x}: {dict[x]}")
print(f"Total credits: {sum}")

#P6.6 Write a program that stores elements into a dictionary until the user types ’N’.
dict={}
key = 0
while key != "n":
    key = input("What is the item you are looking to add? (press n to exit) ").lower()
    if key != "n":    
        value = float(input("Enter the price of the item: "))
        dict.update({key: value})

print(dict)

#P6.7 Write a program that converts two lists (same length) into a dictionary
tillsammans = {}
l1 = ["Bröd", "Ost", "Köttbullar", "Skinka"]
l2 = [19.90, 59.95, 80.90, 110.90]
x = 0
for i in l1:
    tillsammans.update({l1[x]: l2[x]})
    x+=1
print(tillsammans)
"""
"""
l1 = ["Bröd", "Ost", "Köttbullar", "Skinka"]
l2 = [19.90, 59.95, 80.90, 110.90]
tillsammans = {}
for i in range(len(l1)):    #range(len(l1)) låter i vara counter.
    tillsammans[l1[i]] = l2[i]

print(tillsammans)



#P6.8 Write a program that merges two dictionaries into one.
d1 ={
    'Bröd': 19.9, 
    'Ost': 59.95
}
d2 = {
    'Köttbullar': 80.9, 
    'Skinka': 110.9
}
tillsammans = d1 | d2
print(tillsammans)

#P6.9 Given the following dictionary, Write a program that prints the value of ’history’ key.
sampleDict = {
    "class": {
        " student ": {
            "name": "Mike",
                "marks": {
                        " physics ": 70,
                        " history ": 80
                    }
                }
            }
        }
print(f"History: {sampleDict["class"][" student "]["marks"][" history "]}")  

#6.10 Fix the following code:
agenda = {
    "Oliver": 123456789,
    "Erik": 987654321
    }
def delete (agenda, user):
    del(agenda[user])
    return agenda
print(delete(agenda, "Oliver"))

#P7.1 Given a Python list, write a program to add all its elements into a given set.
li = ["aaa", "bbb", "ccc"]
se = set()


for i in range(len(li)):
    se.add(li[i])
print(se)

#P7.2 Write a program that returns a new set of identical items from two sets set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
lika = set1 & set2
print(lika)

#P7.3 Write a Python program to return a new set with unique items from set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70 sets.
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
olika = set1 ^ set2
print(olika)

#P7.4 Given two Python sets (set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70), write a program to update the first set with items that exist only in the first set and not in the second set
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
set1 -= set2
print(set1)

#P7.5 Given two Python sets (set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70), write a program that returns a set of elements present in set1 or set2, but not both.
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
print(set1 ^ set2)

#P7.5 Given two Python sets (set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70), write a program that returns a set of elements present in set1 or set2, but not both.
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
print(set1 ^ set2)

#P7.6 Given two Python sets (set1 = 10, 20, 30, 40, 50 and set2 = 30, 40, 50, 60, 70), write a program that checks if they have any elements in common. If yes, display the common elements
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}
if set1 & set2:
    print(f"You have {set1 & set2} in common.")
else:
    print("Ypu dont have any numbers in common.")

#P8.1 Write a function that outputs ’Hello World!’.
def greeting():
    print("hello world")

greeting()

#P8.2 Write a program to create a function that takes two arguments, name and age, and print their value.

def name_age(name, age):
    print(f"Your name is {name} and your age is {age} years old!")

name = input("What is your name? ")
age = int(input("How old are you? "))
name_age(name, age)


#P8.3 Write a program that prints the factorial (n! = 1 · 2 . . . · (n − 1) · n) of a number n.
def factorial(n):
    count = 1
    for i in range(1, n+1):
        count*=i
    return count
print(factorial(int(input("What factorial are you looking for? "))))


# P8.4 Write a program to create function func1() to accept a variable length of arguments and print their value.
def func1(*args):
    for i in args:
        print(i)

func1(1,10,40)
func1(30,10,5)

#P8.5 Write a program that calculates the area of a circle (π · r2) as well as the volume of a cylinder π · r2 · h
def area(r):
    return r**2*3.14

def volume(r, h):
    return r**2*h*3.14

print(area(3))
print(volume(3,4))

#P8.6 Write a function that return the mean of a list of numbers.
def mean(numbers):  
    return sum(numbers)/len(numbers)

print(mean([9,4,5,2,4,5]))
"""
#P8.7 Write a function that given a list of numbers, it returns another list with the square of the numbers.
def squared(numbers):
    newlist=[]
    for i in range(len(numbers)):
       newlist.append(numbers[i]**2)
    return newlist   

print(squared([2,3,4,5,6]))