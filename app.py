from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///product.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Product(db.Model):
    __tablename__ = "productos"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0, server_default="0")

    def __repr__(self):
        return f"Producto: {self.name}, precio: {self.price}, stock: {self.stock}"

def init_db():
    with app.app_context():
        db.create_all()
        print("Tabla PRODUCTO creado exitosamente")

def insertar_producto():
    with app.app_context():
        producto1 = Product(name="Computadoras",price=5541.23,stock=15)
        producto2 = Product(name="Targetas Graficas RTX 5090",price=25487.50)
        producto3 = Product(name="Teclados",price=510.23,stock=25)
        producto4 = Product(name="Mouse",price=140.23,stock=35)
        db.session.add_all([producto1,producto2,producto3,producto4])
        db.session.commit()
        print("Productos registrados exitosamente")


def query_data():
    with app.app_context():
        producto = Product.query.all()
        for item in producto:
            print(item)

def update_data():
    with app.app_context():
        print("\nActualizando Productos")
        producto = Product.query.filter_by(id=1).first()
        if producto:
            producto.name="TARJETA MADRE"
            producto.price=984.75
            producto.stock=200
            db.session.commit()
            print("\nPRODUCTO ACTULAIZADO CORRECTAMENTE")

def delete_data():
    with app.app_context():
        print("\nEliminando un producto")
        producto = Product.query.filter_by(id=2).first()
        if producto:
            db.session.delete(producto)
            db.session.commit()
            print("\nPRODUCTO ELIMINADO CORRECTAMENTE")
        else:
            print("\nNO SE ESNCONTRO EL PRODUCTO")

if __name__ == "__main__":
    #init_db()
    #insertar_producto()
    #update_data()
    delete_data()
    query_data()
