# 📚 BookStore - Complete E-commerce Solution

A full-stack e-commerce platform for selling books, built with Django REST Framework backend and React frontend.

## 🚀 Quick Start

### Backend (Django)
```bash
# Activate virtual environment
venv\Scripts\activate

# Run Django server
python manage.py runserver
```
**Backend URL**: http://localhost:8000

### Frontend (React)
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies and start
npm install
npm start
```
**Frontend URL**: http://localhost:3000

### Windows Users
- **Backend**: Double-click `start.py`
- **Frontend**: Double-click `start-frontend.bat`

## 🏗️ Architecture

```
BookStore/
├── 📁 bookstore/          # Django project settings
├── 📁 books/             # Django app with models & API
├── 📁 frontend/          # React frontend application
├── 📁 templates/         # Django templates
├── 📁 media/             # User uploaded files
├── 📁 static/            # Static files
├── 📄 manage.py          # Django management
├── 📄 requirements.txt    # Python dependencies
├── 📄 start.py           # Backend starter script
└── 📄 start-frontend.bat # Frontend starter script
```

## ✨ Features

### Backend (Django REST Framework)
- **RESTful API** with comprehensive endpoints
- **Advanced filtering** and search capabilities
- **User authentication** and permissions
- **Admin interface** for content management
- **Database models** for books, authors, categories, reviews, orders
- **Custom management commands** for sample data
- **Comprehensive testing** suite

### Frontend (React)
- **Modern UI/UX** with Tailwind CSS
- **Responsive design** for all devices
- **Advanced book filtering** and search
- **Shopping cart** with local storage
- **User authentication** system
- **Beautiful animations** and transitions
- **Mobile-first** approach

## 🎯 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/books/` | GET | List all books with filtering |
| `/api/books/{id}/` | GET | Get book details |
| `/api/books/featured/` | GET | Get featured books |
| `/api/authors/` | GET | List all authors |
| `/api/categories/` | GET | List all categories |
| `/api/reviews/` | GET/POST | Book reviews |
| `/api/orders/` | GET/POST | User orders |

## 🛠️ Technology Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API toolkit
- **SQLite** - Database (production: PostgreSQL)
- **django-filter** - Advanced filtering
- **Pillow** - Image processing

### Frontend
- **React 18** - UI library
- **Tailwind CSS** - Utility-first CSS
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Lucide React** - Icon library

## 📱 Pages & Features

### Home Page
- Hero section with call-to-action
- Featured books showcase
- Statistics display
- Feature highlights

### Books Catalog
- Grid and list view modes
- Advanced filtering (category, author, price, stock)
- Search functionality
- Sorting options

### Shopping Cart
- Add/remove items
- Quantity management
- Price calculations
- Checkout process

### User Authentication
- Login/Register forms
- Password visibility toggle
- Social login options
- User profile management

## 🔧 Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup
1. Create virtual environment: `python -m venv venv`
2. Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Unix)
3. Install dependencies: `pip install -r requirements.txt`
4. Run migrations: `python manage.py migrate`
5. Create superuser: `python manage.py createsuperuser`
6. Load sample data: `python manage.py create_sample_data`
7. Start server: `python manage.py runserver`

### Frontend Setup
1. Navigate to frontend: `cd frontend`
2. Install dependencies: `npm install`
3. Start development: `npm start`

## 🎨 Design System

### Color Palette
- **Primary**: Blue gradient (#0ea5e9 → #0369a1)
- **Secondary**: Purple gradient (#d946ef → #a21caf)
- **Neutral**: Gray scale for text and backgrounds

### Typography
- **Headings**: Inter font family
- **Body**: Inter font family
- **Special**: Merriweather for serif text

### Components
- **Buttons**: Primary, secondary, outline variants
- **Cards**: Elevated with hover effects
- **Forms**: Clean, accessible inputs
- **Navigation**: Sticky with backdrop blur

## 📊 Database Models

### Core Models
- **Book**: Title, author, category, price, stock, reviews
- **Author**: Name, bio, nationality, birth date
- **Category**: Name, description, parent categories
- **Review**: User, book, rating, comment
- **Order**: User, items, status, total
- **OrderItem**: Book, quantity, price

### Relationships
- Books belong to Authors and Categories
- Reviews belong to Books and Users
- Orders contain multiple OrderItems
- Categories can have parent/child relationships

## 🚀 Deployment

### Backend Deployment
1. Set `DEBUG = False` in settings
2. Configure production database
3. Set up static file serving
4. Use Gunicorn + Nginx

### Frontend Deployment
1. Build: `npm run build`
2. Deploy `build` folder to hosting service
3. Configure API endpoint URLs

## 🧪 Testing

### Backend Tests
```bash
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 📈 Performance Features

- **Database optimization** with select_related and prefetch_related
- **API pagination** for large datasets
- **Image optimization** with Pillow
- **Frontend code splitting** and lazy loading
- **CSS optimization** with Tailwind purge

## 🔒 Security Features

- **CSRF protection** for forms
- **XSS prevention** with proper escaping
- **SQL injection protection** with ORM
- **Input validation** and sanitization
- **Secure authentication** system

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

### Common Issues
1. **Template errors**: Ensure django-filter templates are in place
2. **Database errors**: Run migrations with `python manage.py migrate`
3. **Frontend build errors**: Clear node_modules and reinstall

### Getting Help
- Check the console for error messages
- Verify both backend and frontend are running
- Ensure all dependencies are installed
- Check network requests in browser DevTools

## 🎉 Acknowledgments

- **Django Team** for the amazing web framework
- **React Team** for the incredible UI library
- **Tailwind CSS** for the utility-first CSS framework
- **Lucide** for the beautiful icon set

---

**Happy Reading! 📚✨**
