from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from main.views import login_view, logout_view, reg_view, home

urlpatterns = [
    path('admin/', admin.site.urls),
    path("register/", reg_view, name='reg'),
    path("login/", login_view, name='login'),
    path("logout/", logout_view, name='logout'),
    path("", home, name='home'),
]  

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
