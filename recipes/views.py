from django.shortcuts import render
from .models import GeneratedRecipe, Ingredient
from .serializers import IngredientSerializer, RecipeSerializer
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# Create your views here.



class IngredientListCreateView(ListCreateAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    permission_classes = [IsAuthenticated]


class IngredientUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer
    permission_classes = [IsAuthenticated]


class RecipeListCreateView(ListCreateAPIView):
    queryset = GeneratedRecipe.objects.all()
    serializer_class = RecipeSerializer 


class GeneratedRecipeListCreateView(ListCreateAPIView):
    serializer_class = RecipeSerializer
    permission_classes = [IsAuthenticated]
    # def get_queryset(self):
    #     return GeneratedRecipe.objects.filter(user=self.request.user)    

    def get_queryset(self):
        user = self.request.user
        return GeneratedRecipe.objects.filter(user=user)

class GeneratedRecipeRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = GeneratedRecipe.objects.all()
    serializer_class = RecipeSerializer
    permission_classes = [IsAuthenticated]   


class DashboardStatsAPIView(ListAPIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user
        total_recipes = GeneratedRecipe.objects.filter(user=user).count()
        total_ingredients = Ingredient.objects.count()

        data = {
            "total_recipes": total_recipes,
            "total_ingredients": total_ingredients,
        }
        return Response(data)