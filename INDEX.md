"""
INDEX.md - Hướng dẫn dự án Django Backend
"""

# 🎯 Django Backend Project - Index

Một dự án Django backend chuyên nghiệp theo SOLID principles và Design Patterns.

---

## 📚 Quick Navigation

### 🚀 Getting Started
- **[QUICKSTART.md](QUICKSTART.md)** - Start in 3 minutes
  - Environment setup
  - Basic commands
  - Quick testing

### 📖 Main Documentation  
- **[README.md](README.md)** - Project overview
  - Features overview
  - Directory structure
  - SOLID principles
  - Design patterns
  - Development commands

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture
  - Layered architecture
  - Data flow
  - Testing strategy
  - Performance tips

- **[DEVELOPMENT_GUIDE.md](DEVELOPMENT_GUIDE.md)** - Feature development
  - Step-by-step guides
  - Create new features
  - Deployment
  - Troubleshooting

- **[API_VERSIONING_GUIDE.md](API_VERSIONING_GUIDE.md)** - API versioning
  - Versioning strategy
  - Create new versions (V1, V2, V3...)
  - Deprecation strategy
  - Examples

### 📝 Project Summary
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Quick reference
  - Project statistics
  - Key features
  - Learning path
  - Next steps

---

## 🎨 Project Structure

```
code_base_django/
├── manage.py                        # Django CLI
├── requirements.txt                 # Dependencies
├── .env.example                     # Environment template
├── Dockerfile                       # Docker image
├── docker-compose.yml               # Docker Compose
├── Makefile                         # Common commands
├── setup.cfg                        # Code quality config
│
├── src/                             # Application code
│   ├── config/                      # Django settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── api_urls.py
│   │   ├── wsgi.py
│   │   ├── asgi.py
│   │   └── celery.py
│   │
│   ├── apps/                        # Django apps
│   │   └── users/                   # Users app
│   │       ├── models.py
│   │       ├── services.py
│   │       ├── repositories.py
│   │       ├── admin.py
│   │       ├── factories.py
│   │       ├── tests.py
│   │       ├── v1/                  # API v1
│   │       └── v2/                  # API v2
│   │
│   └── shared/                      # Shared utilities
│       ├── models.py                # Base models
│       ├── services.py              # Base service
│       ├── repositories.py          # Base repository
│       ├── serializers.py           # Base serializer
│       ├── pagination.py
│       ├── exceptions/              # Custom exceptions
│       ├── middleware/              # Custom middleware
│       ├── utils/                   # Utils
│       └── versioning/              # Versioning config
│
├── tests/                           # Tests
├── logs/                            # Logs (generated)
│
└── Documentation/
    ├── README.md
    ├── QUICKSTART.md
    ├── ARCHITECTURE.md
    ├── DEVELOPMENT_GUIDE.md
    ├── API_VERSIONING_GUIDE.md
    ├── PROJECT_SUMMARY.md
    └── INDEX.md (this file)
```

---

## ✨ Key Features

✅ **SOLID Architecture** - Scalable and maintainable
✅ **Design Patterns** - Repository, Service, Factory patterns
✅ **API Versioning** - Support v1, v2, v3... simultaneously
✅ **Rest Framework** - Django REST Framework integration
✅ **Testing** - Pytest with factories
✅ **Async** - Celery + Redis
✅ **Caching** - Redis integration
✅ **Docker** - Complete Docker setup
✅ **Code Quality** - Black, Flake8, Type hints
✅ **Documentation** - Comprehensive guides

---

## 🚀 Quick Commands

### Setup
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Development
```bash
make test               # Run tests
make black              # Format code
make flake8             # Check style
make runserver          # Start server
```

### Testing
```bash
pytest                  # Run all tests
pytest --cov=src       # With coverage
pytest -v              # Verbose
```

---

## 📖 How to Use This Project

### For New Developers
1. Read **QUICKSTART.md** (5 min)
2. Read **ARCHITECTURE.md** (30 min)
3. Start coding!

### To Create a New Feature
1. Read **DEVELOPMENT_GUIDE.md** (feature creation section)
2. Follow the 11-step guide
3. Write tests

### To Create a New App
1. Copy the users app structure
2. Rename to your app name
3. Follow the v1, v2 pattern for versioning

### To Add a New API Version
1. Read **API_VERSIONING_GUIDE.md**
2. Create v3 folder
3. Copy from v2 and customize

