'''1. A bank wants to automate its loan approval process. The system should take salary, 
credit score, and number of existing loans as input. If the salary is greater than or equal to 30000, 
then it should check the credit score. If the credit score is greater than or equal to 750,
 the loan should be approved. Otherwise, it should check the number of existing loans. 
If the existing loans are less than 2, the loan should be conditionally approved; otherwise, it should be rejected. 
If the salary is less than 30000, the loan should be rejected. Display the final loan status.'''



'''salary = int(input("enter the salary"))
credit_score = int(input("enter credit score"))
existing_loan = int (input("enter number of exisitig loan"))

if salary >= 30000 :
    if credit_score >= 750 :
        print("Loan should be approvd")
     
    else:
        if  existing_loan < 2 :
            print("Loan Conditionally Approved")
        else:
            print("Loan rejected")
else:
    print("Loan rejected")'''


'''2. An e-commerce website provides discounts based on the cart value and user type. 
The system should take cart value and user type (premium or regular) as input.
 If the cart value is greater than or equal to 5000, then check the user type. If the user is premium,
 apply a 20% discount; otherwise, apply a 10% discount. If the cart value is less than 5000, 
then check if it is greater than or equal to 2000. If yes, apply a 5% discount; otherwise, 
no discount is applied. Display the final payable amount.'''



'''cart_value = int(input("enter cart value : "))
user_type = input("enter user type(premium/regular) : ")

if cart_value >= 5000 :
    if user_type == "premium":
        discount = cart_value * 0.20    
    else:
        discount = cart_value * 0.10
else:
    if cart_value <= 2000 :
        discount = cart_value * 0.05 
    else :
        discount = 0
final_amount = cart_value - discount
#print("Discount Applied:", discount)
print("final payable amount:", final_amount)'''


'''3. A smart electricity monitoring system categorizes usage levels for better energy management. 
The system should take the number of units consumed as input. If the units are greater than or equal to 100, then check further.
 If the units are greater than or equal to 300, assign "High Usage". Otherwise, check again. 
If the units are greater than or equal to 200, assign "Moderate Usage"; otherwise, assign "Normal Usage".
 If the units are less than 100, assign "Low Usage". Display the usage category.'''


'''units = int(input("enter number of units: "))

if units >= 100 :
    if units >= 300 :
        print("High Usage")
    else:
        if units >= 200 :
            print("Moderate Usage")
        else:
            print("Noraml Usage")
else:
    print("Low usage")'''


'''4. A gym provides personalized plans based on age, weight, and fitness goal. 
The system should take age, weight, and goal (weight loss or muscle gain) as input.
 If the age is greater than or equal to 18, then check the weight. If the weight is greater than or
 equal to 80, then check the goal. If the goal is "weight loss", assign "Cardio Plan"; otherwise, assign 
"Strength Plan". If the weight is less than 80, assign "General Fitness Plan". If the age is less than 18, display
 "Not Allowed". Display the recommended plan.'''



'''age = int(input("enter age: "))
weight = int(input("enter weight: "))
goal = input("enter goal(weight loss/weight gain): ")

if age >= 18 :
    if weight >= 80 :
        if goal == "weight loss" :
            print("Cardio plan")
        else:
            print("Strength plan")
    else:
        print("General Fitness Plan")
else:
    print("Not Allowed")'''




'''5. An ATM system processes withdrawal requests. The system should take account balance,
 withdrawal amount, and PIN status (correct or incorrect) as input. If the balance is 
greater than or equal to the withdrawal amount, then check the withdrawal limit. 
If the withdrawal amount is less than or equal to 10000, then check the PIN.
 If the PIN is correct, display "Transaction Successful"; otherwise, display "Invalid PIN". 
If the withdrawal amount exceeds 10000, display "Limit Exceeded". If the balance is less than the
 withdrawal amount, display "Insufficient Balance".'''


'''balance = float(input("enter balance: "))
withdrawal_amount = float(input("enter withdrawal amount: "))
PIN_status = input("enter pin (correct/incorrect): ")

if balance >= withdrawal_amount :
    if withdrawal_amount <= 10000 :
        if PIN_status == "correct" :
            print("Transaction Successful")
        else:
            print("Invalid PIN")
    else:       
        print("Limit Exceeded")
else:
    print("Insufficient Balance")'''
   

'''6. A movie theatre calculates ticket prices based on age, show time, and day type.
 The system should take age, show time (morning/evening), and day type (weekday/weekend) as input. 
If the age is less than 18, then check the show time. If the show time is morning, ticket price is 100; otherwise, ticket price is 150.
 If the age is 18 or above, then check the show time. If the show time is evening, 
then check the day type. If it is weekend, ticket price is 300; otherwise, 250.
 If the show time is not evening, ticket price is 200. Display the ticket price.'''



'''age = int(input("enter age: "))
show_time = input("enter show time (morning/evening): ")
day_type = input("enter day type (weekday/weekend): " )


if age < 18 :
    if show_time == "morning" :
        price = 100 
    else:
        price = 150
else:
    if show_time == "evening" :
        if day_type == "weekend" :
            price = 300
        else:
            price = 250
    else:
        price = 200
print("Ticket price:",price )'''



'''7. A company calculates employee bonuses based on experience,
 performance rating, and salary. The system should take experience (in years), rating, and salary as input. 
If the experience is greater than or equal to 5, then check the rating. If the rating is greater than or equal to 4, then check the salary.
 If the salary is less than 50000, assign a 20% bonus; otherwise, assign a 10% bonus. If the rating is less than 4, assign a 5% bonus.
 If the experience is less than 5, no bonus is given. Display the bonus amount.'''


'''Experience = int(input("enter experience in year"))
Rating = int(input("enter rating"))
Salary = int(input("enter salary"))

if Experience >= 5 :
    if Rating >= 4 :
        if Salary < 50000 :
            bonus = Salary * 0.20
        else:
            bonus = Salary * 0.10
    else:
        bonus = Salary * 0.05
else:
    bonus = "no bouns"

print("Bonus amount:",bonus)'''




'''8. A warehouse management system needs to identify the highest stock level among six different storage units to prioritize dispatch.
 The system should take the quantity of items stored in six units as input. It should compare all six values using nested conditions
 and determine which unit has the maximum stock. Display the highest stock value among all six units.'''



u1 = int(input("enter units in storage 1 : "))
u2 = int(input("enter units in storage 2 : "))
u3 = int(input("enter units in storage 3 : "))
u4 = int(input("enter units in storage 4 : "))
u5 = int(input("enter units in storage 5 : "))
u6 = int(input("enter units in storage 6 : "))

if u1 > u2 :
    if u1 > u3 :
        if u1 > u4 :
            if u1 > u5 :
                if u1 > u6 :
                    print("highest stock value : ",u1)   
                else: 
                    print("highest stock value : ",u6)   
            



















                           
























