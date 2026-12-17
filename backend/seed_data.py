import random
from datetime import datetime, timedelta
from app.db.database import SessionLocal, engine, Base
from app.models.user import User
from app.models.supplier import Supplier
from app.models.product import Product
from app.models.inventory import Inventory
from app.models.sale import Sale
from app.models.forecast import Forecast
from app.models.alert import SmartAlert
from app.core.security import get_password_hash

def seed_database():
    print("Creating all database tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Check if already seeded
        existing_user = db.query(User).filter(User.email == "admin@sbu.edu").first()
        if existing_user:
            print("Database already seeded with admin user.")
            return

        print("Seeding admin user...")
        admin = User(
            username="Admin",
            email="admin@sbu.edu",
            password_hash=get_password_hash("admin123"),
            role="admin",
            created_at=datetime.utcnow()
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)

        print("Seeding 5 suppliers...")
        suppliers_data = [
            {
                "supplier_name": "TechZone Electronics Wholesale",
                "contact_person": "Marcus Vance",
                "phone": "+1 (555) 234-5678",
                "email": "orders@techzonewholesale.com",
                "lead_time_days": 7
            },
            {
                "supplier_name": "UrbanHome Living Goods",
                "contact_person": "Elena Rostova",
                "phone": "+1 (555) 876-5432",
                "email": "supply@urbanhomegoods.com",
                "lead_time_days": 10
            },
            {
                "supplier_name": "OfficePro Stationery & Gear",
                "contact_person": "Kenji Sato",
                "phone": "+1 (555) 345-6789",
                "email": "sales@officeprosupplies.com",
                "lead_time_days": 5
            },
            {
                "supplier_name": "PrimePack Shipping & Boxes",
                "contact_person": "Sarah Jenkins",
                "phone": "+1 (555) 987-6543",
                "email": "dispatch@primepack.com",
                "lead_time_days": 4
            },
            {
                "supplier_name": "FreshWear Apparel Distributors",
                "contact_person": "David Miller",
                "phone": "+1 (555) 456-7890",
                "email": "dmiller@freshwearapparel.com",
                "lead_time_days": 14
            }
        ]

        supplier_objects = []
        for s in suppliers_data:
            supplier = Supplier(user_id=admin.user_id, **s)
            db.add(supplier)
            supplier_objects.append(supplier)
        db.commit()
        for s in supplier_objects:
            db.refresh(s)

        print("Seeding 10 recognizable products & inventory records...")
        products_data = [
            {
                "sku_code": "SKU-ELEC-101",
                "product_name": "Wireless Bluetooth Headphones",
                "category": "Electronics",
                "unit_price": 79.99,
                "supplier_id": supplier_objects[0].supplier_id,
                "current_stock": 18,     # Low stock (reorder is 30)
                "reorder_level": 30,
                "max_stock": 250
            },
            {
                "sku_code": "SKU-ELEC-102",
                "product_name": "USB-C Fast Charging Cable (2m)",
                "category": "Electronics",
                "unit_price": 14.99,
                "supplier_id": supplier_objects[0].supplier_id,
                "current_stock": 145,    # Optimal
                "reorder_level": 40,
                "max_stock": 300
            },
            {
                "sku_code": "SKU-ELEC-103",
                "product_name": "Portable Power Bank (10,000mAh)",
                "category": "Electronics",
                "unit_price": 34.99,
                "supplier_id": supplier_objects[0].supplier_id,
                "current_stock": 550,    # Overstock (max 400)
                "reorder_level": 50,
                "max_stock": 400
            },
            {
                "sku_code": "SKU-HOME-201",
                "product_name": "Stainless Steel Water Bottle (1L)",
                "category": "Home & Kitchen",
                "unit_price": 24.50,
                "supplier_id": supplier_objects[1].supplier_id,
                "current_stock": 12,     # Low stock (reorder is 25)
                "reorder_level": 25,
                "max_stock": 150
            },
            {
                "sku_code": "SKU-HOME-202",
                "product_name": "Electric Drip Coffee Maker",
                "category": "Home & Kitchen",
                "unit_price": 69.00,
                "supplier_id": supplier_objects[1].supplier_id,
                "current_stock": 65,     # Optimal
                "reorder_level": 20,
                "max_stock": 120
            },
            {
                "sku_code": "SKU-OFF-301",
                "product_name": "A4 Printer Paper Ream (500 Sheets)",
                "category": "Office Supplies",
                "unit_price": 8.50,
                "supplier_id": supplier_objects[2].supplier_id,
                "current_stock": 210,    # Optimal
                "reorder_level": 60,
                "max_stock": 400
            },
            {
                "sku_code": "SKU-OFF-302",
                "product_name": "Wireless Optical Computer Mouse",
                "category": "Office Supplies",
                "unit_price": 29.99,
                "supplier_id": supplier_objects[2].supplier_id,
                "current_stock": 15,     # Low stock (reorder is 35)
                "reorder_level": 35,
                "max_stock": 200
            },
            {
                "sku_code": "SKU-PACK-401",
                "product_name": "Heavy-Duty Packing Tape (6-Roll Pack)",
                "category": "Packaging",
                "unit_price": 18.00,
                "supplier_id": supplier_objects[3].supplier_id,
                "current_stock": 80,     # Optimal
                "reorder_level": 30,
                "max_stock": 180
            },
            {
                "sku_code": "SKU-PACK-402",
                "product_name": "Medium Cardboard Shipping Boxes",
                "category": "Packaging",
                "unit_price": 2.75,
                "supplier_id": supplier_objects[3].supplier_id,
                "current_stock": 1200,   # Overstock (max 800)
                "reorder_level": 200,
                "max_stock": 800
            },
            {
                "sku_code": "SKU-APP-501",
                "product_name": "Cotton Crewneck T-Shirt (Large)",
                "category": "Apparel",
                "unit_price": 19.99,
                "supplier_id": supplier_objects[4].supplier_id,
                "current_stock": 75,     # Optimal
                "reorder_level": 25,
                "max_stock": 150
            }
        ]

        product_objects = []
        for p in products_data:
            prod = Product(
                user_id=admin.user_id,
                sku_code=p["sku_code"],
                product_name=p["product_name"],
                category=p["category"],
                unit_price=p["unit_price"],
                supplier_id=p["supplier_id"]
            )
            db.add(prod)
            db.flush()  # to get prod.product_id

            inv = Inventory(
                product_id=prod.product_id,
                current_stock=p["current_stock"],
                reorder_level=p["reorder_level"],
                max_stock=p["max_stock"],
                last_updated=datetime.utcnow()
            )
            db.add(inv)
            product_objects.append((prod, p))

        db.commit()

        print("Seeding 550+ historical sales records across 180 days...")
        regions = ["North", "South", "East", "West", "Central"]
        now = datetime.utcnow()
        sales_count = 0

        # Generate realistic time series data
        for prod, p_meta in product_objects:
            base_sales = random.randint(3, 12)
            for day_offset in range(180, 0, -1):
                sale_date = (now - timedelta(days=day_offset)).replace(
                    hour=random.randint(9, 18),
                    minute=random.randint(0, 59),
                    second=0
                )
                
                # Introduce slight weekly seasonality (higher on weekdays, lower on weekends)
                weekday = sale_date.weekday()
                multiplier = 1.2 if weekday in [1, 2, 3] else (0.7 if weekday == 6 else 1.0)
                
                # Introduce occasional promotional spikes or quiet days
                if random.random() < 0.75:  # 75% chance of sale on that day
                    qty = max(1, int(random.gauss(base_sales * multiplier, 2)))
                    amount = round(qty * prod.unit_price, 2)
                    region = random.choice(regions)

                    sale = Sale(
                        product_id=prod.product_id,
                        sale_date=sale_date,
                        quantity_sold=qty,
                        total_amount=amount,
                        region=region
                    )
                    db.add(sale)
                    sales_count += 1

        db.commit()
        print(f"Successfully seeded {sales_count} sales transactions.")

        print("Seeding initial smart alerts...")
        alerts_data = [
            {
                "product_id": product_objects[0][0].product_id,
                "alert_type": "LOW_STOCK",
                "recommended_qty": 65,
                "message": "Stock (18 units) fell below 30-day forecast demand (83 units). Recommended reorder: 65 units.",
                "status": "ACTIVE"
            },
            {
                "product_id": product_objects[2][0].product_id,
                "alert_type": "OVERSTOCK",
                "recommended_qty": 0,
                "message": "Current stock (550 units) exceeds double the forecasted demand (210 units). Risk of holding costs.",
                "status": "ACTIVE"
            },
            {
                "product_id": product_objects[3][0].product_id,
                "alert_type": "LOW_STOCK",
                "recommended_qty": 45,
                "message": "Stock (12 units) is critically below reorder threshold (25 units). Recommended reorder: 45 units.",
                "status": "ACTIVE"
            },
            {
                "product_id": product_objects[8][0].product_id,
                "alert_type": "OVERSTOCK",
                "recommended_qty": 0,
                "message": "Current stock (1200 units) significantly exceeds max warehouse capacity (800 units).",
                "status": "ACTIVE"
            }
        ]

        for a in alerts_data:
            alert = SmartAlert(
                product_id=a["product_id"],
                alert_type=a["alert_type"],
                recommended_qty=a["recommended_qty"],
                message=a["message"],
                status=a["status"],
                created_at=datetime.utcnow() - timedelta(hours=random.randint(1, 24))
            )
            db.add(alert)
        db.commit()

        print("Database seeding completed successfully!")
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise e
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
