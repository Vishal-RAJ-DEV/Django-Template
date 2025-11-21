import django
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.

class chaiVarity(models.Model):
    CHAI_TYPES = [
        ('br' , 'Black Tea'),
        ('gr' , 'Green Tea'),
        ('he' , 'Herbal Tea'),
        ('ot' , 'Oolong Tea'),
        ('wh' , 'White Tea'),
        ('ch' , 'Chai Tea'),
        ('pu' , 'Pu-erh Tea'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='chai_images/')
    created_at = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=2, choices=CHAI_TYPES)

    def __str__(self): 
        return self.name
# Review model for ChaiVarity
# One to many relationship: One chai variety can have many reviews
class ChaiReview(models.Model):
    chai = models.ForeignKey(chaiVarity ,  on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)]) # Rating between 1 and 5
    comments = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'Review of {self.chai.name} by {self.user.username}'

# Store model to represent physical or online stores selling chai varieties
# Many to many relationship: One store can sell many chai varieties and one chai variety can be sold in many stores
class store (models.Model):
    name = models.CharField(max_length=100)
    Location = models.CharField(max_length=200)
    chai_varities = models.ManyToManyField(chaiVarity, related_name='stores')
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name
    
#one to one relationship: One chai variety has one recipe
class chaiRecipe(models.Model):
    chai = models.OneToOneField(chaiVarity, on_delete=models.CASCADE, related_name='recipe')
    ingredients = models.TextField()
    instructions = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'Recipe for {self.chai.name}'
    