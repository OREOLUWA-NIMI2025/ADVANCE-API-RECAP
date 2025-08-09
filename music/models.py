from django.db import models

# Create your models here.
from django.db import models
from django_extensions.db.fields import AutoSlugField # type: ignore
# Create your models here.

class Genre(models.Model):
    name= models.CharField(max_length=100)
    slug= AutoSlugField(populate_from=['name'])
    description= models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    


class Music(models.Model):
    title = models.CharField(max_length=255)
    slug = AutoSlugField(populate_from=['title'])
    description = models.TextField(null=True, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    duration = models.CharField(max_length=100)
    poster = models.ImageField(upload_to="movie_images")
    download_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title





