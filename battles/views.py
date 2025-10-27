
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Character, Battle, Level, Result
from .forms import CharacterForm, BattleForm, LevelForm, ResultForm

# Characters
class CharacterListView(ListView):
    model = Character
    paginate_by = 12
    template_name = 'battles/character_list.html'

class CharacterDetailView(DetailView):
    model = Character
    template_name = 'battles/character_detail.html'

class CharacterCreateView(CreateView):
    model = Character
    form_class = CharacterForm
    template_name = 'battles/character_form.html'

class CharacterUpdateView(UpdateView):
    model = Character
    form_class = CharacterForm
    template_name = 'battles/character_form.html'

class CharacterDeleteView(DeleteView):
    model = Character
    success_url = reverse_lazy('battles:character_list')
    template_name = 'battles/character_confirm_delete.html'

# Battles
class BattleListView(ListView):
    model = Battle
    paginate_by = 10
    template_name = 'battles/battle_list.html'

class BattleDetailView(DetailView):
    model = Battle
    template_name = 'battles/battle_detail.html'

class BattleCreateView(CreateView):
    model = Battle
    form_class = BattleForm
    template_name = 'battles/battle_form.html'

class BattleUpdateView(UpdateView):
    model = Battle
    form_class = BattleForm
    template_name = 'battles/battle_form.html'

class BattleDeleteView(DeleteView):
    model = Battle
    success_url = reverse_lazy('battles:battle_list')
    template_name = 'battles/battle_confirm_delete.html'

# Results & Levels
class ResultListView(ListView):
    model = Result
    template_name = 'battles/result_list.html'

class ResultCreateView(CreateView):
    model = Result
    form_class = ResultForm
    template_name = 'battles/result_form.html'
    success_url = reverse_lazy('battles:result_list')

class ResultUpdateView(UpdateView):
    model = Result
    form_class = ResultForm
    template_name = 'battles/result_form.html'
    success_url = reverse_lazy('battles:result_list')

class LevelListView(ListView):
    model = Level
    template_name = 'battles/level_list.html'

class LevelCreateView(CreateView):
    model = Level
    form_class = LevelForm
    template_name = 'battles/level_form.html'
    success_url = reverse_lazy('battles:level_list')

class LevelUpdateView(UpdateView):
    model = Level
    form_class = LevelForm
    template_name = 'battles/level_form.html'
    success_url = reverse_lazy('battles:level_list')
