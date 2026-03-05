from firebase_admin import messaging
from .models import SaveNotification

title = "Push Notification"
def send_push_notification(title, body, token):
    message = messaging.Message(
        notification=messaging.Notification(
            title=title,
            body=body,
        ),
        token=token,
    )
    print(message)
    response = messaging.send(message,dry_run=False)
    SaveNotification.objects.create(title=title, message=response)  
    return response

def send_push_notification_to_multiple_users(title, message, tokens):
    message = messaging.MulticastMessage(
        notification=messaging.Notification(
            title=title,
            body=message,
        ),
        tokens=tokens,
    )
    print(message)
    response = messaging.send_each_for_multicast(message, dry_run=False)
    SaveNotification.objects.create(title=title, message=response)  
    return response