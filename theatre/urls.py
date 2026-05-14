from django.urls import path, include
from rest_framework.routers import DefaultRouter
from theatre.views import (
    PlayViewSet,
    PerformanceViewSet,
    ReservationViewSet,
)


router = DefaultRouter()

router.register("plays", PlayViewSet, basename="play")
router.register("performances", PerformanceViewSet, basename="performance")
router.register("reservations", ReservationViewSet, basename="reservation")

urlpatterns = [
    path("", include(router.urls)),
]

app_name = "theatre"
