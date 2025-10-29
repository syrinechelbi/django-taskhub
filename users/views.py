from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken

from .serializers import UserSerializer, RegisterSerializer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """
    POST /api/users/register/
    Inscription d'un nouvel utilisateur
    """

    queryset = User.objects.all()
    serializer_class = RegisterSerializer


class LoginView(ObtainAuthToken):
    """
    POST /api/users/login/
    Authentification (retourne un token)
    """

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        token = Token.objects.get(key=response.data["token"])
        return Response({"token": token.key, "user_id": token.user_id})


class UserDetailView(generics.RetrieveAPIView):
    """
    GET /api/users/me/
    Retourne les infos de l'utilisateur connecté
    """

    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user
