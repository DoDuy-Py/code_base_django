# Django Backend - Quick Start Guide

## 🚀 Quick Start

### 1. Setup Environment
```bash
cd /home/ubuntu/Documents/code_base_django
source .venv/bin/activate
```

### 2. Run Migrations
```bash
python manage.py migrate
```

### 3. Create Superuser
```bash
python manage.py createsuperuser
```

### 4. Start Server
```bash
python manage.py runserver
```

### 5. Access Admin
```
http://localhost:8000/admin
```

## 📁 Project Structure

- `src/config/` - Django settings & configuration
- `src/apps/` - Django applications (features)
- `src/shared/` - Shared utilities & base classes
- `tests/` - Test files
- `manage.py` - Django CLI

## 🔧 Common Commands

### Database
```bash
make migrate              # Run migrations
make makemigrations       # Create migrations
make db-reset             # Reset database
```

### Development
```bash
make runserver           # Start development server
make test                # Run tests
make test-cov            # Run tests with coverage
```

### Code Quality
```bash
make black               # Format code
make flake8              # Check style
make format              # Format + lint
```

### Async Tasks
```bash
make celery              # Run Celery worker
make celery-beat         # Run Celery beat
```

## 📚 Documentation

- **README.md** - Project overview
- **ARCHITECTURE.md** - Architecture design & patterns
- **DEVELOPMENT_GUIDE.md** - Detailed development guide
- **SOLID Principles** - Code organization by SOLID principles
- **Design Patterns** - Used patterns in the project

## 🎯 Key Features

✅ **SOLID Principles** - Scalable, maintainable code
✅ **Design Patterns** - Repository, Service, Factory patterns
✅ **REST API** - Django REST Framework
✅ **Async Tasks** - Celery integration
✅ **Caching** - Redis support
✅ **Testing** - Pytest with fixtures
✅ **Docker** - Docker & Docker Compose configs
✅ **Code Quality** - Black, Flake8 integration

## 🆕 Create New Feature

1. Read `DEVELOPMENT_GUIDE.md`
2. Follow the 11-step feature creation guide
3. Use templates provided in the guide

## 🐛 Troubleshooting

### ImportError
```bash
export PYTHONPATH=/home/ubuntu/Documents/code_base_django:$PYTHONPATH
```

### Database Issues
```bash
python manage.py migrate zero
python manage.py migrate
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## 📞 Support

Refer to documentation files for detailed information and examples.
