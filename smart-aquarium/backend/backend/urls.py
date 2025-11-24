from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from sensors.views import SensorViewSet, dummy_sensors, get_sensor_data
from dashboard_views import dashboard_view
from accounts.views import login_view, register_view, logout_view

router = routers.DefaultRouter()
router.register(r'sensors', SensorViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/dummy-sensors/', dummy_sensors),
    path('api/sensor-data/', get_sensor_data),
    path('', dashboard_view, name='dashboard'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
]
