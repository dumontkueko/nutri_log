Nutrition Daily Log

Project Overview

Nutrition Daily Log is a Python based application that allows users to record, manage, save and retrieve nutritional information about their meals, drinks and snacks.
This app is designed for individuals who wants to track and manage their daily nutritional intake by recording their meals, drinks, and snacks, calculate their calories and nutrients and making better decisions about their eating habits

The application uses object oriented programming (OOP) to organise nutritional data and CSV files to store records permanently.

 Features
 
1. Add new meals, drinks and snacks.
2. View saved nutritional records.
3. Record calories, protein, carbohydrates and fats for meals.
4. Record drink information, including sugar, caffeine and alcohol content.
5. Calculate snack nutritional values based on portion weight.
6. Save nutritional records into CSV files.
7. Load previously saved records when the application starts.

 Technologies Used
 
1. Python 3 (no extra packages needed)
2. Object-Oriented Programming (OOP)
3. CSV file handling

 Project Structure

nutri_log
main.py
meal.py
drink.py
snack.py
Dailylog.py
data_manager.py
save_log.py
meals.csv
drinks.csv
snacks.csv
README.md


File Descriptions
File Purpose 

 main.py: Runs the main application and menu. 
 meal.py: Contains the Meal class and its methods. 
 drink.py: Contains the Drink class and its methods. 
 snack.py: Contains the Snack class and portion calculations. 
 Dailylog.py:  WRITE: what does this class do? 
 data_manager.py: Manages loading and saving nutritional records. 
 save_log.py:  Handles CSV reading and writing. 
 CSV files : Store nutritional records. 

How to Run the Application
1. Clone the repository and open its folder:
Type in the command:

git clone https://github.com/dumontkueko/nutri_log.git
cd nutri_log


3. Run the application:   
Command:
python3 main.py


3. Follow the menu instructions in the terminal.

Application Menu
1. View meals
2. View drinks
3. View snacks
4. Save data
5. Exit (also saves your data)
6. Add a meal
7. Add a drink
8. Add a snack

Learning Objectives
This project demonstrates practical understanding of:

1.Python classes and objects.
2.Constructors and instance attributes.
3.Functions and methods.
4.Lists and data management.
5.File handling with CSV files.

Author
Dobrel Kueko. Developed as a Python programming project.
