from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Spot

class SpotListView(ListView):
    model = Spot
    template_name = 'walks/spot_list.html'
    context_object_name = 'spots'

class SpotDetailView(DetailView):
    model = Spot
    template_name = 'walks/spot_detail.html'
    context_object_name = 'spot'
class SpotCreateView(CreateView):
    model = Spot
    template_name = 'walks/spot_form.html'
    fields = [
        'name',
        'category',
        'walk_minutes',
        'stay_minutes',
        'summary',
        'spot_image',
        'map_query',
    ]
    success_url = reverse_lazy('walks:spot_list')

class SpotUpdateView(UpdateView):
    model = Spot
    template_name = 'walks/spot_form.html'
    fields = [
        'name',
        'category',
        'walk_minutes',
        'stay_minutes',
        'summary',
        'spot_image',
        'map_query',
    ]
    success_url = reverse_lazy('walks:spot_list')

class SpotDeleteView(DeleteView):
    model = Spot
    template_name = 'walks/spot_confirm_delete.html'
    context_object_name = 'spot'
    success_url = reverse_lazy('walks:spot_list')