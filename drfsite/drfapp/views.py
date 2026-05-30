from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Category
from .serializers import CategorySerializer


# Create your views here.

class CategoryApiView(APIView):
    def get(self,request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response({'categories':serializer.data})

    def post(self,request):
        new_category = Category.objects.create(
            title=request.data['title'],
            description=request.data['description'],
        )
        serializer = CategorySerializer(new_category)
        return Response(
            {'success':True, 'category':serializer.data},
                status=status.HTTP_201_CREATED
        )