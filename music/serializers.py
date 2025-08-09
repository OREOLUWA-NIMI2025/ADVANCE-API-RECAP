from rest_framework import serializers # type: ignore
from .models import Music 

class MusicSerializer(serializers.ModelSerializer):
    class Meta:
        model= Music
        fields=['title','slug', 'duration', 'genre', 'poster']





