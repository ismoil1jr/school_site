// static/js/news-slider.js
document.addEventListener('DOMContentLoaded', function() {
    // Sliderlarni ishga tushirish
    const initSliders = () => {
        document.querySelectorAll('.news-slider').forEach(slider => {
            const slides = slider.querySelectorAll('.slider-image');
            const prevBtn = slider.querySelector('.prev');
            const nextBtn = slider.querySelector('.next');
            let currentSlide = 0;
            
            // Faqat 1 ta rasm bo'lsa slider kerak emas
            if (slides.length <= 1) return;
            
            // Sliderni ko'rsatish
            slider.style.display = 'block';
            slider.closest('.news-image-container').querySelector('.main-image').style.display = 'none';
            
            function showSlide(index) {
                slides.forEach((slide, i) => {
                    slide.classList.toggle('active', i === index);
                });
            }
            
            // Tugmalar uchun hodisalar
            prevBtn.addEventListener('click', () => {
                currentSlide = (currentSlide - 1 + slides.length) % slides.length;
                showSlide(currentSlide);
            });
            
            nextBtn.addEventListener('click', () => {
                currentSlide = (currentSlide + 1) % slides.length;
                showSlide(currentSlide);
            });
            
            // Boshlang'ich holat
            showSlide(currentSlide);
        });
    };
    
    initSliders();
});

// Reklamani yopish funksiyasi
document.addEventListener('DOMContentLoaded', function() {
    const closeBtn = document.querySelector('.close-ad');
    const adBanner = document.querySelector('.ad-banner');
    
    if (closeBtn && adBanner) {
        closeBtn.addEventListener('click', function() {
            adBanner.style.display = 'none';
            // Navbarni tepaga ko'tarish
            document.querySelector('.navbar').style.top = '0';
            // Cookie yoki localStorage ga saqlash (keyingi safar ko'rsatmaslik uchun)
            localStorage.setItem('adClosed', 'true');
        });
    }
    
    // Agar oldin yopilgan bo'lsa, ko'rsatmaslik
    if (localStorage.getItem('adClosed') === 'true') {
        adBanner.style.display = 'none';
        document.querySelector('.navbar').style.top = '0';
    }
});

document.addEventListener('DOMContentLoaded', function () {
    const mobileMenu = document.querySelector('.mobile-menu');
    const navbar = document.querySelector('.navbar');

    if (mobileMenu && navbar) {
        mobileMenu.addEventListener('click', function () {
            navbar.classList.toggle('active');
            const icon = mobileMenu.querySelector('i');
            icon.classList.toggle('fa-bars');
            icon.classList.toggle('fa-times');
        });

        // Tashqariga bosilganda menyuni yopish
        document.addEventListener('click', function (event) {
            if (!navbar.contains(event.target) &&
                !mobileMenu.contains(event.target) &&
                navbar.classList.contains('active')) {
                navbar.classList.remove('active');
                const icon = mobileMenu.querySelector('i');
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
    }
});
