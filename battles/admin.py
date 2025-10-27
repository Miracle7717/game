
from django.contrib import admin
from .models import Character, Battle, Level, Result

@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name','alias','power')
    search_fields = ('name','alias')

@admin.register(Battle)
class BattleAdmin(admin.ModelAdmin):
    list_display = ('title','level','date')
    search_fields = ('title',)

@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('name','difficulty')

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('battle','character','points','is_winner')
    list_filter = ('is_winner','battle')
