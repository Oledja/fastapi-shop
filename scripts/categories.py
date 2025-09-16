import asyncio
from shop.models import Category
from shop.db import db_helper


import asyncio
from shop.models import Category
from shop.db import db_helper


async def seed_categories(session):
    async with db_helper.session_factory() as session:
        smartphones = Category(name="Smartphones", depth=0)
        laptops = Category(name="Laptops", depth=0)
        session.add_all([smartphones, laptops])
        await session.commit()
        await session.refresh(smartphones)
        await session.refresh(laptops)

        apple = Category(
            name="Apple", parent_id=smartphones.id, depth=smartphones.depth + 1
        )
        samsung = Category(
            name="Samsung", parent_id=smartphones.id, depth=smartphones.depth + 1
        )
        session.add_all([apple, samsung])
        await session.commit()
        await session.refresh(apple)
        await session.refresh(samsung)

        note = Category(name="Note", parent_id=samsung.id, depth=samsung.depth + 1)
        galaxy = Category(name="Galaxy", parent_id=samsung.id, depth=samsung.depth + 1)
        session.add_all([note, galaxy])
        await session.commit()

        macbook = Category(
            name="MacBook", parent_id=laptops.id, depth=laptops.depth + 1
        )
        hp = Category(name="HP", parent_id=laptops.id, depth=laptops.depth + 1)
        lenovo = Category(name="Lenovo", parent_id=laptops.id, depth=laptops.depth + 1)
        session.add_all([macbook, hp, lenovo])
        await session.commit()
        await session.refresh(macbook)
        await session.refresh(hp)
        await session.refresh(lenovo)

        air = Category(name="Air", parent_id=macbook.id, depth=macbook.depth + 1)
        pro = Category(name="Pro", parent_id=macbook.id, depth=macbook.depth + 1)

        omen = Category(name="Omen", parent_id=hp.id, depth=hp.depth + 1)
        victus = Category(name="Victus", parent_id=hp.id, depth=hp.depth + 1)

        legion = Category(name="Legion", parent_id=lenovo.id, depth=lenovo.depth + 1)
        loq = Category(name="LOQ", parent_id=lenovo.id, depth=lenovo.depth + 1)

        session.add_all([air, pro, omen, victus, legion, loq])
        await session.commit()

        print("Categories hierarchy with depth created!")
