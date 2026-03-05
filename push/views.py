from django.shortcuts import render
import os
from django.http import HttpResponse, HttpResponseNotFound
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from firebase_admin import messaging
from httpcore import request
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from .models import FCMToken, SaveNotification, RecieveNotification, Device
from django.contrib.auth.decorators import login_required
from .firebase_service import send_push_notification, send_push_notification_to_multiple_users
from rest_framework.decorators import api_view, permission_classes



#@login_required
def home(request):
    return render(request, 'index.html')


def firebase_messaging_sw(request):
    sw_path = os.path.join(os.path.dirname(__file__), 'static/firebase-messaging-sw.js')
    try:
        with open(sw_path, 'rb') as sw_file:
            content = sw_file.read()
        response = HttpResponse(content, content_type='application/javascript')
        response["Service-Worker-Allowed"] = "/"
        return response
    except FileNotFoundError:
        return HttpResponseNotFound("Service worker file not found.", status=404)


class SaveToken(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        token = request.data.get('token')
        if token:
            FCMToken.objects.update_or_create(
                user=request.user,
                defaults={'token': token}
            )
            return Response({'status': 'Token saved successfully'}, status=200)
        return Response({'error': 'Token is required'}, status=400)
            
def NotifyUser(request):
    fcm_token = FCMToken.objects.filter(user=request.user).first()
    if not fcm_token:
        return HttpResponse("No FCM token found for this user.", status=404)
    print(fcm_token.token)
    title = "Hello"
    message = "This is a test notification"
    response = send_push_notification(title, message, fcm_token.token)
    print(response)
    return HttpResponse("Notification sent successfully")


def SendNotificationToMultipleUsers(request):
    tokens = Device.objects.filter(type='web').values_list('token', flat=True)
    if not tokens:
        return HttpResponse("No tokens found for web devices.", status=404) 
    print(tokens)
    title = "Hello Everyone"
    message = "This is a test notification for all web users"   
    Response = send_push_notification_to_multiple_users(title, message, list(tokens))
    print(Response)   
    return HttpResponse("Notification sent to multiple users successfully")


class SaveDeviceToken(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        token = request.data.get('token')
        device_type = request.data.get('type', 'web')  # Default to 'web' if not provided
        if token:
            Device.objects.update_or_create(
                token=token,
                defaults={'type': device_type}
            )
            return Response({"status": "Device token saved successfully"})
        return Response({"error": "Token is required"}, status=400)


@method_decorator(csrf_exempt, name='dispatch')
class RecieveNotificationView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        title = request.data.get('title', '') 
        body = request.data.get('body', '')
        token = request.data.get('token', '')
        if not title:
            return Response({'error': 'title is required'}, status=400)
        RecieveNotification.objects.create(
            title=title,
            message=body,
            token=token,
        )
        return Response({'status': 'Notification saved'}, status=201)