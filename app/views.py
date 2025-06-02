from django.shortcuts import render
from .models import School, News, Students, Teacher, Video,About
from django.shortcuts import render, get_object_or_404

# Create your views here.
def home(request):
    school = School.objects.all()
    news = News.objects.all()
    students = Students.objects.all()
    contaxt = {
        'school': school,
        'news': news,
        'students': students,
    }
    return render(request, 'index.html', contaxt)

# def Blog_detail(request):
    

def news(request):
    news = News.objects.all()
    video = Video.objects.all()
    school = School.objects.all()
    context = {
        'news': news,
        'video': video,
        'school': school,
    }
    return render(request, 'news.html', context)


def students(request):
    students = Students.objects.all()
    context = {
        'students': students,
    }

    return render(request, 'students.html', context)


def student_detail(request, id):
    student_detail = Students.objects.get(id=id)
    context = {
        'student_detail': student_detail,
    }
    return render(request, 'student_detail.html', context)


def teacher(request):
    teacher = Teacher.objects.all()
    context = {
        'teacher': teacher,
    }

    return render(request, 'teacher.html', context)


def news_detail(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    news = News.objects.all()
    context = {
        'news_item': news_item,
        'news': news,
    }
    return render(request, 'news_detail.html', context)


def about(request):
    about = About.objects.all()
    context = {
        'about': about,
    }
    return render(request, 'about.html', context)




import requests
from django.conf import settings
from django.http import JsonResponse

def send_to_telegram(message):
    """Telegram botga xabar yuborish funksiyasi"""
    bot_token = settings.TELEGRAM_BOT_TOKEN  # settings.py dan olinadi
    chat_id = settings.TELEGRAM_CHAT_ID      # settings.py dan olinadi
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    try:
        response = requests.post(
            url,
            data={
                'chat_id': chat_id,
                'text': message,
                'parse_mode': 'HTML'
            },
            timeout=5  # 5 soniyadan keyin timeout
        )

        return response.status_code == 200
    except Exception as e:
        print(f"Telegramga xabar yuborishda xato: {e}")
        return False

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Telegramga xabar tayyorlash
        telegram_msg = (f"<b>📨 Yangi xabar!</b>\n\n"
                      f"<b>👤 Ism:</b> {name}\n"
                      f"<b>📧 Email:</b> {email}\n"
                      f"<b>📞 Telefon:</b> {phone}\n"
                      f"<b>📌 Mavzu:</b> {subject}\n\n"
                      f"<b>✉️ Xabar:</b>\n{message}")
        
        # Xabarni yuborish (muvaffaqiyatsiz bo'lsa ham ish davom etadi)
        send_to_telegram(telegram_msg)
        
        # Qolgan kodlar...
        return JsonResponse({'success': True})
    
    return render(request, 'contact.html')
