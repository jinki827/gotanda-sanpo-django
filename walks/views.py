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

    def get_queryset(self):
        queryset = super().get_queryset()                   # 一旦、全データをセット。
        keyword = self.request.GET.get('q', '').strip()     # GETリクエストの'q'の内容を取得
        category = self.request.GET.get('category', '')     # GETリクエストの'category'の内容を取得

        if keyword:     # キーワード検索
            queryset = queryset.filter(name__icontains=keyword)
        if category:    # カテゴリ検索
            queryset = queryset.filter(category=category)

        return queryset


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Spot._meta.get_field('category').choices
        return context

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