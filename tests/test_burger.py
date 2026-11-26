from unittest.mock import Mock

import pytest

from data.burger import Bun, Ingredient, IngredientTypes
from src.burger import Burger


class TestBurgerInitialization:
    def test_init_creates_empty_burger(self):
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []


class TestSetBun:
    def test_set_buns_sets_bun(self):
        burger = Burger()
        bun = Mock()
        burger.set_buns(bun)
        assert burger.bun is bun


class TestAddIngredient:
    def test_add_ingredient_appends_to_ingredients(self):
        burger = Burger()
        ingredient = Mock()
        burger.add_ingredient(ingredient)
        assert burger.ingredients == [ingredient]


class TestRemoveIngredient:
    def test_remove_ingredient_pops_by_index(self):
        burger = Burger()
        first = Mock()
        second = Mock()
        burger.ingredients = [first, second]
        burger.remove_ingredient(0)
        assert burger.ingredients == [second]


class TestMoveIngredient:
    def test_move_ingredient_moves_position(self):
        burger = Burger()
        a = Mock()
        b = Mock()
        c = Mock()
        burger.ingredients = [a, b, c]
        burger.move_ingredient(0, 2)
        assert burger.ingredients == [b, c, a]

    def test_move_ingredient_to_front(self):
        burger = Burger()
        a = Mock()
        b = Mock()
        c = Mock()
        burger.ingredients = [a, b, c]
        burger.move_ingredient(2, 0)
        assert burger.ingredients == [c, a, b]


class TestGetPrice:
    @pytest.mark.parametrize(
        'bun_price,ingredient_prices,expected',
        [
            (100, [], 200),
            (50, [30, 20], 150),
            (200, [10, 20, 30], 460),
            (0, [0], 0),
        ],
    )
    def test_get_price_uses_mock_bun_and_ingredients(
        self, bun_price, ingredient_prices, expected
    ):
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for price in ingredient_prices:
            ingredient = Mock()
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected


class TestGetReceipt:
    @pytest.mark.parametrize(
        'bun_name,bun_price,ingredient_names,expected_lines',
        [
            ('black bun', 100, [], ['(==== black bun ====)', '(==== black bun ====)']),
            (
                'white bun',
                200,
                ['sausage', 'sauce'],
                [
                    '(==== white bun ====)',
                    '= sausage =',
                    '= sauce =',
                    '(==== white bun ====)',
                ],
            ),
        ],
    )
    def test_get_receipt_builds_lines(
        self, bun_name, bun_price, ingredient_names, expected_lines
    ):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = bun_name
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)
        for name in ingredient_names:
            ingredient = Mock()
            ingredient.get_name.return_value = name
            ingredient.get_price.return_value = 50
            burger.add_ingredient(ingredient)

        receipt = burger.receipt()

        for line in expected_lines:
            assert line in receipt
        assert bun.get_name.call_count == 2
        assert '\nPrice: ' in receipt

    def test_receipt_is_alias_of_get_receipt(self):
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = 'black bun'
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        assert burger.receipt() == burger.get_receipt()


class TestWithRealIngredient:
    def test_real_filling_burger_price(self):
        burger = Burger()
        bun = Bun('black bun', 100)
        filling = Ingredient(IngredientTypes.FILLING, 'cutlet', 100)
        sauce = Ingredient(IngredientTypes.SAUCE, 'hot sauce', 100)
        burger.set_buns(bun)
        burger.add_ingredient(filling)
        burger.add_ingredient(sauce)
        assert burger.get_price() == 400
        assert burger.bun.get_name() == 'black bun'
        assert burger.ingredients[0].get_name() == 'cutlet'
        assert burger.ingredients[0].get_type() == IngredientTypes.FILLING
        assert burger.ingredients[1].get_type() == IngredientTypes.SAUCE