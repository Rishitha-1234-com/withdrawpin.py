# Loan Approval System

# Taking Inputs
name = input("Enter Applicant Name: ")
age = int(input("Enter age: "))
salary = int(input("Enter monthly salary: "))
credit_score = int(input("Enter credit score: "))
existing_loans = int(input("Enter existing loans count: "))
employment = input("Enter Employment status(employed/unemployed: ").lower()
loan_amount = int(input("Enter loan amount Required: "))

# validation using nested conditions
if age < 21 or age > 60:
    print("rejected: age criteria not satisfied")

elif salary < 40000:
    print(salary )

elif credit_score < 750:
    print("rejected: poor credit score")

elif existing_loans >= 2:
    print("rejected: Too many existing loans")

elif employment != "employed":
    print("rejected: applicant is unemployed")

elif loan_amount > (10*salary):
    print("rejected: loan amount exceeds eligibility")

else:
    print("loan approved")



  