#!/usr/bin/env python3

import csv
import os

# ------------------ INITIAL SETUP ------------------
Grades = []   
File_header = ["Assignment", "Category", "Grade", "Weight"] 
File_name = "grades.csv"
TotalAvailableWeight = 100  

# ------------------ HELPER FUNCTIONS ------------------
def Validate_grade(Grade):
    #Validates if the grade is between 0-100
    return 0 <= Grade <= 100

def Postive(Number):
    #Check if input number is positive
    return Number > 0

def IsUnique(Assignment_name, Grades):
   #Ensure assignment name is unique (case-insensitive).
    for Grade in Grades:
        if Grade["AssignmentName"].lower() == Assignment_name.lower():
            return False
    return True

def Empty(Input_character):
    #Check if input string is empty or whitespace.
    return Input_character.strip() == ""

#MAIN INPUT LOOP 
while True:
    # Stop if no weight left
    if TotalAvailableWeight == 0:
        print("Error No Weight Left.")
        break

    # Entering Assignment name
    while True:
        Assignment_name = input("enter assignment name:")
        if Empty(Assignment_name):
            print("Assignment Can't be Empty.")
        else:
            if IsUnique(Assignment_name, Grades):
                break
            else:
                print("Assignment name must be unique. Enter a different name.")

    # Calculating current category weights
    TotalWeightFormative = sum(Grade["AssignmentWeight"] for Grade in Grades if Grade["CategoryName"] == "FA")
    TotalWeightSummative = sum(Grade["AssignmentWeight"] for Grade in Grades if Grade["CategoryName"] == "SA")

    # Entering category name
    while True:
        Category_name= input("enter category FA or SA:").upper()
        if Category_name in ("FA", "SA"):
            if Category_name == "FA":
                TotalRemainingWeightCategory = 60 - TotalWeightFormative
            else:
                TotalRemainingWeightCategory = 40 - TotalWeightSummative

            if TotalRemainingWeightCategory == 0:
                print(f"No more available weight left in {Category_name} category.")
                continue
            else:
                break
        else:
            print("Category must be FA or SA.")

    # Entering grades
    while True:
        Assignment_grades = float(input("enter grades:"))
        if Validate_grade(Assignment_grades):
            break
        else:
            print("The grades must be between 0 and 100.")

    print(f"Total remaining weight for {TotalAvailableWeight}")
    print(f"Total available weight for {Category_name}: {TotalRemainingWeightCategory}")

    # Entering weights
    while True:
        Assignment_weight = int(input("enter weight:"))
        if Postive(Assignment_weight):
            if Assignment_weight > TotalAvailableWeight:
                print("The weight must not exceed the total available weight")
            elif Assignment_weight > TotalRemainingWeightCategory:
                print(f"The weight must not exceed the remaining weight for {Category_name}:")
            else:
                break
        else:
            print("The weight must be a only a positive number.")

    # Update total
    TotalAvailableWeight -= Assignment_weight
    WeightedGrade = (Assignment_grades / 100) * Assignment_weight

    # Storing assignment data
    Grades.append({
        "AssignmentName": Assignment_name,
        "CategoryName": Category_name,
        "AssignmentGrades": Assignment_grades,
        "AssignmentWeight": Assignment_weight,
        "WeightedGrade": WeightedGrade
    })

    # Check if there are other assignments
    Other_assignments = input("Are there any other assignments? (y or n):").lower()
    if Other_assignments == 'y':
        if TotalAvailableWeight == 0:
            print("There is no weight available left.")
            break
        else:
            continue
    else:
        if TotalAvailableWeight > 0:
            print(f"There is still weight available left. It is {TotalAvailableWeight}")
            continue
        else:
            break

# Calculations
TotalFormative = sum(g["WeightedGrade"] for g in Grades if g["CategoryName"] == "FA")
TotalSummative = sum(g["WeightedGrade"] for g in Grades if g["CategoryName"] == "SA")
TotalGrades = TotalFormative + TotalSummative
GPA = (TotalGrades / 100) * 5

# Pass/Fail
if TotalFormative > TotalSummative >= 20:
    Status = "Passed"
else:
    Status = "Failed"

# Resubmission
FormativeAssignments = [g for g in Grades if g["CategoryName"] == "FA"]
FormativeAssignments.sort(key=lambda x: x["AssignmentWeight"], reverse=True)

Resubmit = []
CheckedWeights = set()

for FormativeAssignment in FormativeAssignments:
    FormativeAssignmentWeight = FormativeAssignment["AssignmentWeight"]
    if FormativeAssignmentWeight in CheckedWeights:
        continue

    SameWeight = [z for z in FormativeAssignments if z["AssignmentWeight"] == FormativeAssignmentWeight]
    ToResubmit = [LowGradedAssignment for LowGradedAssignment in SameWeight if LowGradedAssignment["AssignmentGrades"] < 50]

    if ToResubmit:
        Resubmit.extend(ToResubmit)
        break

    CheckedWeights.add(FormativeAssignmentWeight)

if Resubmit:
    Resubmission = ", ".join(a["AssignmentName"] for a in Resubmit)
else:
    Resubmission = "None"

# Results output
print(f"""
      ----RESULTS----
     
 Total Formative Grades: {TotalFormative:.2f} / 60
 Total Summative Grades: {TotalSummative:.2f} / 40
 Grades: {TotalGrades:.2f} / 100                  
 GPA: {GPA:.4f} / 5                                
 Status: {Status}                                  
 Resubmission: {Resubmission}                      
""")

# CSV Export
if os.path.exists(File_name):
    print(f"{File_name} already exists.")

with open(File_name, mode="w", newline="") as CSVFile:
    Writer = csv.DictWriter(CSVFile, fieldnames=File_header)
    Writer.writeheader()
    for g in Grades:
        Writer.writerow({
            "Assignment": g["AssignmentName"],
            "Category": g["CategoryName"],
            "Grade": g["AssignmentGrades"],
            "Weight": g["AssignmentWeight"]
        })

print("CSV file generated successfully.")
