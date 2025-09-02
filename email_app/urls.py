from django.urls import path
from .views import send_test_email

urlpatterns = [
    path('', send_test_email, name='home'),  # root path mapped to send_test_email
    path('send-email/', send_test_email, name='send_email'),
]
#Django_Email_Project
#git remote add origin https://github.com/Django_Email_Project/django-email-app.git
#git config --global user.name "ravindraswami"
#git config --global user.email "ravindra.coe@gmail.com"