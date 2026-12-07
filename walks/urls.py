from django.urls import path
from .views import (
    SpotListView,
    SpotDetailView,
    SpotCreateView, 
    SpotUpdateView,
    SpotDeleteView,
)
app_name = 'walks'

urlpatterns = [
    path('', SpotListView.as_view(), name='spot_list'),
    path('spots/new/', SpotCreateView.as_view(), name='spot_create'),
    path('spots/<int:pk>/', SpotDetailView.as_view(), name='spot_detail'),
    path('spots/<int:pk>/edit/', SpotUpdateView.as_view(), name='spot_update'),
    path('spots/<int:pk>/delete/', SpotDeleteView.as_view(), name='spot_delete'),
]