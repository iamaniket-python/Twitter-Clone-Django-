from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Tweet(models.Model):
    User =models.ForeignKey(User,on_delete=models.CASCADE)
    text=models.TextField(max_length=255)
    image= models.ImageField(upload_to='tweet',blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)     
    updated_at = models.DateTimeField(auto_now=True)

    def _str_(self):
        return f'{self.User.username}-{self.text[:10]}'
