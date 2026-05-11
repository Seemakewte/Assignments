'''QUE1 1. Smart Voting & ID Verification System
   A government system verifies whether a citizen can vote and whether they have a valid ID.

* If age ≥ 18 → Eligible to vote
* If ID proof is available → Allowed inside booth'''


'''age = int(input("enter your age : " ))
id = input("enter your id(yes/no) : " )
if age >= 18 :
    print("Eligible to vote")

if id == "yes":
    print("Allowed inside both")'''


'''QUE2 2. Student Performance Analyzer
   A school wants to evaluate students based on marks.
* If marks ≥ 40 → Pass
* If marks ≥ 75 → Distinction'''

'''marks = int(input("enter marks : "))
if marks >= 40 :
    print("Pass")
if marks >= 75 :
    print("Distinction")'''


'''QUE3 3. E-Commerce Offer Engine
   An online store provides multiple offers independently:
* If cart value ≥ 500 → Free delivery
* If cart value ≥ 1000 → 10% discount coupon'''


'''cart_value = int(input("enter the cart value : "))
if cart_value >= 500 :
    print("Free delivery")
if cart_value >= 1000 :
    print("10% discount coupon")'''


'''QUE4 4. Gym Membership Eligibility Checker
   A gym checks multiple conditions:
* If age ≥ 18 → Allowed for gym
* If BMI > 25 → Suggest weight loss program'''


'''age = int(input("enter age : "))
BMI = int(input("enter BMI : "))

if age >= 18 :
    print("Allowed for gym")
    print("Gym access granted")
if BMI > 25 :
    print("Suggest weight loss program")
    print("Enroll in weight loss program")'''



'''QUE5. Banking Security System
   A bank validates login attempt:
* If username is "admin" → Valid user
* If password length ≥ 8 → Strong password'''

'''username = input("Enter username : ")
password = input("Enter password : ")

if username == "admin" :
    print("Valid user")
if len(password) >= 8 :
    print("Strong password")'''



'''QUE6  6. Weather Monitoring System
   A system checks weather conditions:
* If temperature ≥ 30 → Hot day
* If humidity ≥ 70 → High humidity alert'''


'''temperature = int(input("enter the temperature : "))
humidity = int(input("enter the humidity : "))
if temperature >= 30 :
    print("Hot day")   
if humidity >= 70 :
    print("High humidity alert")'''




'''QUE7 7. Salary Benefits System
   A company provides benefits:
* If salary ≥ 30000 → Eligible for PF
* If salary ≥ 50000 →Eligible for bonus'''

'''salary = int(input("enter salary : "))

if salary >= 30000 :
    #salary = "Eligible for PF"
    print("PF applicable")
 
if salary >= 50000 :
    #salary = "Eligible for bonus"
    print("Bouns applicable")'''

'''QUE 8. Number Property Checker
   A system evaluates number properties:
* If number % 2 == 0 → Even number
* If number % 5 == 0 → Divisible by 5'''


'''num = int(input("enter num : "))
if num%2 == 0 :
    print("Even number")
if num%5 == 0 :
    print("Divisible by 5")'''

'''QUE 9. Library Access System
   A library checks:
* If membership is active → Entry allowed
* If books issued < 3 → Can issue more books'''


'''membership = input("membership is active(yes/no) : ")
books_issued = int(input("enter the books issued : "))

if membership == "active" :
    print("Entry allowed")
if books_issued < 3 :
    print(" Can issue more books")'''



'''QUE 10. Online Exam System
    System evaluates exam conditions:
* If marks ≥ 40 → Pass
* If attendance ≥ 75 → Eligible for certificate'''

'''marks = int(input("enter marks : "))
attendance = int(input("enter attendance : " ))

if marks >= 40 : 
    print("pass")
if attendance >= 75 :
    print("Eligible for certificate")'''














































