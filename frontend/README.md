# BookStore Frontend

A beautiful, modern React-based frontend for the BookStore API. Built with React 18, Tailwind CSS, and Lucide React icons.

## ✨ Features

- **Modern Design**: Clean, responsive design with beautiful animations
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile devices
- **Advanced Filtering**: Search, filter, and sort books by various criteria
- **Shopping Cart**: Full cart functionality with local storage persistence
- **User Authentication**: Login/Register system with context management
- **Beautiful UI Components**: Custom components with smooth transitions
- **Mobile-First**: Optimized for mobile devices with touch-friendly interactions

## 🚀 Quick Start

### Prerequisites

- Node.js 16+ and npm
- Django backend running on `http://localhost:8000`

### Installation

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm start
   ```

4. **Open your browser:**
   Navigate to `http://localhost:3000`

### Windows Users

Simply double-click `start.bat` to automatically install dependencies and start the server.

## 🛠️ Built With

- **React 18** - Modern React with hooks and functional components
- **React Router 6** - Client-side routing
- **Tailwind CSS** - Utility-first CSS framework
- **Lucide React** - Beautiful, customizable icons
- **Axios** - HTTP client for API requests
- **Context API** - State management for auth and cart

## 📱 Pages & Components

### Pages
- **Home** (`/`) - Hero section, featured books, and call-to-action
- **Books** (`/books`) - Complete book catalog with advanced filtering
- **Book Detail** (`/books/:id`) - Individual book information
- **Authors** (`/authors`) - Author listings and information
- **Categories** (`/categories`) - Book category browsing
- **Login** (`/login`) - User authentication
- **Register** (`/register`) - User registration
- **Cart** (`/cart`) - Shopping cart management

### Components
- **Navbar** - Responsive navigation with search and user menu
- **Footer** - Comprehensive footer with links and newsletter signup
- **BookCard** - Reusable book display component
- **FilterPanel** - Advanced filtering and search functionality

## 🎨 Design System

### Colors
- **Primary**: Blue gradient (`#0ea5e9` to `#0369a1`)
- **Secondary**: Purple gradient (`#d946ef` to `#a21caf`)
- **Neutral**: Gray scale for text and backgrounds

### Typography
- **Headings**: Inter font family
- **Body**: Inter font family
- **Serif**: Merriweather for special text

### Components
- **Buttons**: Primary, secondary, and outline variants
- **Cards**: Elevated cards with hover effects
- **Forms**: Clean, accessible form inputs
- **Navigation**: Sticky navbar with backdrop blur

## 🔧 Configuration

### Environment Variables
The frontend is configured to proxy API requests to the Django backend at `http://localhost:8000`.

### Tailwind Configuration
Custom color palette, fonts, and animations are defined in `tailwind.config.js`.

## 📱 Responsive Breakpoints

- **Mobile**: `< 768px`
- **Tablet**: `768px - 1024px`
- **Desktop**: `> 1024px`

## 🚀 Deployment

### Build for Production
```bash
npm run build
```

### Deploy to Netlify/Vercel
1. Build the project: `npm run build`
2. Upload the `build` folder to your hosting service
3. Configure environment variables if needed

## 🧪 Testing

```bash
npm test
```

## 📁 Project Structure

```
frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── Navbar.js
│   │   └── Footer.js
│   ├── contexts/
│   │   ├── AuthContext.js
│   │   └── CartContext.js
│   ├── pages/
│   │   ├── Home.js
│   │   ├── Books.js
│   │   ├── Login.js
│   │   └── ...
│   ├── App.js
│   ├── index.js
│   └── index.css
├── package.json
├── tailwind.config.js
└── README.md
```

## 🔗 API Integration

The frontend integrates with the Django REST API endpoints:

- **Books**: `/api/books/`
- **Authors**: `/api/authors/`
- **Categories**: `/api/categories/`
- **Reviews**: `/api/reviews/`
- **Orders**: `/api/orders/`

## 🎯 Key Features

### Advanced Book Filtering
- Search by title, author, or description
- Filter by category, author, price range
- Sort by various criteria (newest, price, rating)
- Stock availability filtering

### Shopping Cart
- Add/remove books
- Quantity management
- Local storage persistence
- Cart total calculation

### User Experience
- Smooth animations and transitions
- Loading states and error handling
- Responsive design for all devices
- Accessible form controls

## 🚀 Performance Features

- **Code Splitting**: Route-based code splitting
- **Lazy Loading**: Images and components loaded on demand
- **Optimized Bundles**: Efficient webpack configuration
- **CSS Optimization**: Purged unused Tailwind classes

## 🔒 Security Features

- **Input Validation**: Form validation and sanitization
- **XSS Protection**: Safe rendering of user content
- **CSRF Protection**: Django backend handles CSRF tokens
- **Secure Headers**: Proper security headers configuration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

If you encounter any issues:

1. Check the browser console for errors
2. Verify the Django backend is running
3. Check network requests in DevTools
4. Ensure all dependencies are installed

## 🎉 Acknowledgments

- **Tailwind CSS** for the amazing utility-first CSS framework
- **Lucide React** for the beautiful icon set
- **React Team** for the incredible React framework
- **Django REST Framework** for the robust backend API

