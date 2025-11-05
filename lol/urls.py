from django.urls import path
from . import views

urlpatterns = [
    path('calc/<str:operation>/<int:a>/<int:b>', views.calculator, name='calculator'),
]