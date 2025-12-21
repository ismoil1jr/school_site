from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q, Count
from django.core.paginator import Paginator
import requests
from time import timezone
import json
from .models import (
    School, News, Students, Teacher, Video, About, Comment, 
    Category, SchoolClass, Carousel
)

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.conf import settings
from django.views.decorators.http import require_POST, require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q, Count
from django.core.paginator import Paginator
import requests
import json
from .models import (
    School, News, Students, Teacher, Video, About, Comment, 
    Category, SchoolClass, Carousel
)
from datetime import datetime

# views.py

from django.shortcuts import render, get_object_or_404
from .models import News, NewsImage,Tag
from django.core.paginator import Paginator

def news_list(request):
    tag_slug = request.GET.get('tag', 'all')
    sort = request.GET.get('sort', 'newest')

    news_qs = News.objects.filter(is_active=True)

    if tag_slug != 'all':
        news_qs = news_qs.filter(tags__slug=tag_slug)

    if sort == 'popular':
        news_qs = news_qs.order_by('-views')
    elif sort == 'oldest':
        news_qs = news_qs.order_by('created_at')
    else:
        news_qs = news_qs.order_by('-created_at')

    paginator = Paginator(news_qs, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'news': page_obj,
        'page_obj': page_obj,
        'all_tags': Tag.objects.filter(is_active=True),
        'current_tag': tag_slug,
        'current_sort': sort,
        'is_paginated': paginator.num_pages > 1,
    }
    return render(request, 'news.html', context)


# ========== TELEGRAM FUNKSIYASI ==========

def send_to_telegram(message):
    """Telegram botga xabar yuborish"""
    try:
        bot_token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID
        
        if not bot_token or not chat_id:
            print("⚠️ Telegram token yoki chat ID topilmadi!")
            return False
        
        url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
        
        response = requests.post(
            url,
            json={
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'HTML',
                'disable_web_page_preview': True
            },
            timeout=10
        )
        
        if response.status_code == 200:
            print("✅ Telegramga xabar yuborildi")
            return True
        else:
            print(f"❌ Telegram xatosi: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ Telegramga yuborishda xatolik: {e}")
        return False

# ========== CONTACT SUBMIT ==========

@csrf_exempt
@require_http_methods(["POST", "GET"])
def contact_submit(request):
    """
    Contact form -> Telegram
    GET so'rovi kelsa, contact sahifasiga yo'naltiradi
    """
    
    # Agar GET so'rovi bo'lsa, contact sahifasiga yo'naltiramiz
    if request.method == 'GET':
        return redirect('contact')
    
    # POST so'rovi uchun
    # AJAX tekshiruvi (ixtiyoriy, lekin tavsiya etiladi)
    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest'
    
    try:
        # Ma'lumotlarni olish
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            phone = data.get('phone', '').strip()
            subject = data.get('subject', '').strip()
            message = data.get('message', '').strip()
        else:
            # FormData uchun
            name = request.POST.get('name', '').strip()
            email = request.POST.get('email', '').strip()
            phone = request.POST.get('phone', '').strip()
            subject = request.POST.get('subject', '').strip()
            message = request.POST.get('message', '').strip()
        
        # Validatsiya
        if not name:
            return JsonResponse({
                'success': False,
                'message': 'Ism maydoni to\'ldirilishi shart'
            }, status=400)
        
        if not phone:
            return JsonResponse({
                'success': False,
                'message': 'Telefon raqami to\'ldirilishi shart'
            }, status=400)
        
        if not message:
            return JsonResponse({
                'success': False,
                'message': 'Xabar maydoni to\'ldirilishi shart'
            }, status=400)
        
        # Telefon raqamini tozalash
        clean_phone = phone.replace(' ', '').replace('+', '').replace('-', '')
        if len(clean_phone) < 9:
            return JsonResponse({
                'success': False,
                'message': 'Telefon raqami noto\'g\'ri formatda'
            }, status=400)
        
        # Mavzu nomini olish
        subject_display = {
            'question': 'Savol',
            'suggestion': 'Taklif',
            'feedback': 'Fikr-mulohaza',
            'other': 'Boshqa'
        }.get(subject, 'Boshqa')
        
        # Vaqtni olish
        current_time = datetime.now().strftime('%d.%m.%Y %H:%M:%S')
        
        # Telegram xabari
        telegram_message = (
            f"📨 <b>YANGI KONTAKT XABARI</b>\n\n"
            f"👤 <b>Ism:</b> {name}\n"
            f"📧 <b>Email:</b> {email or 'Ko\'rsatilmagan'}\n"
            f"📱 <b>Telefon:</b> +{clean_phone}\n"
            f"🏷️ <b>Mavzu:</b> {subject_display}\n\n"
            f"💬 <b>Xabar:</b>\n{message}\n\n"
            f"⏰ <b>Vaqt:</b> {current_time}"
        )
        
        # Telegramga yuborish
        telegram_sent = send_to_telegram(telegram_message)
        
        if telegram_sent:
            # Agar AJAX so'rovi bo'lsa, JSON javob
            if is_ajax:
                return JsonResponse({
                    'success': True,
                    'message': '✅ Xabaringiz muvaffaqiyatli yuborildi! Tez orada siz bilan bog\'lanamiz.'
                })
            else:
                # Oddiy POST so'rovi bo'lsa
                messages.success(request, '✅ Xabaringiz muvaffaqiyatli yuborildi!')
                return redirect('contact')
        else:
            if is_ajax:
                return JsonResponse({
                    'success': False,
                    'message': '❌ Xabarni yuborishda xatolik. Iltimos, keyinroq urunib ko\'ring.'
                }, status=500)
            else:
                messages.error(request, '❌ Xabarni yuborishda xatolik.')
                return redirect('contact')
    
    except Exception as e:
        print(f"❌ Xatolik: {e}")
        
        if is_ajax:
            return JsonResponse({
                'success': False,
                'message': f'❌ Server xatosi: {str(e)}'
            }, status=500)
        else:
            messages.error(request, f'❌ Server xatosi: {str(e)}')
            return redirect('contact')

