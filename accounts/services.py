from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, Role


def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }


def create_user(email, password, role=Role.CANDIDATE, phone=''):
    if User.objects.filter(email=email).exists():
        return None, 'Email already exists'
    user = User.objects.create_user(
        email=email,
        password=password,
        role=role,
        phone=phone
    )
    return user, None


def authenticate_user(email, password, request):
    from django.contrib.auth import authenticate
    return authenticate(request, username=email, password=password)