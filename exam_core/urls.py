"""
URL configuration for exam_core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from django.conf.urls import include
from user.views import home
from django.conf import settings
from django.conf.urls.static import static
from exam.media_views import protected_media
from .health import live, ready

urlpatterns = [
    path('health/live/', live, name='health-live'),
    path('health/ready/', ready, name='health-ready'),
    path('admin/', admin.site.urls),
    path('api/v1/', include(('diagnosys_api.urls', 'api-v1'), namespace='api-v1')),
    path('user/', include('user.urls')),
    path('company/', include('company.urls')),
    path('patient/', include('patient.urls')),
    path('exam/', include('exam.urls')),
    re_path(r'^media/(?P<path>.*)$', protected_media, name='protected_media'),
    path('', home,name='home'),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

#if settings.DEBUG:
