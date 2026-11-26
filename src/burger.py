from data.burger import IngredientTypes


class Burger:
    def __init__(self):
        self.bun = None
        self.ingredients = []

    def set_buns(self, bun):
        self.bun = bun

    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    def remove_ingredient(self, index):
        self.ingredients.pop(index)

    def move_ingredient(self, index, new_index):
        ingredient = self.ingredients.pop(index)
        self.ingredients.insert(new_index, ingredient)

    def get_price(self):
        price = self.bun.get_price() * 2

        for ingredient in self.ingredients:
            price += ingredient.get_price()

        return price

    def get_receipt(self):
        receipt = []

        receipt.append(f'(==== {self.bun.get_name()} ====)')

        for ingredient in self.ingredients:
            receipt.append(f'= {ingredient.get_name()} =')

        receipt.append(f'(==== {self.bun.get_name()} ====)')
        receipt.append(f'\nPrice: {self.get_price()}')

        return '\n'.join(receipt)

    def receipt(self):
        return self.get_receipt()