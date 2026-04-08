from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# ✅ Company
class Company(db.Model):
    __tablename__ = 'companies'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    warehouses = db.relationship('Warehouse', backref='company', lazy=True)
    products = db.relationship('Product', backref='company', lazy=True)


# ✅ Warehouse
class Warehouse(db.Model):
    __tablename__ = 'warehouses'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200))
    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)


# ✅ Product
class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    sku = db.Column(db.String(50), unique=True, nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    threshold = db.Column(db.Integer, default=10)
    product_type = db.Column(db.String(50), default="normal")

    company_id = db.Column(db.Integer, db.ForeignKey('companies.id'), nullable=False)


# ✅ Inventory (IMPORTANT)
class Inventory(db.Model):
    __tablename__ = 'inventory'

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    warehouse_id = db.Column(db.Integer, db.ForeignKey('warehouses.id'), nullable=False)

    quantity = db.Column(db.Integer, default=0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    product = db.relationship('Product')
    warehouse = db.relationship('Warehouse')


# ✅ Inventory Logs (tracking changes)
class InventoryLog(db.Model):
    __tablename__ = 'inventory_logs'

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer)
    warehouse_id = db.Column(db.Integer)
    change = db.Column(db.Integer)
    reason = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# ✅ Supplier
class Supplier(db.Model):
    __tablename__ = 'suppliers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    contact_email = db.Column(db.String(100))


# ✅ Product-Supplier Mapping
class ProductSupplier(db.Model):
    __tablename__ = 'product_suppliers'

    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'))
    supplier_id = db.Column(db.Integer, db.ForeignKey('suppliers.id'))

    product = db.relationship('Product')
    supplier = db.relationship('Supplier')


# ✅ Bundles
class ProductBundle(db.Model):
    __tablename__ = 'product_bundles'

    id = db.Column(db.Integer, primary_key=True)
    parent_product_id = db.Column(db.Integer)
    child_product_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)