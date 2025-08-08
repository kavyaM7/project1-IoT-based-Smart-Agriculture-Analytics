from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Database initialization
def init_db():
    conn = sqlite3.connect("pipline.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            p_id TEXT PRIMARY KEY,
            p_name TEXT,
            p_details TEXT,
            p_cost INTEGER,
            p_discount INTEGER,
            p_mfd TEXT,
            p_owner_id INTEGER,
            body TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

def product_product_id():
    conn=sqlite3.connect("products.db")
    cursor=conn.cursor()
    cursor.execute("Select count(*) FROM products")
    count=cursor.fetchone()[0]
    return f"GK707{1000+count+1}"

# Data model for posts
class Post(BaseModel):
    p_id: str
    p_name: str
    p_details: str
    p_cost: int
    p_discount: int
    p_mfd: str
    p_owner_id: int
    body: str

# POST route to add a post
@app.post("/api/addpost", response_model=Post)
def add_post(post: Post):
    try:
        conn = sqlite3.connect("pipline.db")
        cursor = conn.cursor()
        cursor.execute(
            '''
            INSERT INTO posts (p_id, p_name, p_details, p_cost, p_discount, p_mfd, p_owner_id, body)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (
                post.p_id, post.p_name, post.p_details,
                post.p_cost, post.p_discount, post.p_mfd,
                post.p_owner_id, post.body
            )
        )
@app.put('/update_Product')
def upadateProduct(
     pid: str=Form(...),
     Name: str=Form(...),
     Details:str=Form(...),
     Cost:int=Form(...),
     Discount:int=Form(...),
     mfd:str=Form(...),
     OwnerID:int=form(...)
):
     conn = sqlite3.connect("Products.db")
     cursor = conn.cursor()
     cursor.execute('''
                    UPDATE products set p_name=?,p_details=?,p_discount=?,p_mfd=?,p_ownerid
                ''')
     conn.commit()
     if cursor.rowcount == 0:
         raise HTTPException(status_code=404, detail="Post not found.")
     conn.close()
     return {"message": "Post updated successfully"}