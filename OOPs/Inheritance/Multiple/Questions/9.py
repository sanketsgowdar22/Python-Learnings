"""
9.	A food scientist evaluates recipes using TasteTest and NutritionCheck, 
both with evaluate_recipe(). 
The FinalRecipe class inherits from both.
Question: How can she combine taste and nutrition scores?
Hint: Cooperative inheritance ensures both evaluations are included.
"""

class TasteTest:
    def evaluate_recipe(self,taste,nutrition):
        self.taste = taste
        print(f"Taste of the recipe is {self.taste}.")
        super().evaluate_recipe(taste,nutrition)
        
class NutritionCheck:
    def evaluate_recipe(self,taste,nutrition):
        self.nutrition = nutrition
        print(f"Recipe is {self.nutrition} in nutritions.")
        
class FinalRecipe(TasteTest,NutritionCheck):
    def evaluate_recipe(self, taste, nutrition):
        return super().evaluate_recipe(taste, nutrition)
    
    def final_score(self):
        if self.taste.lower() == "good":
            if self.nutrition.lower() == "rich":
                print(f"Recipe tastes {self.taste} with {self.nutrition} nutritions.")
            else:
                print(f"Recipe tastes {self.taste} but {self.nutrition} in  nutritions.")
        else:
            if self.nutrition.lower() == "rich":
                print(f"Recipe tastes {self.taste} with {self.nutrition} nutritions.")
            else:
                print(f"Recipe tastes {self.taste} and {self.nutrition} in  nutritions.")
                
food = FinalRecipe()
food.evaluate_recipe("Good","Rich")
food.final_score()

food1 = FinalRecipe()
food1.evaluate_recipe("Poor","Rich")
food1.final_score()
