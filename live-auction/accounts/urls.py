
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import UserRegistrationView, CurrentUserView


urlpatterns = [
    path(
        'register/',
        UserRegistrationView.as_view(),
        name='register'
    ),
    path('login/', TokenObtainPairView.as_view()),

    path('token/refresh/', TokenRefreshView.as_view()),
    path('my-profile/', CurrentUserView.as_view(), name='my-profile'),
]
