// static/js/contact.js
document.addEventListener('DOMContentLoaded', function() {
    // Formani yuborish
    const contactForm = document.getElementById('contactForm');
    const successModal = document.getElementById('successModal');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const closeModalX = document.querySelector('.close-modal');
    
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Bu joyda formani serverga yuborish kodi bo'ladi
            // Bu misolda faqat modal oynani ko'rsatamiz
            successModal.style.display = 'flex';
        });
    }
    
    // Modal oynani yopish
    function closeModal() {
        successModal.style.display = 'none';
    }
    
    if (closeModalBtn) {
        closeModalBtn.addEventListener('click', closeModal);
    }
    
    if (closeModalX) {
        closeModalX.addEventListener('click', closeModal);
    }
    
    // Modal tashqarisiga bosganda yopish
    window.addEventListener('click', function(e) {
        if (e.target === successModal) {
            closeModal();
        }
    });
    
    // Telefon raqam formati
    const phoneInput = document.getElementById('phone');
    if (phoneInput) {
        phoneInput.addEventListener('input', function(e) {
            let value = e.target.value.replace(/\D/g, '');
            
            if (value.length > 0) {
                value = '+' + value;
            }
            
            if (value.length > 4) {
                value = value.substring(0, 4) + ' ' + value.substring(4);
            }
            
            if (value.length > 7) {
                value = value.substring(0, 7) + ' ' + value.substring(7);
            }
            
            if (value.length > 10) {
                value = value.substring(0, 10) + ' ' + value.substring(10);
            }
            
            if (value.length > 13) {
                value = value.substring(0, 13) + ' ' + value.substring(13);
            }
            
            e.target.value = value.substring(0, 17);
        });
    }
});