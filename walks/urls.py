from django.urls import path
from .views import SpotListView, SpotDetailView, SpotCreateView

app_name = 'walks'

urlpatterns = [
    path('', SpotListView.as_view(), name='spot_list'),
    path('spots/new/', SpotCreateView.as_view(), name='spot_create'),
    path('spots/<int:pk>/', SpotDetailView.as_view(), name='spot_detail'),

]