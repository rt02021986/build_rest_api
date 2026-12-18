"""FastAPI application exposing a small in-memory items API."""

from itertools import count
from typing import Annotated

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    """Fields required to create an item."""

    name: Annotated[str, Field(min_length=1, max_length=100)]
    description: Annotated[str | None, Field(max_length=500)] = None
    price: Annotated[float, Field(ge=0)]


class Item(ItemCreate):
    """An item returned by the API."""

    id: int


def create_app() -> FastAPI:
    """Create an isolated API application and its in-memory item store."""

    app = FastAPI(
        title="Items API",
        description="A small REST API for managing items.",
        version="1.0.0",
    )
    items: dict[int, Item] = {}
    next_id = count(1)

    @app.get("/health", tags=["health"])
    def health_check() -> dict[str, str]:
        """Report whether the service is running."""

        return {"status": "ok"}

    @app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED, tags=["items"])
    def create_item(item_data: ItemCreate) -> Item:
        """Create and return an item."""

        item = Item(id=next(next_id), **item_data.model_dump())
        items[item.id] = item
        return item

    @app.get("/items", response_model=list[Item], tags=["items"])
    def list_items() -> list[Item]:
        """Return all items."""

        return list(items.values())

    @app.get("/items/{item_id}", response_model=Item, tags=["items"])
    def get_item(item_id: int) -> Item:
        """Return one item, or a 404 when it does not exist."""

        item = items.get(item_id)
        if item is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        return item

    @app.put("/items/{item_id}", response_model=Item, tags=["items"])
    def replace_item(item_id: int, item_data: ItemCreate) -> Item:
        """Replace an existing item."""

        if item_id not in items:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")

        item = Item(id=item_id, **item_data.model_dump())
        items[item_id] = item
        return item

    @app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["items"])
    def delete_item(item_id: int) -> Response:
        """Delete an item."""

        if items.pop(item_id, None) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return app


app = create_app()