---

## 🎯 Principles

### SOLID
- **S**ingle Responsibility - Each class has one job
- **O**pen/Closed - Open for extension, closed for modification
- **L**iskov Substitution - Subclasses can replace base classes
- **I**nterface Segregation - Many small interfaces
- **D**ependency Inversion - Depend on abstractions, not implementations

### Layered Architecture
```
ViewSet (HTTP) → Serializer (Validation) → Service (Logic) 
  → Repository (Data) → Model (Structure) → Database
```

---

## 📊 Tech Stack

- **Framework**: Django 4.2
- **API**: Django REST Framework 3.14
- **Database**: PostgreSQL
- **Cache**: Redis
- **Async**: Celery
- **Testing**: Pytest
- **Quality**: Black, Flake8

---

## 📚 Documentation Guide

| Document | Purpose | Read Time |
|----------|---------|-----------|
| QUICKSTART.md | 3-minute start | 5 min |
| README.md | Project overview | 15 min |
| ARCHITECTURE.md | Architecture design | 30 min |
| DEVELOPMENT_GUIDE.md | Feature development | 1 hour |
| API_VERSIONING_GUIDE.md | API versioning | 1 hour |
| PROJECT_SUMMARY.md | Quick reference | 5 min |

**Total**: ~2 hours to master the codebase

---

## 🔄 Common Tasks

### Start Development
```bash
source .venv/bin/activate
python manage.py runserver
# Visit http://localhost:8000/api/v1/users/
```

### Run Tests
```bash
pytest src/apps/users/
pytest --cov=src
```

### Format Code
```bash
black src/
flake8 src/
```

### Add New App
1. Create app structure
2. Create models, services, repositories
3. Create v1 serializers & views
4. Update api_urls.py

### Add New API Version
1. Create v3 folder
2. Copy from v2
3. Customize and enhance
4. Update api_urls.py

---

## 🎓 Learning Path

**Step 1**: QUICKSTART.md (5 min)
→ Understand project setup

**Step 2**: ARCHITECTURE.md (30 min)
→ Understand architecture

**Step 3**: DEVELOPMENT_GUIDE.md (1 hour)
→ Learn feature development

**Step 4**: API_VERSIONING_GUIDE.md (1 hour)
→ Learn versioning

**Step 5**: Start Coding!
→ Create your first feature

---

## 🚀 Next Steps

1. **Setup** - Follow QUICKSTART.md
2. **Read** - Read ARCHITECTURE.md
3. **Develop** - Use DEVELOPMENT_GUIDE.md
4. **Version** - Use API_VERSIONING_GUIDE.md
5. **Deploy** - Read README.md deployment section

---

## 💡 Tips

### Use Base Classes
```python
# Inherit from base classes for consistency
class MyService(Service):
    def __init__(self):
        self.repository = MyRepository()
```

### Follow Patterns
```python
# ViewSet → Serializer → Service → Repository → Model
# Respect layer boundaries
```

### Write Tests
```python
# Test services, not views
# Use factories for test data
# Mock repositories for unit tests
```

### Keep it DRY
```python
# Use shared base classes
# Don't repeat patterns
# Share common logic
```

---

## 📞 Resources

- [Django Docs](https://docs.djangoproject.com/)
- [DRF Docs](https://www.django-rest-framework.org/)
- [SOLID Principles](https://en.wikipedia.org/wiki/SOLID)
- [Design Patterns](https://refactoring.guru/design-patterns)

---

## ✅ Checklist

Before deploying to production:
- [ ] Set DEBUG=False
- [ ] Change SECRET_KEY
- [ ] Configure ALLOWED_HOSTS
- [ ] Use PostgreSQL (not SQLite)
- [ ] Setup Redis
- [ ] Configure email
- [ ] Run collectstatic
- [ ] Run migrations
- [ ] Setup logging
- [ ] Setup monitoring

---

## 📝 Status

**Project**: ✅ Ready for development
**Documentation**: ✅ Complete
**Examples**: ✅ Users app provided
**Testing**: ✅ Pytest configured
**Docker**: ✅ Ready

---

## 🎉 Summary

This is a **production-ready** Django backend project with:
- ✅ Professional architecture
- ✅ SOLID principles
- ✅ Design patterns
- ✅ API versioning
- ✅ Comprehensive documentation
- ✅ Ready to scale

**Happy coding!** 🚀

---

**Last Updated**: March 26, 2026
