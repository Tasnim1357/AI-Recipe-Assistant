from django.shortcuts import render
from .models import GeneratedRecipe, Ingredient
from .serializers import IngredientSerializer, RecipeSerializer
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated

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