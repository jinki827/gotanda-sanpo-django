from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Spot

class SpotListView(LoginRequiredMixin, ListView):
    model = Spot
    template_name = 'walks/spot_list.html'
    context_object_name = 'spots'

    # 表示するリストにフィルターをかける。
    def get_queryset(self):
        user = self.request.user
        # 1. admin (スタッフ・スーパーユーザー)は全件、それ以外は自分のスポットだけ
        if user.is_staff or user.is_superuser:
            queryset = Spot.objects.all()                   # 全データをセット。
        else:
            queryset = Spot.objects.filter(user=user)       # ログインユーザーの投稿を表示
        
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

class SpotDetailView(LoginRequiredMixin, DetailView):
    model = Spot
    template_name = 'walks/spot_detail.html'
    context_object_name = 'spot'

    # 自分の投稿したもののみ。adminはすべて
    def get_queryset(self):
        user = self.request.user
        if user.is_staff or user.is_superuser:
            return Spot.objects.all()
        return Spot.objects.filter(user=user)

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

    # BDに追加するときに、userを登録する。
    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.is_user = True
        return super().form_valid(form)

class SpotUpdateView(LoginRequiredMixin, UpdateView):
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


    # 自分の投稿したものだけ
    def get_queryset(self):
        return Spot.objects.filter(user=self.request.user)

class SpotDeleteView(LoginRequiredMixin, DeleteView):
    model = Spot
    template_name = 'walks/spot_confirm_delete.html'
    context_object_name = 'spot'
    success_url = reverse_lazy('walks:spot_list')

    # 自分の投稿したものだけ
    def get_queryset(self):
        return Spot.objects.filter(user=self.request.user)