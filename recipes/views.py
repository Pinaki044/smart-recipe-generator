from django.shortcuts import render
from .models import Recipe

def recipe_search(request):
    recipes = Recipe.objects.all()
    ingredient_query = request.GET.get('ingredients', '')
    dietary_filter = request.GET.get('dietary', '')
    
    # Filter by ingredients
    if ingredient_query:
        search_terms = [term.strip().lower() for term in ingredient_query.split(',')]
        matching_recipes = []
        
        for recipe in recipes:
            recipe_ingredients = recipe.ingredients.lower()
            if any(term in recipe_ingredients for term in search_terms):
                matching_recipes.append(recipe)
        
        recipes = matching_recipes
    
    # Filter by dietary preference
    if dietary_filter:
        recipes = [r for r in recipes if dietary_filter.lower() in r.dietary.lower()]
    
    return render(request, 'recipes/search.html', {
        'recipes': recipes,
        'search_query': ingredient_query,
        'dietary_filter': dietary_filter
    })
