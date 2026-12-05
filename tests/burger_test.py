from unittest.mock import Mock

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient


class TestBurgerSetBuns:
    def test_set_buns_sets_bun(self):
        burger = Burger()
        bun = Bun('black bun', 100)

        burger.set_buns(bun)

        assert burger.bun is bun


class TestBurgerAddIngredient:
    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        ingredient = Ingredient('SAUCE', 'hot sauce', 100)

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]


class TestBurgerRemoveIngredient:
    def test_remove_ingredient_deletes_by_index(self):
        burger = Burger()
        first = Ingredient('SAUCE', 'hot sauce', 100)
        second = Ingredient('FILLING', 'cutlet', 200)
        burger.add_ingredient(first)
        burger.add_ingredient(second)

        burger.remove_ingredient(0)

        assert burger.ingredients == [second]


class TestBurgerMoveIngredient:
    def test_move_ingredient_reorders_list(self):
        burger = Burger()
        first = Ingredient('SAUCE', 'hot sauce', 100)
        second = Ingredient('FILLING', 'cutlet', 200)
        third = Ingredient('FILLING', 'sausage', 300)
        burger.add_ingredient(first)
        burger.add_ingredient(second)
        burger.add_ingredient(third)

        burger.move_ingredient(2, 0)

        assert burger.ingredients == [third, first, second]


class TestBurgerGetPrice:
    def test_price_doubles_bun_and_sums_ingredients(self):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        first = Mock()
        first.get_price.return_value = 50
        second = Mock()
        second.get_price.return_value = 25
        burger.set_buns(bun)
        burger.add_ingredient(first)
        burger.add_ingredient(second)

        assert burger.get_price() == 275


class TestBurgerGetReceipt:
    def test_receipt_matches_expected_text(self):
        burger = Burger()
        bun = Bun('black bun', 100)
        sauce = Ingredient('SAUCE', 'hot sauce', 100)
        filling = Ingredient('FILLING', 'cutlet', 200)
        burger.set_buns(bun)
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        expected = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '= filling cutlet =\n'
            '(==== black bun ====)\n'
            '\n'
            'Price: 500'
        )

        assert burger.get_receipt() == expected