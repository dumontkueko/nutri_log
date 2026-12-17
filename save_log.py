import csv

from meal import Meal
from drink import Drink
from snack import Snack

# 1 SAVING F

def save_meal(meals, filename):
    """Save a list of meals to a csv file."""
    with open(filename, "w", newline="") as log:
        writer = csv.writer(log)
        writer.writerow(["name", "calories", "protein", "carbs", "fat"])
        for meal in meals:
            writer.writerow([
                meal.name,
                meal.calories,
                meal.protein,
                meal.carbs,
                meal.fat
            ])

def save_drink(drinks, filename):
    """Write a list of drinks to a CVS file."""
    with open(filename, "w", newline="") as log:
        writer = csv.writer(log)
        writer.writerow(["name", "calories", "sugar", "protein", "caffeine", "alcohol", "volume"])
        for drink in drinks:
            writer.writerow([
                drink.name,
                drink.calories,
                drink.sugar,
                drink.protein,
                drink.caffeine,
                drink.alcohol,
                drink.volume,
            ])

def save_snack(snacks, filename):
    """Write a list of snacks to a CVS file."""
    with open(filename, "w", newline="") as log:
        writer = csv.writer(log)
        writer.writerow(["name", "calories", "sugar", "protein", "fat", "weight_g"])
        for snack in snacks:
            writer.writerow([
                snack.name,
                snack.calories_per_100_g,
                snack.sugar_per_100_g,
                snack.protein_per_100_g,
                snack.fat_per_100_g,
                snack.weight_g,
            ])

# 2 READING F

def read_meal(filename):
    """Read a meal from a csv file."""
    meals = []
    with open(filename, "r", newline="") as log:
        reader = csv.DictReader(log)
        for row in reader:
           meal = Meal(
                  row["name"],
                  float(row["calories"]),
                  float(row["protein"]),
                  float(row["carbs"]),
                  float(row["fat"])
           )
           meals.append(meal)

    return meals

def read_drink(filename):
    """Read a drink from a csv file."""
    drinks = []
    with open(filename, "r", newline="") as log:
        reader = csv.DictReader(log)
        for row in reader:
            drink = Drink(
                row["name"],
                  float(row["calories"]),
                  float(row["sugar"]),
                  float(row["protein"]),
                  float(row["caffeine"]),
                  float(row["alcohol"]),
                  float(row["volume"]),
            )
            drinks.append(drink)

        return drinks

def read_snack(filename):
    """Read a snack from a csv file."""
    snacks = []
    with open(filename, "r", newline="") as log:
        reader = csv.DictReader(log)
        for row in reader:
            snack = Snack(
                row["name"],
                float(row["calories"]),
                float(row["sugar"]),
                float(row["protein"]),
                float(row["fat"]),
                float(row["weight_g"]),
            )
            snacks.append(snack)
    return snacks

#3 MAIN F test

if __name__ == "__main__":
    meals = [
        Meal("Beef potato", 500,30,60, 20),
        Meal("Chicken Salad",400,35,10,5)
    ]
    drinks = [
        Drink("Beer",120,4,0.6,0,5,10),
        Drink("Protein Shake", 250,7,30,0,0,0)
    ]
    snacks = [
        Snack("Biscuits", 450,30,9,15,500),
        Snack("Protein bar", 275,7,25,10,30)
    ]

    #Save info
    save_meal(meals, "meal.csv")
    save_drink(drinks, "drink.csv")
    save_snack(snacks, "snack.csv")

    print("Your information has been saved!")

    # Read info
    loaded_meal = read_meal("meal.csv")
    loaded_drink = read_drink("drink.csv")
    loaded_snack = read_snack("snack.csv")

    #Display
    print("\nRetrieved meals")
    for meal in loaded_meal:
        print(meal.name)
        print(meal.calories)
        print(meal.protein)
        print(meal.carbs)
        print(meal.fat)

    print("\nRetrieved drinks")
    for drink in loaded_drink:
        print(drink.name)
        print(drink.calories)
        print(drink.sugar)
        print(drink.protein)
        print(drink.caffeine)
        print(drink.alcohol)
        print(drink.volume)

    print("\nRetrieved snacks")
    for snack in loaded_snack:
        print(snack.name)
        print(snack.calories)
        print(snack.sugar)
        print(snack.protein)
        print(snack.fat)
        print(snack.weight_g)
