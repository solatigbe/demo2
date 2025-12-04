from django.db import models
    class Movie(models.Model)
    title = models.Charfield(max_length=255)
    director models.Charfield(max_lemgth=100,
                                genre=('Gothic','Action',),('Non-gothic''non-action')
                                default='non.gothic')
    release_year = models.IntegerField()
    synopsis = models.TextField(blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1)


def __str__(self):
        return self.title
   
                                                

                                                            
                                
                                

    