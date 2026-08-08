from django.urls import path
from .views import DashboardStatsAPIView, GeneratedRecipeListCreateView, GeneratedRecipeRetrieveUpdateDestroyView, IngredientListCreateView, RecipeListCreateView, IngredientUpdateDeleteView

app_name = "recipes"

urlpatterns = [
    path('ingredients/', IngredientListCreateView.as_view(), name='ingredient-list-create'),
    path('ingredients/<int:pk>/', IngredientUpdateDeleteView.as_view(), name='ingredient-update-delete'),
    path('createlist/', RecipeListCreateView.as_view(), name='recipe-list-create'),
    path('AI/', GeneratedRecipeListCreateView.as_view(), name='recipe-listAIcreate'),
    path('AI/<int:pk>/', GeneratedRecipeRetrieveUpdateDestroyView.as_view(), name='recipe-listAIcreate'),
    path('stats/', DashboardStatsAPIView.as_view(), name='dashboard-stats'),
]