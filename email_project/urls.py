from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('send-email/', include('email_app.urls')),  # Keep this if you want send-email URL separate
    path('', RedirectView.as_view(url='/send-email/')),  # Redirect root to send-email
]
