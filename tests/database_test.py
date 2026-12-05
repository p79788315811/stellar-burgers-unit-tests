from praktikum.bun import Bun
from praktikum.database import Database
from praktikum.ingredient import Ingredient


class TestDatabaseAvailableBuns:
    def test_available_buns_returns_list_of_buns(self):
        database = Database()

        buns = database.available_buns()

        assert buns and all(isinstance(bun, Bun) for bun in buns)


class TestDatabaseAvailableIngredients:
    def test_available_ingredients_returns_list_of_ingredients(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert ingredients and all(
            isinstance(ingredient, Ingredient) for ingredient in ingredients
        )