from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import UserApiViewSet, UserView, AprendizApiViewSet


router_user = DefaultRouter()
router_user.register(
    prefix='users', viewset=UserApiViewSet, basename="users"
)

router_user.register(
    prefix='aprendices', viewset=AprendizApiViewSet, basename="aprendices"
)


urlpatterns = [
    path('auth/me', UserView.as_view())
]