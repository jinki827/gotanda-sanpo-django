from django.urls import reverse_lazy
from django.db.models import Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    ListView,       # 一覧画面
    DetailView,     # 詳細画面
    CreateView,     # 新規作成画面
    UpdateView,     # 更新画面
    DeleteView,     # 削除画面
)
from .models import Spot

class SpotListView(ListView):
    model = Spot
    template_name = 'walks/spot_list.html'
    context_object_name = 'spots'

    # 表示するリストにフィルターをかける。
    def get_queryset(self):
        # 0. リクエストユーザーの取得
        user = self.request.user

        # 1. 閲覧権限の絞り込み
        if user.is_authenticated: # ログイン中：公式スポット（is_user=False）または 自分の投稿
            queryset = Spot.objects.filter(Q(is_user=False) | Q(user=user))

        else:                     # ゲスト（未ログイン）：公式スポットのみ
            queryset = Spot.objects.filter(is_user=False)
        

        # 2. 検索による絞り込み
        keyword = self.request.GET.get('q', '').strip()     # GETリクエストの'q'の内容を取得
        category = self.request.GET.get('category', '')     # GETリクエストの'category'の内容を取得

        if keyword:     # キーワード検索
            queryset = queryset.filter(name__icontains=keyword)
        if category:    # カテゴリ検索
            queryset = queryset.filter(category=category)

        # 表示を返す。
        return queryset


    # 検索フォームのプルダウン用「カテゴリ一覧」をテンプレートに渡すための関数
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Spot._meta.get_field('category').choices
        return context

class SpotDetailView(DetailView):
    model = Spot
    template_name = 'walks/spot_detail.html'
    context_object_name = 'spot'

    # 表示するリストにフィルターをかける。
    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:                   # ログイン中：自分の投稿と公式のスポット。
            return Spot.objects.filter(Q(is_user=False) | Q(user=user))
        return Spot.objects.filter(is_user=False)   # ゲスト(未ログイン):公式のスポットのみ
        

class SpotCreateView(LoginRequiredMixin, CreateView):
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
    # 登録すると -> 一覧画面へ
    success_url = reverse_lazy('walks:spot_list')

    # 入力内容が成功したときに、userを追加でBDに登録する。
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
    # リプレイス -> 一覧画面へ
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