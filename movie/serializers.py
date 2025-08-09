from rest_framework import serializers # type: ignore
from .models import Movie

class movieSerializer(serializers.ModelSerializer):
    class Meta:
        model= Movie
        fields=['title','slug', 'duration', 'genre', 'poster']





