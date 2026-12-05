from fastapi import APIRouter, FastAPI, HTTPException, Request

from app.mock_services import InventoryItem, MockInventoryService

router = APIRouter()


def get_inventory_service(request: Request) -> MockInventoryService:
    return request.app.state.inventory


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/inventory", response_model=list[InventoryItem])
def list_inventory(request: Request) -> list[InventoryItem]:
    return get_inventory_service(request).list_inventory()


@router.get("/inventory/{product_id}", response_model=InventoryItem)
def get_inventory(product_id: int, request: Request) -> InventoryItem:
    item = get_inventory_service(request).get_inventory(product_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Inventory item not found")
    return item


def create_app(inventory: MockInventoryService | None = None) -> FastAPI:
    application = FastAPI(title="Mock Inventory Service")
    application.state.inventory = inventory or MockInventoryService()
    application.include_router(router)
    return application


app = create_app()
