from django.db import models
from django.core.validators import MaxValueValidator
import uuid
from django.utils import timezone

class BaseModel(models.Model):

    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True,)

    created_at = models.DateTimeField(db_index=True, default=timezone.now) 
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class User(models.Model):
    name = models.CharField()
    birthday = models.DateField()

    def __str__(self):
        return self.name

class Product(BaseModel):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    price = models.FloatField()

    def __str__(self):
        return self.name
    

class Review(BaseModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    content = models.TextField()
    rating = models.PositiveIntegerField(validators=[MaxValueValidator(5)])

    def __str__(self):
        return f'{self.user}: {self.product}'