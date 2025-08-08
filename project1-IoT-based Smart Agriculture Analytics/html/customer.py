from fastapi import FastAPI, HTTPException, Form
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Database initialization
def init_db():
    conn = sqlite3.connect("pipline.db")
    cursor = conn.cursor()

    # Posts table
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

    # Customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            c_id TEXT PRIMARY KEY,
            c_name TEXT,
            c_email TEXT,
            c_phone TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

# Pydantic model for Customer
class Customer(BaseModel):
    c_id: str
    c_name: str
    c_email: str
    c_phone: str

# Route to add a new customer
@app.post("/api/addcustomer", response_model=Customer)
def add_customer(customer: Customer):
    try:
        conn = sqlite3.connect("pipline.db")
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO customers (c_id, c_name, c_email, c_phone)
            VALUES (?, ?, ?, ?)
        ''', (customer.c_id, customer.c_name, customer.c_email, customer.c_phone))
        conn.commit()
        conn.close()
        return customer
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
# Route to update a customer using form data
@app.put("/update_customer")
def update_customer(
    cid: str = Form(...),
    name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...)
):
    conn = sqlite3.connect("pipline.db")
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE customers 
        SET c_name = ?, c_email = ?, c_phone = ?
        WHERE c_id = ?
    ''', (name, email, phone, cid))
    conn.commit()
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Customer not found.")
    conn.close()
    return {"message": "Customer updated successfully"}
