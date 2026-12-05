from datetime import datetime, timedelta, timezone
from typing import Any

from faker import Faker
from pydantic import BaseModel, ConfigDict, Field


class Product(BaseModel):
    product_id: int
    sku: str | None
    partner_sku: str | None
    name: str | None
    is_active: bool
    payload: dict[str, Any]
    created_at: datetime
    updated_at: datetime


class ProductNameUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str | None = Field(min_length=1)


class MockProductService:
    def __init__(self, product_count: int = 10, seed: int = 42) -> None:
        fake = Faker()
        fake.seed_instance(seed)
        base_time = datetime(2026, 1, 1, tzinfo=timezone.utc)
        self._products = {
            product_id: Product(
                product_id=product_id,
                sku=fake.bothify(text="SKU-????-####").upper(),
                partner_sku=fake.bothify(text="PARTNER-########"),
                name=fake.catch_phrase(),
                is_active=True,
                payload={
                    "category": fake.word(),
                    "description": fake.sentence(),
                },
                created_at=base_time + timedelta(seconds=product_id - 1000),
                updated_at=base_time + timedelta(seconds=product_id - 1000),
            )
            for product_id in range(1001, 1001 + product_count)
        }

    def list_products(self, page_index: int, page_size: int) -> list[Product]:
        products = sorted(self._products.values(), key=lambda product: product.product_id)
        start = page_index * page_size
        return products[start : start + page_size]

    def get_product(self, product_id: int) -> Product | None:
        return self._products.get(product_id)

    def set_active(self, product_id: int, is_active: bool) -> Product | None:
        product = self._products.get(product_id)
        if product is None:
            return None

        if product.is_active != is_active:
            product.is_active = is_active
            product.updated_at = self._next_timestamp(product.updated_at)
        return product

    def update_name(self, product_id: int, name: str | None) -> Product | None:
        product = self._products.get(product_id)
        if product is None:
            return None

        product.name = name
        product.updated_at = self._next_timestamp(product.updated_at)
        return product

    @staticmethod
    def _next_timestamp(previous: datetime) -> datetime:
        now = datetime.now(timezone.utc)
        return max(now, previous + timedelta(microseconds=1))
