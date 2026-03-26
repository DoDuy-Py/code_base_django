"""
API VERSIONING GUIDE.md - Hướng dẫn Versioning API
"""

# API Versioning Guide

## Tổng quan

Dự án này sử dụng **URL Path Versioning** để support nhiều API versions cùng lúc. Điều này cho phép bạn:

- ✅ Maintain nhiều API versions
- ✅ Deprecate features từ từ
- ✅ Không break client code khi update
- ✅ Migrate clients từ v1 → v2 → v3...

## Cấu trúc URL

```
/api/v1/users/              - Users API v1
/api/v2/users/              - Users API v2
/api/v3/users/              - Users API v3 (khi được tạo)
```

## Folder Structure

```
src/apps/users/
├── models.py              # Shared model (dùng chung)
├── services.py            # Shared business logic
├── repositories.py        # Shared data access
├── admin.py               # Admin config (shared)
├── tests.py               # Shared tests
├── v1/                    # API Version 1
│   ├── __init__.py
│   ├── serializers.py     # V1 serializers
│   ├── views.py           # V1 viewsets
│   └── urls.py            # V1 URLs
├── v2/                    # API Version 2
│   ├── __init__.py
│   ├── serializers.py     # V2 serializers
│   ├── views.py           # V2 viewsets
│   └── urls.py            # V2 URLs
└── v3/                    # API Version 3 (future)
    ├── __init__.py
    ├── serializers.py
    ├── views.py
    └── urls.py
```

## Ví dụ: V1 vs V2

### V1 - Cơ bản

```python
# src/apps/users/v1/serializers.py
class UserSerializerV1(BaseSerializer):
    """User serializer V1 - Basic info."""
    
    class Meta(BaseSerializer.Meta):
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'is_active']
```

**Response V1:**
```json
GET /api/v1/users/123/

{
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "is_active": true
}
```

### V2 - Nâng cấp

```python
# src/apps/users/v2/serializers.py
class UserSerializerV2(BaseSerializer):
    """User serializer V2 - Enhanced with additional info."""
    
    profile_complete = serializers.SerializerMethodField()
    
    class Meta(BaseSerializer.Meta):
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'is_active',
                  'last_login', 'date_joined', 'profile_complete']
```

**Response V2:**
```json
GET /api/v2/users/123/

{
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "is_active": true,
    "last_login": "2026-03-26T10:30:00Z",
    "date_joined": "2026-01-15T08:00:00Z",
    "profile_complete": true
}
```

## Các loại thay đổi API

### 1. **Backward Compatible** (Không cần version mới)

✅ Thêm field tùy chọn vào response
✅ Thêm optional parameter
✅ Thêm endpoint mới

```python
# OK - Thêm field mới vào response
class UserSerializerV1(BaseSerializer):
    new_field = serializers.CharField()  # OK
```

### 2. **Breaking Changes** (Cần version mới)

❌ Xóa field từ response
❌ Thay đổi field name hoặc type
❌ Thay đổi URL structure
❌ Thay đổi error format

```python
# NOT OK - Xóa field từ V1 vào V2
# V1 có: email, first_name, last_name
# V2 không có: email (BREAKING!)

# SOLUTION: Tạo V2 và deprecate V1
```

## Step-by-step: Tạo API Version Mới

### Bước 1: Tạo thư mục V3

```bash
mkdir -p src/apps/users/v3
touch src/apps/users/v3/__init__.py
touch src/apps/users/v3/serializers.py
touch src/apps/users/v3/views.py
touch src/apps/users/v3/urls.py
```

### Bước 2: Copy từ V2 và modify

```python
# src/apps/users/v3/serializers.py
from src.apps.users.v2.serializers import UserSerializerV2

class UserSerializerV3(UserSerializerV2):
    """User serializer V3 - Next generation."""
    
    # Thêm new fields
    preferences = serializers.SerializerMethodField()
    stats = serializers.SerializerMethodField()
    
    class Meta(UserSerializerV2.Meta):
        fields = UserSerializerV2.Meta.fields + ['preferences', 'stats']
    
    def get_preferences(self, obj):
        return {'theme': 'dark', 'language': 'en'}
    
    def get_stats(self, obj):
        return {'total_login': 42, 'last_action': '2026-03-26T10:30:00Z'}
```

### Bước 3: Tạo ViewSet V3

```python
# src/apps/users/v3/views.py
from src.apps.users.v2.views import UserViewSetV2
from src.apps.users.v3.serializers import UserSerializerV3

class UserViewSetV3(UserViewSetV2):
    """ViewSet for user management - V3."""
    
    serializer_class = UserSerializerV3
    
    # Thêm new actions nếu cần
    @action(detail=True, methods=['get'])
    def statistics(self, request, pk=None):
        """Get user statistics."""
        user = self.get_object()
        return Response({
            'total_logins': 42,
            'account_age_days': 70
        })
```

### Bước 4: Tạo URLs V3

```python
# src/apps/users/v3/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from src.apps.users.v3.views import UserViewSetV3

router = DefaultRouter()
router.register(r'', UserViewSetV3, basename='user-v3')

urlpatterns = [
    path('', include(router.urls)),
]
```

