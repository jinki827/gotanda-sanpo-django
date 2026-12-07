from django.urls import path
from .views import SpotListView, SpotCreateView

app_name = 'walks'

urlpatterns = [
    path('', SpotListView.as_view(), name='spot_list'),
    path('spots/new/', SpotCreateView.as_view(), name='spot_create'),
]