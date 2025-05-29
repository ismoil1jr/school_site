import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'yourproject.settings')
django.setup()

from .models import Teacher

teachers_data = [
    {
        "ism_familya": "Aliyeva Sevara",
        "fan": "Matematika",
        "yutuqlari": "Ilmiy maqola muallifi",
        "telegram": "https://t.me/sevara",
        "facebook": "https://facebook.com/sevara",
        "instagram": "https://instagram.com/sevara",
    },
    {
        "ism_familya": "Karimov Jamshid",
        "fan": "Fizika",
        "yutuqlari": "Respublika olimpiada sovrindori",
        "telegram": "",
        "facebook": "",
        "instagram": "",
    },
    # Yana 8 ta xuddi shu formatda qo‘shing...
]

for data in teachers_data:
    Teacher.objects.create(**data)

print("Hammasi joyida: 10 ta teacher qo‘shildi.")
