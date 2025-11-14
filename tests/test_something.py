def customer_payload(name="Choon", email="choon@email.com", customer_since=2000):
    return {"name": name, "email": email, "customer_since": customer_since}

def order_payload(order_number="123", total_cents=1, customer_id=1):
    return {"order_number": order_number, "total_cents": total_cents, "customer_id": customer_id}  

def test_add_customer(client):
    r = client.post("/api/customers", json = customer_payload())
    assert r.status_code == 201

def test_add_customer_fail(client):
    client.post("/api/customers", json = customer_payload())
    r = client.post("/api/customers", json = customer_payload())
    assert r.status_code == 409

def test_get_customers(client):
    client.post("/api/customers", json = customer_payload())
    r = client.get("/api/customers")
    assert r.status_code == 200

def test_get_customer(client):
    client.post("/api/customers", json = customer_payload())
    r = client.get("/api/customers/1")
    assert r.status_code == 200

def test_get_customer_fail(client):
    r = client.get("/api/customers/1")
    assert r.status_code == 404

def test_full_update_customer(client):
    client.post("/api/customers", json = customer_payload())
    r = client.put("/api/customers/1", json = customer_payload(name="Choo", email="choo@email.com", customer_since=2001))
    assert r.status_code == 200

def test_full_update_customer_fail(client):
    r = client.put("/api/customers/1", json = customer_payload(name="Choo", email="choo@email.com", customer_since=2001))
    assert r.status_code == 404

def test_partial_update_customer(client):
    client.post("/api/customers", json = customer_payload())
    r = client.patch("/api/customers/1", json = customer_payload(name="Choo"))
    assert r.status_code == 200

def test_partial_update_customer_fail(client):
    r = client.patch("/api/customers/1", json = customer_payload(name="Choo"))
    assert r.status_code == 404

def test_delete_customer(client):
    client.post("/api/customers", json = customer_payload())
    r = client.delete("/api/customers/1")
    assert r.status_code == 204

def test_delete_customer_fail(client):
    r = client.delete("/api/customers/1")
    assert r.status_code == 404

def test_add_order(client):
    client.post("/api/customers", json = customer_payload())
    r = client.post("/api/orders", json = order_payload())
    assert r.status_code == 201

def test_add_order_fail(client):
    client.post("/api/customers", json = customer_payload())
    client.post("/api/orders", json = order_payload())
    r = client.post("/api/orders", json = order_payload())
    assert r.status_code == 409

def test_get_orders(client):
    client.post("/api/customers", json = customer_payload())
    client.post("/api/orders", json = order_payload())
    r = client.get("/api/orders")
    assert r.status_code == 200

def test_get_order(client):
    client.post("/api/customers", json = customer_payload())
    client.post("/api/orders", json = order_payload())
    r = client.get("/api/orders/1")
    assert r.status_code == 200

def test_get_order_fail(client):
    client.post("/api/customers", json = customer_payload())
    r = client.get("/api/orders/1")
    assert r.status_code == 404