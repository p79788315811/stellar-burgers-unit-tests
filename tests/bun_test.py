from praktikum.bun import Bun


class TestBunGetName:
    def test_get_name_returns_name(self):
        bun = Bun('black bun', 100)

        assert bun.get_name() == 'black bun'


class TestBunGetPrice:
    def test_get_price_returns_price(self):
        bun = Bun('black bun', 100)

        assert bun.get_price() == 100