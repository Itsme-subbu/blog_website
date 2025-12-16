from django.urls import path
from . import views

urlpatterns = [
    path('<int:category_id>/',views.path_by_category, name='path_by_category'),
]