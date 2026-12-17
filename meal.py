class Meal:
    def __init__(self, name, calories, protein, carbs, fat):
        self.name = name
        self.calories = calories
        self.protein = protein
        self.carbs = carbs
        self.fat = fat

    def describe(self):
        return f"{self.name}: has {self.calories}kcal and {self.protein}g of protein and {self.carbs}g of carbs and {self.fat}g of fat."

    def its_high_in_protein(self):
        """Return True if protein >= 25% of the meals calories."""
        if self.calories == 0:
            return False
        protein_calories = self.protein * 4
        return protein_calories / self.calories >= 0.25

    def is_healthy(self):
        return self.calories <= 500 and self.protein >= 30

    def its_high_in_carbs(self):
        """Return True if carbs >= 50% of the meals calories."""
        if self.calories == 0:
            return False
        carbs_calories = self.carbs * 4
        return carbs_calories / self.calories >= 0.5

    def its_high_in_fat(self):
        return self.fat >= 10

if __name__ =="__main__":

    beef_stew = Meal("Beef Stew", 400, 35, 20, 15)
    print(beef_stew.describe())
    print(f"Is high in protein? {beef_stew.its_high_in_protein()}")
    print(f"Is healthy? {beef_stew.is_healthy()}")
    print(f"Is high in carbs? {beef_stew.its_high_in_carbs()}")
    print(f"Is high in fat? {beef_stew.its_high_in_fat()}")