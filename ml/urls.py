from django.urls import path
from . import views

urlpatterns = [
    path("api/predict/iris/", views.IrisPredictAPIView.as_view()),
    path("iris/", views.iris_page), 
]