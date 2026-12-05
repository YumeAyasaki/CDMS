from faker import Faker
from pydantic import BaseModel, Field


class InventoryItem(BaseModel):
    product_id: int
    sku: str
    available_quantity: int = Field(ge=0)
    location: str


class MockInventoryService:
    def __init__(self, item_count: int = 10) -> None:
        fake = Faker()
        self._items = {
            product_id: InventoryItem(
                product_id=product_id,
                sku=fake.bothify(text="SKU-????-####").upper(),
                available_quantity=fake.random_int(min=0, max=500),
                location=fake.city(),
            )
            for product_id in range(1001, 1001 + item_count)
        }

    def list_inventory(self) -> list[InventoryItem]:
        return list(self._items.values())

    def get_inventory(self, product_id: int) -> InventoryItem | None:
        return self._items.get(product_id)
