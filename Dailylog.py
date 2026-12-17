from snack import Snack
from meal import Meal
from drink import Drink


class Dailylog:
    
    def __init__(self, date, meals, drinks, snack, calorie_goal, protein_goal, spent_calories):
        self.date = date
        self.meals = []
        self.drinks = []
        self.snack = []
        self.calorie_goal = calorie_goal  #kcal
        self.protein_goal = protein_goal # g
        self.spent_calories = 0 # calories burnt

    def describe(self):
        """Return a brief summary of the daily log, including the date, number of meals, drinks, and snacks, as well as the calorie and protein goals and spent calories."""
        return f"Daily log for {self.date}: {len(self.meals)} meals, {len(self.drinks)} drinks, {len(self.snack)} snack. Calorie goal: {self.calorie_goal} kcal, Protein goal: {self.protein_goal} g, Spent calories: {self.spent_calories} kcal."

    def add_meal(self, meal):
        """Add a meal to the daily log."""
        self.meals.append(meal)

    def add_drink(self, drink):
        """Add a drink to the daily log."""
        self.drinks.append(drink)

    def add_snack(self, snack):
        """Add a snack to the daily log."""
        self.snack.append(snack)

    def total_calories(self):
        """Calculate the total calories consumed from meals, drinks, and snacks."""
        all_items = self.meals + self.drinks + self.snack
        total = 0
        for item in all_items:
            total += item.calories
        return total

    def total_protein(self):
        """Calculate the total protein consumed from meals, drinks, and snacks."""
        all_items = self.meals + self.drinks + self.snack
        total = 0
        for item in all_items:
            total += item.protein
        return total

    def is_goal_met(self):
        """Check if the calorie and protein goals have been met."""
        return self.total_calories() <= self.calorie_goal and self.total_protein() >= self.protein_goal
    
if __name__ == "__main__":

    log = Dailylog("2024-06-15", [], [], [], 2000, 100, 500)
    log.add_meal(Meal("Chicken Salad", 400, 35, 10, 5))
    log.add_drink(Drink("Beer", 150, 0, 1, 0, 5, 355))
    log.add_snack(Snack("Biscuit", 300, 15, 3, 10, 50))

    print(log.describe())
    print("Total calories consumed:", log.total_calories())
    print("Total protein consumed:", log.total_protein())
    print("Goals met:", log.is_goal_met())

log = Dailylog("2024-06-15", [], [], [], 2000, 100, 500)
log.add_meal(Meal("Chicken Salad", 400, 35, 10, 5))
log.add_drink(Drink("Beer", 150, 0, 1, 0, 5, 355))
log.add_snack(Snack("Biscuit", 450, 15, 3, 10, 50))

print(log.describe())
print("Total calories consumed:", log.total_calories())
print("Total protein consumed:", log.total_protein())
print("Goals met:", log.is_goal_met())
print("Snack details:", log.snack[0].describe())