# ========== CONTACT SAHIFASI ==========

def contact(request):
    """Aloqa sahifasi"""
    school_info = School.objects.first()
    
    # Maktab ma'lumotlari yo'q bo'lsa, default qiymatlar
    default_school = {
        'name': '14-maktab',
        'address': 'Toshkent tumani',
        'phone': '+998 71 123 45 67',
        'email': 'info@14maktab.uz',
        'telegram': 'https://t.me/tosh_tum_14_maktab',
        'facebook': '#',
        'instagram': '#',
        'youtube': '#',
    }
    
    context = {
        'school': school_info or default_school,
    }
    return render(request, 'contact.html', context)

# ========== QOLGAN VIEW FUNKSIYALAR ==========

def home(request):
    """Bosh sahifa"""
    # Carousel yangiliklari
    carousel_items = Carousel.objects.filter(
        is_active=True,
        news__isnull=False
    ).select_related('news').order_by('order')[:5]
    
    # Agar carousel bo'lmasa, so'nggi 5ta yangilik
    if not carousel_items:
        news_for_carousel = News.objects.filter(is_active=True)[:5]
        if not news_for_carousel:
            news_for_carousel = News.objects.all().order_by('-created_at')[:5]
    else:
        news_for_carousel = [item.news for item in carousel_items]
    
    # Statistikalar
    stats = {
        'total_students': Students.objects.filter(is_active=True).count(),
        'total_teachers': Teacher.objects.filter(is_active=True).count(),
        'total_news': News.objects.count(),
        'established_year': 1990,
        'total_classes': SchoolClass.objects.count(),
    }
    
    # Ma'lumotlar
    news = News.objects.all().order_by('-created_at')[:6]
    top_students = Students.objects.filter(is_active=True).order_by('rank')[:5]
    teachers = Teacher.objects.filter(is_active=True).order_by('?')[:4]
    videos = Video.objects.filter(is_active=True).order_by('order')[:2]
    school_info = School.objects.first()
    
    context = {
        'carousel_news': news_for_carousel,
        'stats': stats,
        'news': news,
        'top_students': top_students,
        'teachers': teachers,
        'videos': videos,
        'school': school_info,
    }
    return render(request, 'index.html', context)

# ... qolgan view funksiyalar (news_view, news_detail, students, student_detail, teachers, about) ...
# ========== ASOSIY VIEWLAR ==========



