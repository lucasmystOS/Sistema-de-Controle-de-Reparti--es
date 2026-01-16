from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

from core.views import home, almoxarifado
from accounts.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('almoxarifado/', almoxarifado, name='almoxarifado'),
    path('scanner/', views.scanner_view, name='scanner'),

    # Accounts URLs
    path('login/', views.LoginPage, name='login'),
]

urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)