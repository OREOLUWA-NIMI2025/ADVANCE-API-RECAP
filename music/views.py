from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404, render
from rest_framework import status # type: ignore
from rest_framework.views import APIView # type: ignore
from rest_framework.response import Response # type: ignore
from .models import Movie
from .serializers import movieSerializer
from movie import serializers
from django.db.models import Q
from drf_yasg.utils import swagger_auto_schema
from rest_framework.parsers import MultiPartParser,FormParser
from rest_framework.throttling import UserRateThrottle,AnonRateThrottle




class MovieAPIView(APIView):
    parser_classes=[MultiPartParser, FormParser]
    throttle_classes = [UserRateThrottle, AnonRateThrottle]
    def get(self, request):
        searched=request.query_params.get('searched')
        if searched:
            movies= Movie.objects.filter(Q(title__icontains=searched)| Q(description__icontains=searched))
        else:
            movies=Movie.objects.all()
        Serializer=movieSerializer(movies, many=True)
        return Response(Serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(operation_description="create a new movie",
                        request_body=movieSerializer, 
                         responses={201: movieSerializer()})
    def post(self, request):
        new_movie=movieSerializer(data=request.data)
        new_movie.is_valid(raise_exception=True)
        new_movie.save()
        return Response(new_movie.data, status=status.HTTP_201_CREATED)
    

class MovieDetailAPIView(APIView):
    parser_classes=[MultiPartParser, FormParser]
    throttle_classes = [UserRateThrottle, AnonRateThrottle]
    def get(self, request, slug):
        movie = get_object_or_404(Movie, slug=slug)
        serializer = movieSerializer(movie)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @swagger_auto_schema(operation_description="update a movie",
                         request_body=movieSerializer, 
                         responses={200: movieSerializer()})
    def put(self, request, slug):
        movie = get_object_or_404(Movie, slug=slug)
        serializer = movieSerializer(movie, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    def delete(self, request, slug):
        movie = get_object_or_404(Movie, slug=slug)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
