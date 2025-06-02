from django.contrib import admin

# Register your models here.
from .models import School, News, Students, Teacher,Video,About

admin.site.register(School)
admin.site.register(Students)
admin.site.register(Teacher)
admin.site.register(Video)
admin.site.register(About)
# admin.py
from django.contrib import admin
from .models import News, NewsImage,Comment

class NewsImageInline(admin.TabularInline):
    model = NewsImage
    extra = 3
    fields = ('image', 'caption')

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    inlines = [NewsImageInline]
    list_display = ['title', 'tag']
    search_fields = ['title', 'tag']

admin.site.register(Comment)