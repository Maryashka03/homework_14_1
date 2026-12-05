import pytest

from src.models import Category, Product


def test_product_zero_quantity():
    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен"
    ):
        Product("Телефон", "Смартфон", 100000.0, 0)


def test_category_average_price():
    product1 = Product("Телефон", "Смартфон", 100.0, 2)
    product2 = Product("Ноутбук", "Компьютер", 300.0, 3)

    category = Category(
        "Техника",
        "Электронные устройства",
        [product1, product2]
    )

    assert category.average_price() == 200.0


def test_category_average_price_empty():
    category = Category(
        "Техника",
        "Электронные устройства",
        []
    )

    assert category.average_price() == 0