### Bước 5: Update API URLs

```python
# src/config/api_urls.py
from django.urls import path, include

v3_patterns = [
    path('users/', include('src.apps.users.v3.urls')),
]

urlpatterns = [
    path('v1/', include(v1_patterns)),
    path('v2/', include(v2_patterns)),
    path('v3/', include(v3_patterns)),  # NEW
]
```

### Bước 6: Test

```bash
# Test V1
curl http://localhost:8000/api/v1/users/

# Test V2
curl http://localhost:8000/api/v2/users/

# Test V3
curl http://localhost:8000/api/v3/users/
```

## Deprecation Strategy

### 1. Thêm Header Warning

```python
# src/apps/users/v1/views.py
from rest_framework.response import Response

class UserViewSetV1(viewsets.ModelViewSet):
    def finalize_response(self, request, response, *args, **kwargs):
        response['Deprecation'] = 'true'
        response['Sunset'] = 'Sun, 26 Mar 2027 00:00:00 GMT'
        response['Link'] = '</api/v2/users/>; rel="successor-version"'
        return super().finalize_response(request, response, *args, **kwargs)
```

### 2. Thêm Deprecation Notice

```python
# src/apps/users/v1/views.py
class UserViewSetV1(viewsets.ModelViewSet):
    def list(self, request, *args, **kwargs):
        response = super().list(request, *args, **kwargs)
        response.data = {
            'warning': 'API v1 is deprecated. Please use /api/v2/ instead.',
            'sunset_date': '2027-03-26',
            'data': response.data
        }
        return response
```

### 3. Logging Deprecated API Usage

```python
# src/shared/middleware/deprecation.py
import logging

logger = logging.getLogger(__name__)

class DeprecationWarningMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        if '/api/v1/' in request.path:
            logger.warning(f'Deprecated API v1 used: {request.method} {request.path}')
        
        response = self.get_response(request)
        return response
```

## Changelog

### V1 (Initial)
- Basic user CRUD
- User authentication
- Basic user profile

### V2 (Enhancement)
- ✨ Added `profile_complete` field
- ✨ Added `last_login` tracking
- ✨ Better validation (password confirmation)
- ✨ New endpoint: `/profile_completion/`
- 🔒 Enhanced security checks

### V3 (Next Generation)
- ✨ User preferences API
- ✨ User statistics endpoint
- ✨ Advanced filtering
- 🔒 Role-based access control

## Best Practices

### ✅ DO

- Keep versions backward compatible where possible
- Add new fields instead of removing
- Document changes in changelog
- Give clients time to migrate
- Support multiple versions
- Use semantic versioning

### ❌ DON'T

- Remove fields abruptly
- Change field types without notice
- Break existing API contracts
- Support too many old versions (max 2-3)
- Deprecate without warning period

## Testing Multiple Versions

```python
# tests/test_user_api.py
import pytest
from django.test import TestCase

class TestUserAPIVersions(TestCase):
    
    def test_v1_response_format(self, client):
        response = client.get('/api/v1/users/')
        assert 'email' in response.data
        assert 'profile_complete' not in response.data
    
    def test_v2_response_format(self, client):
        response = client.get('/api/v2/users/')
        assert 'email' in response.data
        assert 'profile_complete' in response.data
    
    def test_v1_deprecated_header(self, client):
        response = client.get('/api/v1/users/')
        assert 'Deprecation' in response
        assert response['Deprecation'] == 'true'
```

## API Documentation

### V1 Endpoints
```
GET    /api/v1/users/              - List users
POST   /api/v1/users/              - Create user
GET    /api/v1/users/{id}/         - Get user detail
PUT    /api/v1/users/{id}/         - Update user
DELETE /api/v1/users/{id}/         - Delete user
POST   /api/v1/users/register/     - Register
GET    /api/v1/users/me/           - Current user
```

### V2 Endpoints (V1 + additions)
```
POST   /api/v2/users/register/                 - Register (enhanced)
GET    /api/v2/users/me/                       - Current user (enhanced)
GET    /api/v2/users/{id}/profile_completion/  - Profile status
GET    /api/v2/users/{id}/by_email/            - Get by email
```

### V3 Endpoints (V2 + additions)
```
GET    /api/v3/users/{id}/statistics/    - User stats
POST   /api/v3/users/{id}/preferences/   - Update preferences
```

## Performance Considerations

### Caching by Version

```python
from django.views.decorators.cache import cache_page

class UserViewSetV1(viewsets.ModelViewSet):
    @cache_page(60)  # Cache for 60 seconds
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
```

### Database Optimization

```python
# Use select_related/prefetch_related differently per version
class UserViewSetV1(viewsets.ModelViewSet):
    def get_queryset(self):
        return User.objects.all()

class UserViewSetV2(viewsets.ModelViewSet):
    def get_queryset(self):
        return User.objects.prefetch_related('preferences')
```

## Monitoring

Track API usage by version:

```python
# Prometheus metrics example
from prometheus_client import Counter

api_calls = Counter(
    'api_calls_total',
    'Total API calls',
    ['version', 'endpoint', 'method']
)

# In views
api_calls.labels(version='v1', endpoint='users', method='GET').inc()
```
