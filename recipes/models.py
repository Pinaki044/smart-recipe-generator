from django.db import models

class Recipe(models.Model):
    name = models.CharField(max_length=200)
    ingredients = models.TextField(help_text="List ingredients separated by commas")
    instructions = models.TextField()
    cooking_time = models.IntegerField(help_text="Time in minutes")
    difficulty = models.CharField(max_length=10, choices=[
        ('easy', 'Easy'),
        ('medium', 'Medium'), 
        ('hard', 'Hard')
    ])
    dietary = models.CharField(max_length=50, help_text="e.g., vegetarian, gluten-free")
    
    def __str__(self):
        return self.name
