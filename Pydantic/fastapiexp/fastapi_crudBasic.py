from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Item(BaseModel):
    name:str
    price:float
    
items={}
#WRITE
@app.post("/items/")
async def create_item(item: Item):
    item_id =len(items)+1
    items[item_id]=item
    return { 'id':item_id,'item':item}

#READ
@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return items.get(item_id,{'Error':'Item not found'})

#UPDATE
@app.put("/items/{item_id}")
async def update_item(item_id:int,item:Item):
    if item_id in items:
        items[item_id]=item
        return{"Message":"Item updated",'item':Item}
    return {"Error":"Item not found"}

#Delete
@app.delete("/items/{item_id}")
async def delete_item(item_id:int):
    if item_id in items:
        deleted_item= items.pop(item_id)
        return {"Message": "item deleted",'item':deleted_item}
    return {"Error":"Item not found"}



