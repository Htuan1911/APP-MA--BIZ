from rest_framework.routers import DefaultRouter
from .views import ContactViewSet
from .views import ContactPersonViewSet
from .views import ActivityViewSet

router = DefaultRouter()

router.register(
    r'contacts',
    ContactViewSet,
    basename='contacts'
)

router.register(
    r'contact-persons',
    ContactPersonViewSet,
    basename='contact-persons'
)

router.register(
    r'activities',
    ActivityViewSet,
    basename='activities'
)
urlpatterns = router.urls