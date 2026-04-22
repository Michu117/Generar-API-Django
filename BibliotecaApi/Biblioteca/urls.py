from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TareaViewSet, cats_page, get_cats

router = DefaultRouter()
router.register(r'tareas', TareaViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('cats/', get_cats),
    path('cats/view/', cats_page),
]