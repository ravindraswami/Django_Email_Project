from django.core.mail import send_mail
from django.http import HttpResponse

def send_test_email(request):
    send_mail(
        'Test Email from Django',
        'Hello! This is a test email sent from Django.',
        'ravindra.coe@gmail.com',
        ['softtechsolutionstraining@gmail.com'],
        fail_silently=False,
    )
    return HttpResponse("Email sent successfully!")
