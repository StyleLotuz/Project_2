from fastapi import FastAPI, HTTPException
from .models import Item

app = FastAPI(title="Proyecto 2 - METODOS HTTP")

items_db: list[Item] = []

@app.post("/items", response_model=Item)
def create_item(item: Item):   
    items_db.append(item)
    return item

@app.get("/items", response_model=list[Item])
async def get_items():
    return items_db
    
@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code = 400, detail="Item no encontrado")

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, update_item: Item):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db[index] = update_item
            return update_item
    raise HTTPException(status_code=404, detail="Item no encontrado")

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            items_db.remove(item)
            return {"message": "Item eliminado"}
    raise HTTPException(status_code=404, detail="Item no encontrado")