import uvicorn
from fastapi import FastAPI

from scripts import categories, products
from shop.controllers import api_router
from shop.models import Base
from shop.db import db_helper


async def lifespan(app: FastAPI):
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with db_helper.session_factory() as session:
        await categories.seed_categories(session)
        await products.seed_products(session)

    yield

    await db_helper.engine.dispose()


app = FastAPI(lifespan=lifespan)
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run("shop.main:app", host="0.0.0.0", port=8000, reload=True)
