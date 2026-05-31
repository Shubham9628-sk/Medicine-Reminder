from apscheduler.schedulers.background import BackgroundScheduler
from django.core.mail import send_mail
from twilio.rest import Client
from django.conf import settings
from datetime import datetime
from .models import Medicine, Profile


def send_automatic_reminders():

    current_time = datetime.now().strftime("%H:%M")

    medicines = Medicine.objects.all()

    for medicine in medicines:

        # Timing empty ho to skip
        if medicine.timing is None:
            continue

        medicine_time = medicine.timing.strftime("%H:%M")
        
        print("Current Time:", current_time)
        print("Medicine Time:", medicine_time)
        
        if medicine_time == current_time:

            print(f"Sending reminder for: {medicine.medicine_name}")

            # ======================
            # EMAIL REMINDER
            # ======================

            try:
                if medicine.user.email:

                    send_mail(
                        "Medicine Reminder",
                        f"""
⏰ Time to take your medicine

Medicine: {medicine.medicine_name}
Dosage: {medicine.dosage}
Time: {medicine.timing}
                        """,
                        settings.EMAIL_HOST_USER,
                        [medicine.user.email],
                        fail_silently=False
                    )

                    print(
                        f"Email sent to: {medicine.user.email}"
                    )

            except Exception as e:
                print("Email Error:", e)

            # ======================
            # WHATSAPP REMINDER
            # ======================

            try:

                profile = Profile.objects.get(
                    user=medicine.user
                )

                if profile.phone_number:

                    phone = profile.phone_number.strip()

                    # Automatically add +91
                    if not phone.startswith("+91"):
                        phone = "+91" + phone

                    print(
                        f"Sending WhatsApp to: {phone}"
                    )

                    client = Client(
                        settings.TWILIO_ACCOUNT_SID,
                        settings.TWILIO_AUTH_TOKEN
                    )

                    message = client.messages.create(
                        body=f"""
⏰ Medicine Reminder

Medicine: {medicine.medicine_name}
Dosage: {medicine.dosage}
Time: {medicine.timing}
                        """,
                        from_='whatsapp:+14155238886',
                        to=f'whatsapp:{phone}'
                    )

                    print(
                        f"WhatsApp Sent Successfully: {message.sid}"
                    )

            except Exception as e:
                print("WhatsApp Error:", e)


def start():

    scheduler = BackgroundScheduler()

    scheduler.add_job(
        send_automatic_reminders,
        trigger='interval',
        minutes=1
    )

    scheduler.start()

    print("Scheduler Started Successfully...")