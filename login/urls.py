from django.contrib import admin
from django.urls import path
from register import views  # Correctly importing views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),  # Ensure 'name' parameter is set correctly
    path('home/', views.home, name='home'),
    path('logout/', views.logout, name='logout'),
]
