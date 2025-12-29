from django.db import models
from django.utils import timezone
from django.utils.text import slugify

# Carousel model
class Carousel(models.Model):
    news = models.ForeignKey('News', on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Carousel"
        verbose_name_plural = "Carousel"
    
    def __str__(self):
        return f"{self.news.title} - {'Active' if self.is_active else 'Inactive'}"

# School model
class School(models.Model):
    logo = models.ImageField(upload_to='school/')
    name = models.CharField(max_length=100)
    text = models.TextField()
    image = models.ImageField(upload_to='school/images/')
    url = models.URLField(max_length=200, blank=True, null=True)
    
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    
    telegram = models.URLField(max_length=200, blank=True, null=True)
    facebook = models.URLField(max_length=200, blank=True, null=True)
    instagram = models.URLField(max_length=200, blank=True, null=True)
    youtube = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name}"

# News model
# models.py

# models.py
from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField
from django.utils.text import slugify


class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=60, unique=True, blank=True)
    color = models.CharField(max_length=20, default="#ffffff")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Tag"
        verbose_name_plural = "Taglar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(max_length=200)
    text = RichTextField()
    main_image = models.ImageField(upload_to='news/main/')
    tags = models.ManyToManyField(Tag, related_name='news', blank=True)
    views = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"

    def __str__(self):
        return self.title

    def increment_views(self):
        self.views += 1
        self.save(update_fields=['views'])


class NewsImage(models.Model):
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='additional_images')
    image = models.ImageField(upload_to='news/additional_images/%Y/%m/%d/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Yangilik rasmi"
        verbose_name_plural = "Yangilik rasmlari"
        ordering = ['order', 'uploaded_at']
    
    def __str__(self):
        return f"{self.news.title} - {self.caption or 'Rasm'}"

# Category model for Teachers
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Categories"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

# Class/Sinf model
class SchoolClass(models.Model):
    name = models.CharField(max_length=50, unique=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Sinf"
        verbose_name_plural = "Sinf"
    
    def __str__(self):
        return self.name

# Teacher model with Category
class Teacher(models.Model):
    ism_familya = models.CharField(max_length=100)
    image = models.ImageField(upload_to='teachers/images/')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    fan = models.CharField(max_length=100)
    yutuqlari = models.TextField()
    telegram = models.URLField(max_length=200, blank=True, null=True)
    facebook = models.URLField(max_length=200, blank=True, null=True)
    instagram = models.URLField(max_length=200, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['ism_familya']
    
    def __str__(self):
        return f"{self.ism_familya} - {self.fan}"

# Students model
class Students(models.Model):
    ism_familya = models.CharField(max_length=100)
    image = models.ImageField(upload_to='students/images/')
    sinf = models.ForeignKey(SchoolClass, on_delete=models.SET_NULL, null=True, blank=True)
    yutuqlari = models.TextField()
    rank = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['rank', 'ism_familya']
        verbose_name = "O'quvchi"
        verbose_name_plural = "O'quvchilar"
    
    def __str__(self):
        return f"{self.ism_familya} - {self.sinf}"

# Video model
class Video(models.Model):
    title = models.CharField(max_length=300)
    video = models.URLField()
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.title}"

# About model
class About(models.Model):
    tag = models.CharField(max_length=500)
    title = models.CharField(max_length=500)
    text = models.TextField()
    image = models.ImageField(upload_to='about/images/', blank=True, null=True)
    url = models.URLField(max_length=200, blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "About"
        verbose_name_plural = "About"
    
    def __str__(self):
        return f"{self.title}"

# Comment model
class Comment(models.Model):
    student = models.ForeignKey('Students', on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=100)
    text = models.TextField()
    likes = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-likes', '-created_at']
    
    def __str__(self):
        return f"{self.author}: {self.text[:50]}"