# Enhanced Southern Lanka Sale System Design

## System Architecture

### Multi-Tier Architecture
1. **Frontend Layer**: Enhanced HTML/CSS/JavaScript with customer features
2. **Backend Layer**: Flask REST API with authentication and business logic
3. **Data Layer**: SQLite database with proper schema design
4. **Integration Layer**: Chatbot service integration

## User Roles and Permissions

### 1. Admin Role
**Permissions:**
- Full system access
- User management (create/edit/delete staff and customers)
- Vehicle management (CRUD operations)
- Order management (view all orders, update status)
- System analytics and reporting
- Chatbot configuration

### 2. Staff Role
**Permissions:**
- Vehicle management (CRUD operations)
- Order processing (view and update order status)
- Customer support (view customer details)
- Limited analytics (own performance)

### 3. Customer Role
**Permissions:**
- Browse vehicle catalog
- Place vehicle orders
- View order history and status
- Update personal profile
- Use chatbot for support
- Leave reviews and feedback

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(20),
    address TEXT,
    role ENUM('admin', 'staff', 'customer') DEFAULT 'customer',
    is_active BOOLEAN DEFAULT TRUE,
    email_verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Vehicles Table (Enhanced)
```sql
CREATE TABLE vehicles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    model VARCHAR(100) NOT NULL,
    brand VARCHAR(50) NOT NULL,
    type VARCHAR(30) NOT NULL,
    year INTEGER,
    tyre_size VARCHAR(20),
    fuel_type VARCHAR(20) NOT NULL,
    engine VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    description TEXT,
    status ENUM('available', 'sold', 'reserved') DEFAULT 'available',
    stock_quantity INTEGER DEFAULT 1,
    image_url VARCHAR(255),
    created_by INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (created_by) REFERENCES users(id)
);
```

### Orders Table
```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    vehicle_id INTEGER NOT NULL,
    order_number VARCHAR(20) UNIQUE NOT NULL,
    status ENUM('pending', 'confirmed', 'processing', 'completed', 'cancelled') DEFAULT 'pending',
    total_amount DECIMAL(10,2) NOT NULL,
    down_payment DECIMAL(10,2),
    payment_method VARCHAR(50),
    delivery_address TEXT,
    notes TEXT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expected_delivery DATE,
    completed_at TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES users(id),
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id)
);
```

### Chat Messages Table
```sql
CREATE TABLE chat_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id VARCHAR(100) NOT NULL,
    user_id INTEGER,
    message TEXT NOT NULL,
    sender_type ENUM('customer', 'bot', 'staff') NOT NULL,
    message_type ENUM('text', 'quick_reply', 'image') DEFAULT 'text',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### User Sessions Table
```sql
CREATE TABLE user_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    session_token VARCHAR(255) UNIQUE NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## API Endpoints Design

### Authentication Endpoints
- `POST /api/auth/register` - Customer registration
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `POST /api/auth/refresh` - Refresh JWT token
- `POST /api/auth/forgot-password` - Password reset request
- `POST /api/auth/reset-password` - Password reset confirmation

### User Management Endpoints
- `GET /api/users/profile` - Get current user profile
- `PUT /api/users/profile` - Update user profile
- `GET /api/users` - List users (admin/staff only)
- `POST /api/users` - Create user (admin only)
- `PUT /api/users/{id}` - Update user (admin only)
- `DELETE /api/users/{id}` - Delete user (admin only)

### Vehicle Management Endpoints
- `GET /api/vehicles` - List vehicles (public)
- `GET /api/vehicles/{id}` - Get vehicle details
- `POST /api/vehicles` - Create vehicle (admin/staff)
- `PUT /api/vehicles/{id}` - Update vehicle (admin/staff)
- `DELETE /api/vehicles/{id}` - Delete vehicle (admin/staff)
- `GET /api/vehicles/search` - Search vehicles

### Order Management Endpoints
- `GET /api/orders` - List orders (role-based filtering)
- `GET /api/orders/{id}` - Get order details
- `POST /api/orders` - Create order (customer)
- `PUT /api/orders/{id}` - Update order status (admin/staff)
- `DELETE /api/orders/{id}` - Cancel order
- `GET /api/orders/customer/{id}` - Get customer orders

### Chatbot Endpoints
- `POST /api/chat/message` - Send message to chatbot
- `GET /api/chat/history/{session_id}` - Get chat history
- `POST /api/chat/session` - Start new chat session

## Frontend Enhancements

### New Pages/Components
1. **Customer Registration Page**
   - Registration form with validation
   - Email verification flow
   - Terms and conditions

2. **Customer Login Page**
   - Login form
   - Forgot password link
   - Social login options (future)

3. **Customer Dashboard**
   - Profile overview
   - Order history
   - Favorite vehicles
   - Quick actions

4. **Vehicle Catalog (Public)**
   - Enhanced vehicle browsing
   - Search and filter functionality
   - Vehicle comparison
   - Detailed vehicle pages

5. **Order Management**
   - Order placement flow
   - Order tracking
   - Order history
   - Payment integration

6. **Chatbot Interface**
   - Chat widget
   - Quick reply buttons
   - File upload support
   - Chat history

### Enhanced Admin Features
1. **User Management Dashboard**
   - User list with role management
   - User activity monitoring
   - Bulk operations

2. **Advanced Analytics**
   - Sales reports
   - Customer analytics
   - Inventory reports
   - Performance metrics

3. **Order Management System**
   - Order processing workflow
   - Status updates
   - Customer communication

## Chatbot Functionality

### Core Features
1. **FAQ Automation**
   - Common questions about vehicles
   - Business hours and location
   - Pricing and financing options

2. **Order Support**
   - Order status inquiries
   - Order modification requests
   - Delivery tracking

3. **Vehicle Information**
   - Vehicle specifications
   - Availability checks
   - Price comparisons

4. **Lead Generation**
   - Contact information collection
   - Appointment scheduling
   - Test drive requests

### Implementation Approach
- Rule-based chatbot for initial implementation
- Integration with vehicle and order databases
- Escalation to human support when needed
- Chat history persistence

## Security Considerations

### Authentication & Authorization
- JWT tokens for API authentication
- Password hashing with bcrypt
- Role-based access control middleware
- Session management

### Data Protection
- Input validation and sanitization
- SQL injection prevention
- XSS protection
- CSRF protection

### Privacy
- Customer data encryption
- GDPR compliance considerations
- Data retention policies
- Secure password reset flow

## Implementation Phases

### Phase 1: Backend Foundation
- Flask application setup
- Database schema implementation
- Basic authentication system
- User management APIs

### Phase 2: Customer Registration
- Registration frontend
- Email verification
- Customer dashboard
- Profile management

### Phase 3: Vehicle Ordering System
- Order placement functionality
- Order management for staff/admin
- Inventory integration
- Order tracking

### Phase 4: Chatbot Integration
- Basic chatbot implementation
- FAQ system
- Order status integration
- Chat interface

### Phase 5: Testing & Deployment
- Comprehensive testing
- Performance optimization
- Security audit
- Production deployment

