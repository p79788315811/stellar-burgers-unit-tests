from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE


class TestIngredientGetType:
    def test_get_type_returns_sauce(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'hot sauce', 100)

        assert ingredient.get_type() == INGREDIENT_TYPE_SAUCE

    def test_get_type_returns_filling(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, 'cutlet', 100)

        assert ingredient.get_type() == INGREDIENT_TYPE_FILLING


class TestIngredientGetName:
    def test_get_name_returns_name(self):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, 'hot sauce', 100)

        assert ingredient.get_name() == 'hot sauce'


class TestIngredientGetPrice:
    def test_get_price_returns_price(self):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, 'cutlet', 100)

        assert ingredient.get_price() == 100