from data_manager import DataManager
from meal import Meal
from drink import Drink
from snack import Snack

def main():
    dm = DataManager()
    dm.load_data()

    while True:
         print("\nNUTRITION DAILY LOG")
         print("1. View meals")
         print("2. View drinks")
         print("3. View snacks")
         print("4. Save data")
         print("5. Exit")
         print("6. Add a meal")
         print("7. Add a drink")
         print("8. Add a snack")

         choice = input("Choose an option (1-8): ")

         if choice == "1":
            print("\nMEALS")
            for meal in dm.meals:
                print(meal.name, meal.calories, meal.protein)

         elif choice == "2":
             print("\nDRINKS")
             for drink in dm.drinks:
                    print(drink.name, drink.calories, drink.protein)

         elif choice == "3":
             print("\nSNACKS")
             for snack in dm.snacks:
                 print(snack.name, snack.calories, snack.protein)

         elif choice == "4":
             dm.save_data()
             print("Data saved.")

         elif choice == "5":
             dm.save_data()
             print("Goodbye!.")
             break

         elif choice == "6":
             name = input("Enter your meal name: ")
             calories = int(input("Enter calories: "))
             protein = float(input("Enter protein (g): "))
             carbs = float(input("Enter your meal carbs (g): "))
             fat = float(input("Enter your meal fats (g): "))
             new_meal = Meal(name, calories, protein, carbs, fat)
             dm.meals.append(new_meal)
             print("Meal added successfully!")

         elif choice == "7":
             name = input("Enter your drink name: ")
             calories = float(input("Enter calories: "))
             sugar = float(input("Enter sugar (g): "))
             protein = float(input("Enter protein (g): "))
             caffeine = float(input("Enter your drink caffeine (mg): "))
             alcohol = float(input("Enter alcohol percentage: "))
             volume = float(input("Enter volume (ml): "))
             new_drink = Drink(name, calories, sugar, protein, caffeine, alcohol, volume)
             dm.drinks.append(new_drink)
             print("Drink added successfully!")

         elif choice == "8":
             name = input("Enter your snack name: ")
             calories = float(input("Enter calories per 100g: "))
             sugar = float(input("Enter sugar per 100g: "))
             protein = float(input("Enter protein per 100g: "))
             fat = float(input("Enter fats per 100g: "))
             weight_g = float(input("Enter snack weight (g): "))

             new_snack = Snack(name, calories, sugar, protein, fat, weight_g)
             dm.snacks.append(new_snack)
             print("Snack added successfully!")











if __name__ == "__main__":
     main()