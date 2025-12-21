from django.contrib import admin
from django.utils.html import format_html
from .models import (
    School, News, Students, Teacher, Video, About, Comment, 
    Category, SchoolClass, Carousel,Tag
)

# Carousel admin
@admin.register(Carousel)
class CarouselAdmin(admin.ModelAdmin):
    list_display = ['news_title', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    list_filter = ['is_active']
    search_fields = ['news__title']
    
    def news_title(self, obj):
        return obj.news.title if obj.news else "No News"
    news_title.short_description = 'Yangilik'

# Category admin
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'teacher_count']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['order']
    search_fields = ['name']
    
    def teacher_count(self, obj):
        return obj.teacher_set.count()
    teacher_count.short_description = "O'qituvchilar soni"

# Sinf admin
@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'student_count']
    list_editable = ['order']
    search_fields = ['name']
    
    def student_count(self, obj):
        return obj.students_set.count()
    student_count.short_description = "O'quvchilar soni"

# Teacher admin
@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['display_image', 'ism_familya', 'category', 'fan', 'is_active']
    list_filter = ['category', 'is_active', 'fan']
    search_fields = ['ism_familya', 'fan', 'yutuqlari']
    list_editable = ['is_active']
    list_select_related = ['category']
    
    def display_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;object-fit:cover;" />',
                obj.image.url
            )
        return "No Image"
    display_image.short_description = 'Rasm'

from django.contrib import admin
from django.utils.html import format_html
from .models import News, NewsImage

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'color_preview', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

    def color_preview(self, obj):
        return format_html(
            '<span style="display:inline-block;width:25px;height:25px;border-radius:50%;background:{}"></span>',
            obj.color
        )
    color_preview.short_description = "Rang"

class NewsImageInline(admin.TabularInline):
    model = NewsImage
    extra = 1
    fields = ['image', 'caption', 'order']
    readonly_fields = ['preview_image']
    
    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 100px; max-width: 150px;" />', obj.image.url)
        return "Rasm yo'q"
    preview_image.short_description = "Oldindan ko'rish"

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title','created_at', 'is_active', 'views']
    list_filter = ['is_active', 'created_at','tags']
    search_fields = ['title', 'text']
    readonly_fields = ['views', 'created_at', 'updated_at']
    fieldsets = [
        ('Asosiy ma\'lumotlar', {
            'fields': ['tags','title', 'text', 'main_image']
        }),
        ('Qo\'shimcha ma\'lumotlar', {
            'fields': ['is_active', 'views', 'created_at', 'updated_at']
        }),
    ]
    inlines = [NewsImageInline]
    ordering = ['-created_at']
    
    def preview_main_image(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" style="max-height: 100px;" />', obj.main_image.url)
        return "Rasm yo'q"
    preview_main_image.short_description = "Asosiy rasm"

@admin.register(NewsImage)
class NewsImageAdmin(admin.ModelAdmin):
    list_display = ['news', 'caption', 'order', 'uploaded_at']
    list_filter = ['news', 'uploaded_at']
    search_fields = ['caption', 'news__title']
    list_editable = ['order']
    
    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px; max-width: 120px;" />', obj.image.url)
        return "Rasm yo'q"
    preview_image.short_description = "Rasm"

# Students admin
@admin.register(Students)
class StudentsAdmin(admin.ModelAdmin):
    list_display = ['display_image', 'ism_familya', 'sinf', 'rank', 'is_active']
    list_filter = ['sinf', 'is_active']
    search_fields = ['ism_familya', 'yutuqlari']
    list_editable = ['rank', 'is_active']
    
    def display_image(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;object-fit:cover;" />',
                obj.image.url
            )
        return "No Image"
    display_image.short_description = 'Rasm'

# Comment admin
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'student', 'likes', 'created_at', 'short_text']
    list_filter = ['created_at']
    search_fields = ['author', 'text', 'student__ism_familya']
    date_hierarchy = 'created_at'
    
    def short_text(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    short_text.short_description = 'Izoh'

# Video admin
@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_active', 'order']
    list_editable = ['is_active', 'order']
    search_fields = ['title']
    list_filter = ['is_active']

# About admin
@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ['title', 'tag', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'tag']
    list_filter = ['is_active']

# School admin
@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'display_logo']
    search_fields = ['name', 'email', 'phone']
    
    def display_logo(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit:contain;" />',
                obj.logo.url
            )
        return "No Logo"
    display_logo.short_description = 'Logo'