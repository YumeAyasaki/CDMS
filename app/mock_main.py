import os

from fastapi import APIRouter, FastAPI, HTTPException, Query, Request

from app.mock_services import MockProductService, Product, ProductNameUpdate

router = APIRouter()


def get_product_service(request: Request) -> MockProductService:
    return request.app.state.products


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/api/Products", response_model=list[Product])
def list_products(
    request: Request,
    PageIndex: int = Query(default=0, ge=0),
    PageSize: int = Query(default=10, ge=1, le=200),
) -> list[Product]:
    return get_product_service(request).list_products(PageIndex, PageSize)


@router.get("/api/Products/{product_id}", response_model=Product)
def get_product(product_id: int, request: Request) -> Product:
    product = get_product_service(request).get_product(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.put("/api/Products/{product_id}/activate", response_model=Product)
def activate_product(product_id: int, request: Request) -> Product:
    return set_product_active(product_id, request, True)


@router.put("/api/Products/{product_id}/deactivate", response_model=Product)
def deactivate_product(product_id: int, request: Request) -> Product:
    return set_product_active(product_id, request, False)


@router.patch("/api/Products/{product_id}", response_model=Product)
def update_product_name(
    product_id: int,
    update: ProductNameUpdate,
    request: Request,
) -> Product:
    product = get_product_service(request).update_name(product_id, update.name)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def set_product_active(
    product_id: int,
    request: Request,
    is_active: bool,
) -> Product:
    product = get_product_service(request).set_active(product_id, is_active)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


def create_app(product_service: MockProductService | None = None) -> FastAPI:
    application = FastAPI(title="Mock Inventory Service")
    application.state.products = product_service or MockProductService()
    application.include_router(router)
    return application


app = create_app(
    MockProductService(seed=int(os.environ.get("MOCK_SEED", "42")))
)
