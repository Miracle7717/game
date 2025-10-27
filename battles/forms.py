
from django import forms
from .models import Character, Battle, Level, Result

class CharacterForm(forms.ModelForm):
    class Meta:
        model = Character
        fields = ['name','alias','bio','power','avatar']
        widgets = {
            'bio': forms.Textarea(attrs={'rows':3}),
        }

class BattleForm(forms.ModelForm):
    class Meta:
        model = Battle
        fields = ['title','level','description','date']

class LevelForm(forms.ModelForm):
    class Meta:
        model = Level
        fields = ['name','difficulty','description']

class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = ['battle','character','points','is_winner','note']
