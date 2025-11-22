README File 

A.Grade generator and CSV Organiser 

Two small utilities to collect course assignment grades and archive generated CSV files.
 
1.grade-generator.py: an interactive python that is responsible for entering assignments, categories(FA or SA), grades and assignments weights. Then calculates FA&SA totals, GPA, gives resubmission recommendations, and then writes grades.csv.

2.organiser.sh: shell script that archives .csv files into an archive directory.

B.REQUIREMENTS

Python extension to run grade-generator.py
Git Bash to run organiser.sh script

C.Files
1.grade-generator.py
2.organiser.sh
3.README file: to explain how the above files work

D.Usage

Run the grade generator from the project folder
 
bash
Python grade-generator.py

Follow prompts to enter:
-Assignment name (must be non-empty and unique)
-Category: FA (formative) or SA (summative) 
-Grade: numeric (0–100) - Weight: positive integer (total weights are limited by category and overall)

When finished the script prints results and writes grades.csv in the current directory. Run the organiser (archives CSV files in the current directory):

bash
chmod +x organiser.sh
./organiser.sh

This will: 
-Create an archive/directory.
-Move each .csv found in the current directory into archive/ with a timestamped filename.
-Append each archived file's details and contents to organizer.log.

D.BEHAVIOR DETAILS
 -Category maximums: formative (FA) up to 60 total weight, summative (SA) up to 40 total weight. The script enforces remaining weight per category.
  -Total available weight starts at 100 and is decreased as weights are entered.
   -GPA calculation: (total weighted grade / 100) *
   
     - Resubmission: lists the highest-weight formative assignment(s) that have grade < 50 (if any).


  E.TROUBLESHOOTING 
-If you see a ValueError when entering numbers, ensure numeric input (use integers for weight, floats allowed for grades).
-On Windows, run organiser.sh under Git Bash or WSL because it uses find, date, and mv. 
-If grades.csv already exists, the generator will overwrite it; the organiser archives CSVs before moving them.   

