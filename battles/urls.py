
from django.urls import path
from . import views

app_name = 'battles'

urlpatterns = [
    path('', views.BattleListView.as_view(), name='battle_list'),

    path('characters/', views.CharacterListView.as_view(), name='character_list'),
    path('characters/add/', views.CharacterCreateView.as_view(), name='character_create'),
    path('characters/<int:pk>/', views.CharacterDetailView.as_view(), name='character_detail'),
    path('characters/<int:pk>/edit/', views.CharacterUpdateView.as_view(), name='character_update'),
    path('characters/<int:pk>/delete/', views.CharacterDeleteView.as_view(), name='character_delete'),

    path('battles/', views.BattleListView.as_view(), name='battle_list'),
    path('battles/add/', views.BattleCreateView.as_view(), name='battle_create'),
    path('battles/<int:pk>/', views.BattleDetailView.as_view(), name='battle_detail'),
    path('battles/<int:pk>/edit/', views.BattleUpdateView.as_view(), name='battle_update'),
    path('battles/<int:pk>/delete/', views.BattleDeleteView.as_view(), name='battle_delete'),

    path('results/', views.ResultListView.as_view(), name='result_list'),
    path('results/add/', views.ResultCreateView.as_view(), name='result_create'),
    path('results/<int:pk>/edit/', views.ResultUpdateView.as_view(), name='result_update'),

    path('levels/', views.LevelListView.as_view(), name='level_list'),
    path('levels/add/', views.LevelCreateView.as_view(), name='level_create'),
    path('levels/<int:pk>/edit/', views.LevelUpdateView.as_view(), name='level_update'),
]
