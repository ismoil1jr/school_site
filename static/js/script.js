document.addEventListener('DOMContentLoaded', () => {
    // Mobile Menu Functionality
    const mobileMenu = document.querySelector('.mobile-menu');
    const mobileNav = document.querySelector('.mobile-nav');

    if (mobileMenu && mobileNav) {
        mobileMenu.addEventListener('click', () => {
            mobileNav.classList.toggle('active');
            const icon = mobileMenu.querySelector('i');
            if (icon) {
                icon.classList.toggle('fa-bars');
                icon.classList.toggle('fa-times');
            }
        });

        const navLinks = document.querySelectorAll('.mobile-nav ul li a');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileNav.classList.remove('active');
                const icon = mobileMenu.querySelector('i');
                if (icon) {
                    icon.classList.add('fa-bars');
                    icon.classList.remove('fa-times');
                }
            });
        });
    }
    document.addEventListener('DOMContentLoaded', () => {
        const mobileMenu = document.querySelector('.mobile-menu');
        const mobileNav = document.querySelector('.mobile-nav');
    
        if (mobileMenu && mobileNav) {
            mobileMenu.addEventListener('click', () => {
                mobileNav.classList.toggle('active');
                mobileMenu.querySelector('i').classList.toggle('fa-bars');
                mobileMenu.querySelector('i').classList.toggle('fa-times');
            });
        }
    
        const navLinks = document.querySelectorAll('.mobile-nav ul li a');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileNav.classList.remove('active');
                mobileMenu.querySelector('i').classList.add('fa-bars');
                mobileMenu.querySelector('i').classList.remove('fa-times');
            });
        });
    
        // Teacher filter functionality
        const filterButtons = document.querySelectorAll('.filter-btn');
        const teacherCards = document.querySelectorAll('.teacher-card');
    
        filterButtons.forEach(button => {
            button.addEventListener('click', () => {
                filterButtons.forEach(btn => btn.classList.remove('active'));
                button.classList.add('active');
    
                const filterValue = button.getAttribute('data-filter');
    
                teacherCards.forEach(card => {
                    if (filterValue === 'all' || card.getAttribute('data-category') === filterValue) {
                        card.style.display = 'flex';
                    } else {
                        card.style.display = 'none';
                    }
                });
            });
        });
    
        // Initialize with 'all' filter
        filterButtons[0].click();
    });
    // News Slider Functionality
    const sliders = document.querySelectorAll('.news-slider');
    sliders.forEach(slider => {
        const images = slider.querySelectorAll('.slider-image');
        const prevButton = slider.querySelector('.slider-nav.prev');
        const nextButton = slider.querySelector('.slider-nav.next');
        let currentIndex = 0;

        function showImage(index) {
            images.forEach(img => img.classList.remove('active'));
            images[index].classList.add('active');
        }

        if (images.length > 1) {
            slider.style.display = 'block';
            prevButton?.addEventListener('click', () => {
                currentIndex = (currentIndex === 0) ? images.length - 1 : currentIndex - 1;
                showImage(currentIndex);
            });

            nextButton?.addEventListener('click', () => {
                currentIndex = (currentIndex === images.length - 1) ? 0 : currentIndex + 1;
                showImage(currentIndex);
            });

            setInterval(() => {
                currentIndex = (currentIndex === images.length - 1) ? 0 : currentIndex + 1;
                showImage(currentIndex);
            }, 5000);
        }
    });

    // News Detail Page Slider
    const detailSlider = document.querySelector('.detail-slider');
    if (detailSlider) {
        const slides = detailSlider.querySelectorAll('.detail-slide');
        const prevButton = detailSlider.querySelector('.slider-nav.prev');
        const nextButton = detailSlider.querySelector('.slider-nav.next');
        const dots = detailSlider.querySelectorAll('.slider-dots .dot');
        let currentIndex = 0;

        function showSlide(index) {
            slides.forEach(slide => slide.classList.remove('active'));
            dots.forEach(dot => dot.classList.remove('active'));
            slides[index].classList.add('active');
            dots[index].classList.add('active');
        }

        if (slides.length > 1) {
            prevButton?.addEventListener('click', () => {
                currentIndex = (currentIndex === 0) ? slides.length - 1 : currentIndex - 1;
                showSlide(currentIndex);
            });

            nextButton?.addEventListener('click', () => {
                currentIndex = (currentIndex === slides.length - 1) ? 0 : currentIndex + 1;
                showSlide(currentIndex);
            });

            dots.forEach((dot, index) => {
                dot.addEventListener('click', () => {
                    currentIndex = index;
                    showSlide(currentIndex);
                });
            });

            setInterval(() => {
                currentIndex = (currentIndex === slides.length - 1) ? 0 : currentIndex + 1;
                showSlide(currentIndex);
            }, 5000);
        }
    }

    // Ad Banner Close Functionality
    const adBanner = document.querySelector('.ad-banner');
    const closeAd = document.querySelector('.close-ad');

    if (adBanner && closeAd) {
        closeAd.addEventListener('click', () => {
            adBanner.style.display = 'none';
            document.querySelector('.header').style.top = '0';
        });
    }
});