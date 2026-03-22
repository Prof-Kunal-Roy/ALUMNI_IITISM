from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # API Routes
    path('api/users/', include('apps.users.urls')),
    path('api/mentorship/', include('apps.mentorship.urls')),
    path('api/messages/', include('apps.messages.urls')),
    
    # Health check
    path('api/health/', lambda request: __import__('django.http').http.JsonResponse({'status': 'ok'})),
    
    # Frontend fallback
    path('', TemplateView.as_view(template_name='index.html')),
]
