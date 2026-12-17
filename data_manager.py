from save_log import (
    save_meal, save_drink, save_snack, read_meal, read_drink, read_snack
)

class DataManager:
    def __init__(self):
        """"Initialise empty lists for nutrition records"""
        self.meals = []
        self.drinks = []
        self.snacks = []

    def load_data(self):
        """"Load saved nutrition records from CVS files"""

        try:
            self.meals = read_meal("meals.csv")
        except FileNotFoundError:
            print("No meals saved. Starting with an empty list.")

        try:
            self.drinks = read_drink("drinks.csv")
        except FileNotFoundError:
            print("No drinks saved. Starting with an empty list.")

        try:
            self.snacks = read_snack("snacks.csv")
        except FileNotFoundError:
            print("No snacks saved. Starting with an empty list.")

    def save_data(self):
        """"Save nutrition records to CVS files"""
        save_meal(self.meals, "meals.csv")
        save_drink(self.drinks, "drinks.csv")
        save_snack(self.snacks, "snacks.csv")


        print("All nutrition records saved.")

if __name__ == "__main__":
    dm = DataManager()
    dm.load_data()
    print("\nData loaded successfully!")
    print("Meals:",len(dm.meals))
    print("Drinks:",len(dm.drinks))
    print("Snacks:",len(dm.snacks))