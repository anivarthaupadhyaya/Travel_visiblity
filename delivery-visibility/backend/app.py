from flask import Flask
from backend.routes.order_routes import order_bp
from backend.routes.shipment_routes import shipment_bp
from backend.routes.tracking_routes import tracking_bp

app = Flask(__name__)

# Register routes
app.register_blueprint(order_bp)
app.register_blueprint(shipment_bp)
app.register_blueprint(tracking_bp)


@app.route("/")
def home():
    return "Delivery Visibility System Running"

if __name__ == "__main__":
    app.run(debug=True)