import asyncio
from shop.models import Category, Product, product_categories
from shop.db import db_helper


async def seed_products(session):
    i_phone_1 = Product(name="iPhone X", price=756.34)
    i_phone_2 = Product(name="iPhone 15", price=869.54)

    samsung_note_1 = Product(name="Samsung Note 10", price=674.10)
    samsung_note_2 = Product(name="Samsung Note Y", price=720.92)

    samsung_galaxy_1 = Product(name="Samsung Galaxy Spice", price=487.99)
    samsung_galaxy_2 = Product(name="Samsung Galaxy 2", price=534.91)

    mac_book_pro_1 = Product(name="MacBook Pro 32GB", price=1200.50)
    mac_book_pro_2 = Product(name="MacBook Pro 64GB", price=1400.00)

    mac_book_air_1 = Product(name="MacBook Air 32GB", price=1085.90)
    mac_book_air_2 = Product(name="MacBook Air 64GB", price=1145.00)

    hp_omen_1 = Product(name="HP Omen 32GB", price=990.60)
    hp_omen_2 = Product(name="HP Omen 64GB", price=1100.00)

    hp_victus_1 = Product(name="HP Victus 32GB", price=789.64)
    hp_victus_2 = Product(name="HP Victus 64GB", price=891.15)

    lenovo_legion_1 = Product(name="Lenovo Legion 32GB", price=690.99)
    lenovo_legion_2 = Product(name="Lenovo Legion 64GB", price=740.43)

    lenovo_loq_1 = Product(name="Lenovo LOQ 32GB", price=999.99)
    lenovo_loq_2 = Product(name="Lenovo LOQ 64GB", price=899.99)

    session.add_all(
        [
            i_phone_1,
            i_phone_2,
            samsung_note_1,
            samsung_note_2,
            samsung_galaxy_1,
            samsung_galaxy_2,
            mac_book_pro_1,
            mac_book_pro_2,
            mac_book_air_1,
            mac_book_air_2,
            hp_omen_1,
            hp_omen_2,
            hp_victus_1,
            hp_victus_2,
            lenovo_legion_1,
            lenovo_legion_2,
            lenovo_loq_1,
            lenovo_loq_2,
        ]
    )
    await session.commit()

    await session.execute(
        product_categories.insert(),
        [
            {"product_id": i_phone_1.id, "category_id": 1},
            {"product_id": i_phone_1.id, "category_id": 3},
            {"product_id": i_phone_2.id, "category_id": 1},
            {"product_id": i_phone_2.id, "category_id": 3},
            {"product_id": samsung_note_1.id, "category_id": 1},
            {"product_id": samsung_note_1.id, "category_id": 4},
            {"product_id": samsung_note_1.id, "category_id": 5},
            {"product_id": samsung_note_2.id, "category_id": 1},
            {"product_id": samsung_note_2.id, "category_id": 4},
            {"product_id": samsung_note_2.id, "category_id": 5},
            {"product_id": samsung_galaxy_1.id, "category_id": 1},
            {"product_id": samsung_galaxy_1.id, "category_id": 4},
            {"product_id": samsung_galaxy_1.id, "category_id": 6},
            {"product_id": samsung_galaxy_2.id, "category_id": 1},
            {"product_id": samsung_galaxy_2.id, "category_id": 4},
            {"product_id": samsung_galaxy_2.id, "category_id": 6},
            {"product_id": mac_book_pro_1.id, "category_id": 2},
            {"product_id": mac_book_pro_1.id, "category_id": 7},
            {"product_id": mac_book_pro_1.id, "category_id": 11},
            {"product_id": mac_book_pro_2.id, "category_id": 2},
            {"product_id": mac_book_pro_2.id, "category_id": 7},
            {"product_id": mac_book_pro_2.id, "category_id": 11},
            {"product_id": mac_book_air_1.id, "category_id": 2},
            {"product_id": mac_book_air_1.id, "category_id": 7},
            {"product_id": mac_book_air_1.id, "category_id": 10},
            {"product_id": mac_book_air_2.id, "category_id": 2},
            {"product_id": mac_book_air_2.id, "category_id": 7},
            {"product_id": mac_book_air_2.id, "category_id": 10},
            {"product_id": hp_omen_1.id, "category_id": 2},
            {"product_id": hp_omen_1.id, "category_id": 8},
            {"product_id": hp_omen_1.id, "category_id": 12},
            {"product_id": hp_omen_2.id, "category_id": 2},
            {"product_id": hp_omen_2.id, "category_id": 8},
            {"product_id": hp_omen_2.id, "category_id": 12},
            {"product_id": hp_victus_1.id, "category_id": 2},
            {"product_id": hp_victus_1.id, "category_id": 8},
            {"product_id": hp_victus_1.id, "category_id": 13},
            {"product_id": hp_victus_2.id, "category_id": 2},
            {"product_id": hp_victus_2.id, "category_id": 8},
            {"product_id": hp_victus_2.id, "category_id": 13},
            {"product_id": lenovo_loq_1.id, "category_id": 2},
            {"product_id": lenovo_loq_1.id, "category_id": 9},
            {"product_id": lenovo_loq_1.id, "category_id": 15},
            {"product_id": lenovo_loq_2.id, "category_id": 2},
            {"product_id": lenovo_loq_2.id, "category_id": 9},
            {"product_id": lenovo_loq_2.id, "category_id": 15},
            {"product_id": lenovo_legion_1.id, "category_id": 2},
            {"product_id": lenovo_legion_1.id, "category_id": 9},
            {"product_id": lenovo_legion_1.id, "category_id": 14},
            {"product_id": lenovo_legion_2.id, "category_id": 2},
            {"product_id": lenovo_legion_2.id, "category_id": 9},
            {"product_id": lenovo_legion_2.id, "category_id": 14},
        ],
    )
    await session.commit()
    print("Products created!")
