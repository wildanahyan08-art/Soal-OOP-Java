print("===========================================================================")
print("Question 1")
print("===========================================================================")
def check_even_odd(num): return "Even" if num % 2 == 0 else "Odd"
# Test
print(f"The number is {check_even_odd(4)}") 
print(f"The number is {check_even_odd(7)}") 

print("===========================================================================")
print("Question 2")
print("===========================================================================")
def check_number(num): return "Positive" if num > 0 else "Negative" if num < 0 else "Zero"
# Test
print(f"The number is {check_number(10)}")  
print(f"The number is {check_number(-5)}")  
print(f"The number is {check_number(0)}")   

print("===========================================================================")
print("Question 3") 
print("===========================================================================")
def is_anagram(str1, str2): return sorted(str1.lower()) == sorted(str2.lower())
# Test
print(is_anagram("listen", "silent"))  
print(is_anagram("hello", "world"))    

print("===========================================================================")
print("Question 4")
print("===========================================================================")
def factorial(n): return 1 if n == 0 else n * factorial(n-1)
# Test
print(factorial(5))  
print(factorial(0)) 

print("===========================================================================")
print("Question 5")
print("===========================================================================")
def is_palindrome(s): return s == s[::-1]
# Test
print(is_palindrome("racecar"))  
print(is_palindrome("python"))   
print(is_palindrome("habibah"))  

print("===========================================================================")
print("Question 6")
print("===========================================================================")
def is_armstrong(num): return num == sum(int(digit)**len(str(num)) for digit in str(num))
# Test
print(is_armstrong(153))  
print(is_armstrong(370))  
print(is_armstrong(123))  

print("===========================================================================")
print("Question 7")
print("===========================================================================")
class BankAccount:
    def __init__(self, name):
        self.name = name
        self.balance = 0
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited {amount}. New balance: {self.balance}"
        return "Invalid deposit amount"
    
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return f"Withdrew {amount}. New balance: {self.balance}"
        return "Invalid withdrawal amount or insufficient funds"
# Test
account = BankAccount("Name")
print(account.deposit(1000))  
print(account.withdraw(500))  
print(account.withdraw(600)) 

print("===========================================================================")
print("Question 8")
print("===========================================================================")
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
        return f"Grade {grade} added."
    
    def get_average(self):
        return f"Average grade: {sum(self.grades)/len(self.grades):.1f}" if self.grades else "No grades available"
# Test
student = Student("Alice")
print(student.add_grade(90))  
print(student.add_grade(80))  
print(student.add_grade(70))  
print(student.get_average()) 





