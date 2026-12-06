from praktikum.bun import Bun
from praktikum.database import Database


class TestDatabaseAvailableBuns:
    def test_available_buns_returns_not_empty_list(self):
        database = Database()

        buns = database.available_buns()

        assert len(buns) > 0

    def test_available_buns_are_bun_instances(self):
        database = Database()

        buns = database.available_buns()

        assert all(isinstance(bun, Bun) for bun in buns)


class TestDatabaseAvailableIngredients:
    def test_available_ingredients_returns_not_empty_list(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert len(ingredients) > 0

    def test_available_ingredients_are_ingredient_instances(self):
        from praktikum.ingredient import Ingredient

        database = Database()

        ingredients = database.available_ingredients()

        assert all(isinstance(ingredient, Ingredient) for ingredient in ingredients)