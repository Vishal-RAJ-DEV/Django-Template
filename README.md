# 🍵 Chai Variety Django Project

A Django web application for managing and exploring different chai varieties, their recipes, ingredients, and store locations.

## 📋 Project Overview

This is a comprehensive Django application that allows users to:
- Browse different chai varieties
- View detailed chai recipes and ingredients
- Find stores that sell specific chai varieties
- Admin panel for managing chai data

## 🛠️ Technology Stack

- **Backend**: Django 5.2.7
- **Database**: SQLite (Development)
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with modern gradients and responsive design
- **Python Version**: 3.10+

## 📂 Project Structure

```
pro1/
├── manage.py                 # Django management script
├── pro1/                     # Main project settings
│   ├── settings.py          # Project configuration
│   ├── urls.py              # Main URL routing
│   ├── views.py             # Project-level views
│   └── wsgi.py              # WSGI configuration
├── pro/                      # Main application
│   ├── models.py            # Data models (Chai, Store, etc.)
│   ├── views.py             # Application views
│   ├── urls.py              # App URL routing
│   ├── admin.py             # Admin panel configuration
│   ├── forms.py             # Django forms
│   └── templates/pro/       # App-specific templates
├── templates/                # Global templates
│   ├── layout.html          # Base template
│   └── website/             # Website pages
├── static/                   # Static files (CSS, JS, Images)
│   └── style.css            # Main stylesheet
└── media/                    # User uploaded files
    └── chai_images/         # Chai variety images
```

## 🚀 Features

### 🏠 Main Pages
- **Home**: Welcome page with navigation
- **About**: Information about the project
- **Contact**: Contact information
- **All Projects**: Browse all chai varieties

### 🍃 Chai Management
- **Chai Details**: Detailed view of each chai variety
- **Ingredients**: View chai ingredients and quantities
- **Preparation Steps**: Step-by-step preparation instructions
- **Store Locator**: Find stores selling specific chai varieties

### 👨‍💼 Admin Features
- Full CRUD operations for chai varieties
- Store management with location tracking
- Ingredient and recipe management
- Image upload for chai varieties

## 🏗️ Installation & Setup

### Prerequisites
- Python 3.10+
- pip (Python package manager)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd django/pro1
```

### 2. Create Virtual Environment
```bash
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install django django-browser-reload
```

### 4. Database Setup
```bash
# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to view the application.

## 🗄️ Database Models

### ChaiVarity
- **name**: Name of the chai variety
- **image**: Uploaded image of the chai
- **description**: Detailed description
- **type**: Type of chai (Black, Green, Herbal, etc.)
- **created_at**: Creation timestamp

### Store
- **name**: Store name
- **Location**: Store address/location
- **chai_varities**: Many-to-many relationship with chai varieties

### ChaiRecipe
- **chai**: Foreign key to ChaiVarity
- **ingredients**: Recipe ingredients
- **preparation_steps**: Step-by-step instructions

### ChaiReview
- **chai**: Foreign key to ChaiVarity
- **user**: User who wrote the review
- **rating**: Rating (1-5 stars)
- **comment**: Review text

## 📱 Usage

### For Users
1. **Browse Chai**: Visit `/pro/` to see all chai varieties
2. **View Details**: Click on any chai to see detailed information
3. **Find Stores**: Use the store locator to find chai sellers

### For Administrators
1. **Access Admin**: Go to `/admin/` and login with superuser credentials
2. **Manage Chai**: Add, edit, or delete chai varieties
3. **Store Management**: Manage store locations and their chai offerings
4. **Review Moderation**: Moderate user reviews and ratings

## 🎨 Styling & Design

The application features:
- **Modern Design**: Gradient backgrounds and smooth animations
- **Responsive Layout**: Works on desktop and mobile devices
- **Card-based UI**: Clean, organized information display
- **Interactive Elements**: Hover effects and transitions
- **Professional Color Scheme**: Blue/purple gradient theme

## 🛣️ URL Structure

```
/                           # Home page
/about/                     # About page
/contact/                   # Contact page
/pro/                       # All chai varieties
/pro/<chai_id>/            # Chai details
/pro/stores/               # Store locator
/admin/                    # Admin panel
```

## 🔧 Configuration

### Settings
Key configuration files:
- `settings.py`: Main Django settings
- `urls.py`: URL routing configuration
- `admin.py`: Admin panel customization

### Static Files
- CSS files in `static/style.css`
- Images served from `media/` directory
- Static file handling configured in settings

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is for educational purposes. Feel free to use and modify as needed.

## 🆘 Support

For support or questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Review the code comments for implementation details
- Open an issue in the repository

## 🔮 Future Enhancements

- User authentication and profiles
- Advanced search and filtering
- Rating and review system
- API development for mobile apps
- Payment integration for online orders
- Multi-language support

---

**Happy Chai Brewing! 🍵**