from django.contrib import admin
from django.urls import path, include
from users.views import get_users

urlpatterns = [
    path('admin/', admin.site.urls),
    path('press/', include('pressroom.urls')),  # Pressroom app (Part 2)
    path('users/', get_users, name='get_users'),  # Buggy view (Part 1)
]
