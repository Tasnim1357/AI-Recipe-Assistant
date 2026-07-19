from django.urls import path
from .views import GeneratedRecipeListCreateView, IngredientListCreateView, RecipeListCreateView

app_name = "recipes"

urlpatterns = [
    path('ingredients/', IngredientListCreateView.as_view(), name='ingredient-list-create'),
    path('createlist/', RecipeListCreateView.as_view(), name='recipe-list-create'),
    path('AI/', GeneratedRecipeListCreateView.as_view(), name='recipe-listAIcreate'),
]