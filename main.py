import os
import sys
# DON'T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models.user import db, User
from src.routes.user import user_bp
from src.routes.auth import auth_bp
from src.routes.orders import orders_bp
from src.routes.chat import chat_bp
from src.routes.vehicles import vehicles_bp

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'

# Enable CORS for all routes
CORS(app, origins="*")

# Register blueprints
app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(vehicles_bp, url_prefix='/api')
app.register_blueprint(orders_bp, url_prefix='/api')
app.register_blueprint(chat_bp, url_prefix='/api')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

def create_default_admin():
    """Create default admin user if it doesn't exist"""
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@southernlankasale.lk',
            first_name='System',
            last_name='Administrator',
            role='admin',
            is_active=True,
            email_verified=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("Default admin user created: admin/admin123")

def create_sample_data():
    """Create sample vehicles for demonstration"""
    from src.models.user import Vehicle
    
    if Vehicle.query.count() == 0:
        
        sample_vehicles = [
            {
                'model': 'Camry',
                'brand': 'Toyota',
                'type': 'sedan',
                'year': 2023,
                'tyre_size': '215/60R16',
                'fuel_type': 'petrol',
                'engine': '2.5L 4-Cylinder',
                'price': 28500.00,
                'description': 'Reliable and fuel-efficient sedan with advanced safety features.',
                'status': 'available',
                'stock_quantity': 3
            },
            {
                'model': 'CR-V',
                'brand': 'Honda',
                'type': 'suv',
                'year': 2022,
                'tyre_size': '235/60R18',
                'fuel_type': 'petrol',
                'engine': '1.5L Turbo',
                'price': 32000.00,
                'description': 'Spacious SUV perfect for families with excellent cargo space.',
                'status': 'available',
                'stock_quantity': 2
            },
            {
                'model': '320i',
                'brand': 'BMW',
                'type': 'sedan',
                'year': 2021,
                'tyre_size': '225/50R17',
                'fuel_type': 'petrol',
                'engine': '2.0L Twin Turbo',
                'price': 45000.00,
                'description': 'Luxury sedan with premium features and exceptional performance.',
                'status': 'available',
                'stock_quantity': 1
            }
        ]
        
        admin = User.query.filter_by(username='admin').first()
        for vehicle_data in sample_vehicles:
            vehicle = Vehicle(**vehicle_data, created_by=admin.id)
            db.session.add(vehicle)
        
        db.session.commit()
        print("Sample vehicles created")

with app.app_context():
    db.create_all()
    create_default_admin()
    create_sample_data()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
            return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