def news_view(request):
    """Yangiliklar sahifasi"""
    tag_filter = request.GET.get('tag', 'all')
    sort_by = request.GET.get('sort', 'newest')
    
    # Barcha yangiliklar
    news_list = News.objects.all()
    
    # Tag bo'yicha filter
    if tag_filter != 'all':
        news_list = news_list.filter(tags__slug=tag_filter)
    
    # Sort qilish
    if sort_by == 'newest':
        news_list = news_list.order_by('-created_at')
    elif sort_by == 'oldest':
        news_list = news_list.order_by('created_at')
    elif sort_by == 'popular':
        news_list = news_list.order_by('-views')
    
    # Barcha taglarni olish
    all_tags = Tag.objects.filter(is_active=True).order_by('order', 'name')
    
    # Pagination
    paginator = Paginator(news_list, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    videos = Video.objects.filter(is_active=True).order_by('order')[:3]
    
    context = {
        'news': page_obj,
        'page_obj': page_obj,
        'is_paginated': paginator.num_pages > 1,
        'videos': videos,
        'all_tags': all_tags,
        'current_tag': tag_filter,
        'current_sort': sort_by,
    }
    return render(request, 'news.html', context)

def news_detail(request, news_id):
    tag = Tag.objects.filter(is_active=True)
    news = get_object_or_404(News, id=news_id, is_active=True)
    
    # Ko'rishlar sonini oshirish
    news.increment_views()
    
    # Yangilikning barcha rasmlarini olish
    additional_images = news.additional_images.all()
    
    # Oldingi va keyingi yangiliklarni olish
    try:
        previous_news = News.objects.filter(is_active=True, created_at__lt=news.created_at).order_by('-created_at').first()
    except News.DoesNotExist:
        previous_news = None
    
    try:
        next_news = News.objects.filter(is_active=True, created_at__gt=news.created_at).order_by('created_at').first()
    except News.DoesNotExist:
        next_news = None

    tags = news.tags.filter(is_active=True)
    
    context = {
        'news': news,
        'tags': tags,
        'additional_images': additional_images,
        'previous_news': previous_news,
        'next_news': next_news,
    }
    return render(request, 'news_detail.html', context)

def students(request):
    """O'quvchilar sahifasi"""
    class_filter = request.GET.get('class', 'all')
    
    # Sinf filteri
    if class_filter == 'all':
        students_list = Students.objects.filter(is_active=True).order_by('rank', 'ism_familya')
    else:
        students_list = Students.objects.filter(
            sinf__name=class_filter,
            is_active=True
        ).order_by('rank', 'ism_familya')
    
    # Barcha sinflar
    classes = SchoolClass.objects.all().order_by('order')
    
    context = {
        'students': students_list,
        'classes': classes,
        'current_class': class_filter,
    }
    return render(request, 'students.html', context)

def student_detail(request, id):
    """O'quvchi batafsil"""
    student = get_object_or_404(Students, id=id, is_active=True)
    
    # Like qo'shish (AJAX)
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        try:
            data = json.loads(request.body)
            comment_id = data.get('comment_id')
            
            if comment_id:
                comment = get_object_or_404(Comment, id=comment_id)
                comment.likes += 1
                comment.save()
                
                # Telegramga bildirish
                telegram_msg = (
                    f"❤️ <b>Yangi like!</b>\n\n"
                    f"👤 <b>O'quvchi:</b> {student.ism_familya}\n"
                    f"📝 <b>Izoh muallifi:</b> {comment.author}\n"
                    f"💬 <b>Izoh:</b> {comment.text[:50]}...\n"
                    f"👍 <b>Jami likes:</b> {comment.likes}\n"
                    f"📅 <b>Vaqt:</b> {comment.created_at.strftime('%d.%m.%Y %H:%M')}"
                )
                send_to_telegram(telegram_msg)
                
                return JsonResponse({
                    'success': True,
                    'likes': comment.likes,
                    'message': 'Like qo\'shildi!'
                })
        except Exception as e:
            print(f"Error: {e}")
            return JsonResponse({'success': False, 'error': 'Xatolik yuz berdi'})
    
    # Izohlarni olish
    comments = Comment.objects.filter(student=student).order_by('-likes', '-created_at')
    
    context = {
        'student': student,
        'comments': comments,
    }
    return render(request, 'student_detail.html', context)

def teachers(request):
    """O'qituvchilar sahifasi"""
    category_filter = request.GET.get('category', 'all')
    
    # Kategoriyalar
    categories = Category.objects.all()
    
    # Filter
    if category_filter == 'all':
        teachers_list = Teacher.objects.filter(is_active=True).order_by('category__order', 'ism_familya')
    else:
        teachers_list = Teacher.objects.filter(
            category__slug=category_filter,
            is_active=True
        ).order_by('ism_familya')
    
    context = {
        'teachers': teachers_list,
        'categories': categories,
        'current_category': category_filter,
    }
    return render(request, 'teachers.html', context)

def about(request):
    """Maktab haqida"""
    about_list = About.objects.filter(is_active=True).order_by('order')
    school_info = School.objects.first()
    
    context = {
        'about': about_list,
        'school': school_info,
    }
    return render(request, 'about.html', context)

def contact(request):
    """Aloqa sahifasi"""
    school_info = School.objects.first()
    
    context = {
        'school': school_info,
    }
    return render(request, 'contact.html', context)

