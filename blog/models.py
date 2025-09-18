from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=40)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Post(models.Model):
    title = models.CharField(max_length=80)
    body = models.TextField()
    feature_image = models.ImageField(upload_to='blog')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    categories = models.ManyToManyField('Category', related_name='posts')

    def __str__(self):
            return self.title

class Comment(models.Model):
     author = models.CharField(max_length=40)
     body = models.TextField(max_length=200)
     created_on = models.DateTimeField(auto_now_add=True)
     post = models.ForeignKey('Post', related_name="comments", on_delete=models.CASCADE)

     def __str__(self):
        return f"{self.author} on '{self.post}'"
