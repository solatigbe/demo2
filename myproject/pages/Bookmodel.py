from django.db import models
class BookModel(models.Model):
    title = models.CharField(max_length=200)
    author =models.CharField(max_length=100)
    publication_year = models.IntegerField()
    # genre = models.Story(('Fiction','Fic'),('non-fiction'))

    def __str__(self):

         return self.name


    