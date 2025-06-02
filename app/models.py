from django.db import models
from django.utils import timezone



class School(models.Model):
    logo = models.ImageField(upload_to='school/')
    name = models.CharField(max_length=100)
    text = models.TextField()
    image = models.ImageField(upload_to='school/images/')
    url = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name}"


class News(models.Model):
    tag = models.CharField(max_length=500)
    title = models.CharField(max_length=500)
    text = models.TextField()
    image = models.ImageField(upload_to='images/')
    
    def __str__(self):
        return f"{self.title}"


class NewsImage(models.Model):
    news = models.ForeignKey('News', related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='news_images/')
    caption = models.CharField(max_length=200, blank=True)
    



class Students(models.Model):
    ism_familya = models.CharField(max_length=100)
    image = models.ImageField(upload_to='student/images/')
    sinf = models.CharField(max_length=100)
    yutuqlari = models.TextField()
    runk = models.CharField(max_length=100, blank=True, null=True)
    

    def __str__(self):
        return f"{self.ism_familya}"
    

class Video(models.Model):
    title = models.CharField(max_length=300)
    video = models.URLField()




class Teacher(models.Model):
    ism_familya = models.CharField(max_length=100)
    image = models.ImageField(upload_to='Teacher/images/')
    fan = models.CharField(max_length=100)
    yutuqlari = models.TextField()
    telegram = models.URLField(max_length=200, blank=True, null=True)
    facebook = models.URLField(max_length=200, blank=True, null=True)
    instagram = models.URLField(max_length=200, blank=True, null=True)


    def __str__(self):
        return f"{self.ism_familya}"
    


class About(models.Model):
    tag = models.CharField(max_length=500)
    title = models.CharField(max_length=500)
    text = models.TextField()
    image = models.ImageField(upload_to='about/images/',blank=True, null=True)
    url = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.title}"
    


class Comment(models.Model):
    student = models.ForeignKey('Students', on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.author}: {self.text[:50]}"