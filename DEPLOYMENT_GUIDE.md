# Enhanced Southern Lanka Sale - Deployment Guide

## Overview

This enhanced version of the Southern Lanka Sale system includes multi-user authentication, customer registration, vehicle ordering, and chatbot messaging functionality.

## System Requirements

- Python 3.11 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Quick Start

### 1. Setup Virtual Environment

```bash
# Navigate to project directory
cd enhanced_southern_lanka_sale

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python src/main.py
```

The application will be available at: http://localhost:5000

## Default Credentials

### Admin Account
- **Username**: admin
- **Password**: admin123

## Features Overview

### 1. Multi-User System
- **Admin**: Full system access, user management, vehicle management, order management
- **Staff**: Vehicle management, order processing, customer support
- **Customer**: Browse vehicles, place orders, view order history, use chatbot

### 2. Enhanced Authentication
- Secure password hashing
- Session-based authentication
- Role-based access control
- Customer registration system

### 3. Vehicle Management
- Complete CRUD operations
- Search and filtering
- Inventory management
- Stock tracking

### 4. Order Management
- Customer order placement
- Order status tracking
- Admin order processing
- Order history

### 5. Chatbot System
- Rule-based responses
- Business information queries
- Vehicle availability checks
- Order status inquiries

## API Endpoints

### Authentication
- `POST /api/auth/register` - Customer registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile

### Vehicle Management
- `GET /api/vehicles` - List vehicles
- `GET /api/vehicles/{id}` - Get vehicle details
- `POST /api/vehicles` - Create vehicle (admin/staff)
- `PUT /api/vehicles/{id}` - Update vehicle (admin/staff)
- `DELETE /api/vehicles/{id}` - Delete vehicle (admin/staff)

### Order Management
- `GET /api/orders` - List orders
- `GET /api/orders/{id}` - Get order details
- `POST /api/orders` - Create order (customer)
- `PUT /api/orders/{id}` - Update order (admin/staff)

### User Management
- `GET /api/users` - List users (admin/staff)
- `POST /api/users` - Create user (admin)
- `PUT /api/users/{id}` - Update user (admin)
- `DELETE /api/users/{id}` - Delete user (admin)

### Chatbot
- `POST /api/chat/session` - Start chat session
- `POST /api/chat/message` - Send message
- `GET /api/chat/history/{session_id}` - Get chat history

## Database Schema

The system uses SQLite database with the following tables:
- **users** - User accounts with roles
- **vehicles** - Vehicle inventory
- **orders** - Customer orders
- **chat_messages** - Chatbot conversations
- **user_sessions** - Authentication sessions

## Configuration

### Environment Variables
- `SECRET_KEY` - Flask secret key (change for production)
- `SQLALCHEMY_DATABASE_URI` - Database connection string

### Production Deployment

1. **Update Secret Key**
   ```python
   app.config['SECRET_KEY'] = 'your-production-secret-key'
   ```

2. **Configure Database**
   - For production, consider using PostgreSQL or MySQL
   - Update the database URI in `src/main.py`

3. **Enable HTTPS**
   - Use a reverse proxy like Nginx
   - Configure SSL certificates

4. **Environment Configuration**
   - Set `debug=False` for production
   - Configure proper logging

## Security Considerations

### 1. Authentication
- Passwords are hashed using Werkzeug security
- Session tokens have expiration times
- Role-based access control implemented

### 2. Data Protection
- Input validation on all forms
- SQL injection prevention through ORM
- XSS protection through proper escaping

### 3. API Security
- CORS configured for secure access
- Authentication required for sensitive operations
- Proper HTTP status codes and error handling

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   # Kill process using port 5000
   lsof -ti:5000 | xargs kill -9
   ```

2. **Database Issues**
   ```bash
   # Delete database and restart
   rm src/database/app.db
   python src/main.py
   ```

3. **Permission Errors**
   ```bash
   # Ensure proper file permissions
   chmod +x src/main.py
   ```

## File Structure

```
enhanced_southern_lanka_sale/
├── src/
│   ├── models/
│   │   └── user.py          # Database models
│   ├── routes/
│   │   ├── auth.py          # Authentication routes
│   │   ├── user.py          # User management routes
│   │   ├── vehicles.py      # Vehicle management routes
│   │   ├── orders.py        # Order management routes
│   │   └── chat.py          # Chatbot routes
│   ├── static/              # Frontend files
│   │   ├── css/
│   │   ├── js/
│   │   └── index.html
│   ├── database/
│   │   └── app.db           # SQLite database
│   └── main.py              # Main application file
├── venv/                    # Virtual environment
├── requirements.txt         # Python dependencies
├── system_analysis.md       # System analysis document
├── enhanced_system_design.md # Design documentation
├── testing_results.md       # Testing results
└── DEPLOYMENT_GUIDE.md      # This file
```

## Support

For technical support or questions about the enhanced system:
1. Check the testing_results.md for known issues
2. Review the enhanced_system_design.md for architecture details
3. Examine the system_analysis.md for implementation details

## Changelog

### Enhanced Features Added
- Multi-user authentication system
- Customer registration functionality
- Vehicle ordering system
- Chatbot messaging
- Role-based permissions
- Enhanced database schema
- Comprehensive API endpoints
- Security improvements

### Original Features Maintained
- Admin dashboard
- Vehicle management
- Sales analytics
- Responsive design
- Professional UI/UX

