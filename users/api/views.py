from rest_framework.viewsets import ModelViewSet
from users.models import User, Aprendiz
from rest_framework.permissions import IsAdminUser, IsAuthenticated, AllowAny
from users.api.serializers import UserSerializer, AprendizSerializer
from django.contrib.auth.hashers import make_password
from rest_framework.views import APIView
from rest_framework.response import Response


class UserApiViewSet(ModelViewSet):
    permission_classes = [IsAdminUser]  # Define los permisos del crud
    serializer_class = UserSerializer   # Manipulación de datos como lo quiero yo
    queryset = User.objects.all()

    def create(self, request, *args, **kwargs):
        request.data['password'] = make_password(request.data['password'])
        return super().create(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        if 'password' in request.data:
            request.data['password'] = make_password(request.data['password'])

        return super().partial_update(request, *args, **kwargs)


class UserView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class AprendizApiViewSet(ModelViewSet):
    permission_classes = [AllowAny]
    serializer_class = AprendizSerializer
    queryset = Aprendiz.objects.all()