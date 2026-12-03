from urllib.parse import quote
from django.conf import settings
from django.db import models

# =============================
# スポット テーブル
# =============================
class Spot(models.Model):
    # カテゴリの選択肢
    class Category(models.TextChoices):
        HISTORY = 'history', '歴史・遺跡'
        WATERSIDE = 'waterside', '橋・水辺'
        SHRINE = 'shrine', '神社・寺'
        STATION = 'station', '駅・交通'
        CHILL = 'chill', 'チル・眺め'
        SHOP = 'shop', 'お店'
        ALLEYWAY = 'alleyway', '路地・町並み'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='spots',
        verbose_name='作成ユーザー',
    )
    name = models.CharField('スポット名', max_length=100)
    summary = models.TextField('歴史や豆知識の解説')
    category = models.CharField('カテゴリ', max_length=20, choices=Category.choices, default=Category.CHILL,)
    walk_minutes = models.PositiveIntegerField('五反田駅からの徒歩分数', default=5)
    stay_minutes = models.PositiveIntegerField('滞在目安時間(分)', default=10)
    spot_image = models.ImageField('スポット写真', upload_to='spots/', null=True, blank=True, )
    map_query = models.CharField('Googleマップ検索ワード', max_length=255, help_text='例：袖ヶ崎神社 五反田（空欄の場合はスポット名で検索します）', blank=True,)
    is_user = models.BooleanField('ユーザーが作成したスポット', default=False)
    created_at = models.DateTimeField('作成日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        verbose_name = 'スポット'
        verbose_name_plural = 'スポット一覧'
        ordering = ['walk_minutse', '-created_at']

    def __str__(self):
        return self.name

    # googleMapのリンク生成して, map_query に投げる
    @property
    def google_maps_url(self):
        query = self.map_query or f'{self.name} 五反田'
        return f'https://www.google.com/maps/search/?api=1&query={quote(query)}'

