class Drink:
    def __init__(self, name, calories, sugar, protein, caffeine, alcohol, volume):
        self.name = name
        self.calories = calories
        self.sugar = sugar
        self.protein = protein
        self.caffeine = caffeine
        self.alcohol = alcohol
        self.volume = volume

    def describe(self):
        return f"{self.name}: has {self.calories}kcal, {self.sugar}g of sugar, {self.protein}g of protein, {self.caffeine}mg of caffeine, {self.alcohol}% alcohol, and {self.volume}ml volume."

    def its_high_in_sugar(self):
        """Return True if sugar >= 15% of the drink's calories."""
        if self.calories == 0:
            return False
        sugar_calories = self.sugar * 4
        return sugar_calories / self.calories >= 0.15

    def its_high_in_protein(self):
        """Return True if protein >= 10% of the drink's calories."""
        if self.calories == 0:
            return False
        protein_calories = self.protein * 4
        return protein_calories / self.calories >= 0.10

    def its_high_in_caffeine(self):
        """Return True if caffeine >= 50mg."""
        return self.caffeine >= 50

    def its_high_in_alcohol(self):
        """Return True if alcohol >= 10%."""
        return self.alcohol >= 10

    def alcohol_grams(self):
        """Return the grams of alcohol in the drink(alcohol is 0.789 g per ml)."""
        alcohol_ml = self.volume * (self.alcohol / 100)
        return alcohol_ml * 0.789

    def alcohol_calories(self):
        """Return the calories from alcohol in the drink (1g of alcohol = 7 calories)."""
        alcohol_calories = self.alcohol_grams() * 7
        return alcohol_calories 
    

beer = Drink("Beer", 150, 0, 1, 0, 5, 355)
print(beer.alcohol_grams())
print(beer.alcohol_calories())