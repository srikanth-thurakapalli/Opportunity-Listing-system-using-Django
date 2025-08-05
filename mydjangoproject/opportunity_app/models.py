from django.db import models

class Opportunity(models.Model):
    title=models.CharField(max_length=15)
    description = models.TextField()
    deadline = models.DateField()
    registration_link = models.URLField()
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title