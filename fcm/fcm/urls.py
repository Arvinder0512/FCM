"""
URL configuration for fcm project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from push import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', views.home, name='home'),
    path('firebase-messaging-sw.js', views.firebase_messaging_sw, name='firebase-messaging-sw.js'),
    path('api/save-token/', views.SaveToken.as_view(), name='save_token'),
    path('send-notification/', views.NotifyUser, name='send_notification'),
    path('api/receive-notification/', views.RecieveNotificationView.as_view(), name='receive_notification'),
    path('send-notification-to-multiple-users/', views.SendNotificationToMultipleUsers, name='send_notification_to_multiple_users'),
    path('save-device/', views.SaveDeviceToken.as_view(), name='save_device'),
    ]
