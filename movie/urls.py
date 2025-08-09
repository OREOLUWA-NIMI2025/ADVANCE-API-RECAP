from django.urls import path
from .views import MovieAPIView, MovieDetailAPIView


urlpatterns=[
    path('all/', MovieAPIView.as_view(), name="all-movie"),
    path('all/<slug:slug>/', MovieDetailAPIView.as_view(), name='movie-detail-view')
    
]


