import os
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver


# twilio


@receiver(post_save,sender=User)

def send_notification(sender,instance,created,**kwargs):

    if created:
        send_mail("User Registration Confirmation",
                  "Thank you for Creating User Account",
                  "swetha1ksajeev@gmail.com",
                  [instance.email],fail_silently=False)

        # Download the helper library from https://www.twilio.com/docs/python/install

        from twilio.rest import Client

        # Find your Account SID and Auth Token at twilio.com/console
        # and set the environment variables. See http://twil.io/secure


        from dotenv import load_dotenv
        load_dotenv()
        import os

        account_sid=os.getenv('account_sid')
        auth_token=os.getenv('auth_token')

        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+919895355383",
            from_="+17372508034",
            body="sms_appointment_reminders",
        )

        print(message.sid)