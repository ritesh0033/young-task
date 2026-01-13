from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AddressViewSet, OrganizationViewSet

router = DefaultRouter()
router.register(r'addresses', AddressViewSet)
router.register(r'organizations', OrganizationViewSet)

urlpatterns = [
    path('api/v1/', include(router.urls)),
]
