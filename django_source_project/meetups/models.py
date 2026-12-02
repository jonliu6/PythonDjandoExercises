from django.db import models

# Create your models here.

class Location(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)

    def __str__(self):
        return f'{self.name} ({self.address})'

class Participant(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True) # with validations

    def __str__(self):
        return f'{self.name} ({self.email})'

class Meetup(models.Model):
    title = models.CharField(max_length=200)
    organizer_email = models.EmailField()
    date = models.DateField()
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    participants = models.ManyToManyField(Participant, blank=True, null=True)
    # location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='images')
    slug = models.SlugField(unique=True)

    def __str__(self):
        return f'{self.title} - {self.location}'