
from django.db import models
from django.urls import reverse

class Level(models.Model):
    name = models.CharField(max_length=100)
    difficulty = models.IntegerField(default=1)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} (diff {self.difficulty})"

class Character(models.Model):
    name = models.CharField(max_length=100)
    alias = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    power = models.IntegerField(default=50)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return self.name

class Battle(models.Model):
    title = models.CharField(max_length=150)
    level = models.ForeignKey(Level, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField(blank=True)
    date = models.DateField(null=True, blank=True)
    participants = models.ManyToManyField(Character, through='Result', related_name='battles')

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('battles:battle_detail', args=[self.pk])

class Result(models.Model):
    battle = models.ForeignKey(Battle, on_delete=models.CASCADE)
    character = models.ForeignKey(Character, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)
    is_winner = models.BooleanField(default=False)
    note = models.TextField(blank=True)

    class Meta:
        unique_together = ('battle', 'character')

    def __str__(self):
        return f"{self.character} in {self.battle} — {self.points} pts"
