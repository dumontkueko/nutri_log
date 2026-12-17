class Snack:
    """A snack eaten in a given portion, entered from per-100 g label values."""

    def __init__(self, name, calories_per_100_g, sugar_per_100_g,
                 protein_per_100_g, fat_per_100_g, weight_g):
        self.name = name
        self.weight_g = weight_g
        self.calories_per_100_g = calories_per_100_g  # label value
        #Original Value per 100_g
        self.sugar_per_100_g = sugar_per_100_g
        self.protein_per_100_g = protein_per_100_g
        self.fat_per_100_g = fat_per_100_g
        # Portion values: label value x weight / 100
        self.calories = calories_per_100_g * weight_g / 100
        self.sugar = sugar_per_100_g * weight_g / 100
        self.protein = protein_per_100_g * weight_g / 100
        self.fat = fat_per_100_g * weight_g / 100

    def describe(self):
        """Return a short text about the portion."""
        return (
            f"{self.name} ({self.weight_g} g): {self.calories} kcal, "
            f"{self.sugar} g sugar, {self.protein} g protein, "
            f"{self.fat} g fat."
        )

    def its_high_in_sugar(self):
        """Return True if sugar gives 15% or more of the calories."""
        if self.calories == 0:
            return False
        return self.sugar * 4 / self.calories >= 0.15

    def its_high_in_protein(self):
        """Return True if protein gives 10% or more of the calories."""
        if self.calories == 0:
            return False
        return self.protein * 4 / self.calories >= 0.10

    def its_high_in_fat(self):
        """Return True if fat gives 20% or more of the calories."""
        if self.calories == 0:
            return False
        return self.fat * 9 / self.calories >= 0.20

    def its_high_in_calories(self):
        """Return True if the snack has 400 kcal or more per 100 g."""
        return self.calories_per_100_g >= 400


if __name__ == "__main__":
    biscuit = Snack("Biscuit", 450, 20, 5, 15, 50)
    print(biscuit.describe())
    print("its high in sugar:", biscuit.its_high_in_sugar())
    print("its high in protein:", biscuit.its_high_in_protein())
    print("its high in fat:", biscuit.its_high_in_fat())
    print("its high in calories:", biscuit.its_high_in_calories())
