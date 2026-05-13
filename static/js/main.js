// ===== BlockGenius Main JavaScript =====

// ===== TRANSLATIONS =====
const translations = {
    en: {
        'nav.home': 'Home',
        'nav.features': 'Features',
        'nav.about': 'About',
        'nav.contact': 'Contact',
        'hero.badge': '🚀 Next-Gen Technology',
        'hero.subtitle': 'Pioneering the future of decentralized technology with cutting-edge blockchain solutions',
        'hero.cta': 'Get Started',
        'hero.learn': 'Learn More',
        'features.title': 'Revolutionary Features',
        'features.subtitle': 'Discover what makes BlockGenius the most advanced blockchain platform',
        'features.f1.title': 'Whale Tracking',
        'features.f1.desc': 'Track movements of major investors and smart liquidity flows in real-time.',
        'features.f2.title': 'AI Innovation',
        'features.f2.desc': 'Explore AI applications to maximize profits and optimize trading strategies.',
        'features.f3.title': 'Crypto Security',
        'features.f3.desc': 'Best practices for securing digital wallets and protecting your assets.',
        'features.f4.title': 'Gold 314000 Project',
        'features.f4.desc': 'Innovative vision to link cryptocurrencies with gold reserves.',
        'features.f5.title': 'Utility Focus',
        'features.f5.desc': 'Focus on real utility coins like XLM, XRP, and Hedera with tangible use cases.',
        'features.f6.title': 'Digital Transformation',
        'features.f6.desc': 'Tech and accounting solutions for businesses transitioning to Web3.',
        'updates.title': 'Latest Updates',
        'updates.subtitle': 'Stay informed with the latest news, insights, and updates from BlockGenius',
        'updates.item1.title': 'Whale Tracking Dashboard',
        'updates.item1.desc': 'Real-time monitoring of major crypto whale movements and smart money flows across top exchanges.',
        'updates.item2.title': 'Gold 314000 Integration',
        'updates.item2.desc': 'Groundbreaking project linking blockchain technology with gold reserves for stable digital assets.',
        'updates.item3.title': 'AI Trading Strategies',
        'updates.item3.desc': 'Leverage artificial intelligence to analyze markets and execute profitable trading strategies automatically.',
        'updates.cta': 'View All Updates',
        'about.title': 'About BlockGenius',
        'about.p1': 'BlockGenius is at the forefront of blockchain innovation, combining cutting-edge technology with visionary design to create solutions that empower businesses and individuals worldwide.',
        'about.p2': 'Our team of expert developers, cryptographers, and blockchain architects work tirelessly to push the boundaries of what is possible in decentralized technology.',
        'about.stat1': 'Projects Deployed',
        'about.stat2': 'Active Users',
        'about.stat3': 'Uptime',
        'contact.title': 'Stay Connected',
        'contact.subtitle': 'Subscribe to our newsletter for the latest blockchain insights and updates',
        'contact.placeholder': 'your@email.com',
        'contact.submit': 'Subscribe',
        'contact.success': '✅ Thank you! You have been subscribed successfully.',
        'contact.duplicate': '⚠️ This email is already subscribed.',
        'contact.error': '❌ Please enter a valid email address.',
        'affiliate.title': 'Partner Programs',
        'affiliate.subtitle': 'Recommended tools and services for blockchain enthusiasts',
        'affiliate.item1.title': 'Trading Platform',
        'affiliate.item1.desc': 'Advanced crypto trading with low fees',
        'affiliate.item2.title': 'Hardware Wallet',
        'affiliate.item2.desc': 'Secure your assets with top-rated wallets',
        'affiliate.item3.title': 'Blockchain Course',
        'affiliate.item3.desc': 'Master blockchain development from scratch',
        'affiliate.learn': 'Learn More →',
        'ads.label': '— Advertisement —',
        'ads.placeholder': 'Your Ad Here — Google AdSense',
        'footer.desc': 'Pioneering the future of decentralized technology with innovative blockchain solutions.',
        'footer.links': 'Quick Links',
        'footer.legal': 'Legal',
        'footer.privacy': 'Privacy Policy',
        'footer.terms': 'Terms of Service',
        'footer.cookies': 'Cookie Policy',
        'footer.rights': 'All rights reserved.'
    },
    de: {
        'nav.home': 'Startseite',
        'nav.features': 'Funktionen',
        'nav.about': 'Über uns',
        'nav.contact': 'Kontakt',
        'hero.badge': '🚀 Next-Gen Technologie',
        'hero.subtitle': 'Pionier der Zukunft dezentraler Technologie mit modernsten Blockchain-Lösungen',
        'hero.cta': 'Loslegen',
        'hero.learn': 'Mehr erfahren',
        'features.title': 'Revolutionäre Funktionen',
        'features.subtitle': 'Entdecken Sie, was BlockGenius zur fortschrittlichsten Blockchain-Plattform macht',
        'features.f1.title': 'Whale-Tracking',
        'features.f1.desc': 'Verfolgen Sie Bewegungen großer Investoren und intelligente Liquiditätsströme in Echtzeit.',
        'features.f2.title': 'KI-Innovation',
        'features.f2.desc': 'Entdecken Sie KI-Anwendungen zur Gewinnmaximierung und Optimierung von Handelsstrategien.',
        'features.f3.title': 'Krypto-Sicherheit',
        'features.f3.desc': 'Beste Praktiken zur Sicherung digitaler Wallets und zum Schutz Ihrer Vermögenswerte.',
        'features.f4.title': 'Gold 314000 Projekt',
        'features.f4.desc': 'Innovative Vision zur Verbindung von Kryptowährungen mit Goldreserven.',
        'features.f5.title': 'Utility-Fokus',
        'features.f5.desc': 'Fokus auf echte Utility-Coins wie XLM, XRP und Hedera mit konkreten Anwendungsfällen.',
        'features.f6.title': 'Digitale Transformation',
        'features.f6.desc': 'Technologie- und Buchhaltungslösungen für Unternehmen beim Übergang zu Web3.',
        'updates.title': 'Neueste Updates',
        'updates.subtitle': 'Bleiben Sie informiert mit den neuesten Nachrichten, Einblicken und Updates von BlockGenius',
        'updates.item1.title': 'Whale-Tracking-Dashboard',
        'updates.item1.desc': 'Echtzeit-Überwachung großer Krypto-Wal-Bewegungen und intelligenter Geldflüsse auf Top-Börsen.',
        'updates.item2.title': 'Gold 314000 Integration',
        'updates.item2.desc': 'Bahnbrechendes Projekt zur Verbindung von Blockchain-Technologie mit Goldreserven für stabile digitale Vermögenswerte.',
        'updates.item3.title': 'KI-Handelsstrategien',
        'updates.item3.desc': 'Nutzen Sie künstliche Intelligenz zur Marktanalyse und automatischen Ausführung profitabler Handelsstrategien.',
        'updates.cta': 'Alle Updates anzeigen',
        'about.title': 'Über BlockGenius',
        'about.p1': 'BlockGenius steht an der Spitze der Blockchain-Innovation und verbindet modernste Technologie mit visionärem Design, um Lösungen zu schaffen, die Unternehmen und Einzelpersonen weltweit stärken.',
        'about.p2': 'Unser Team aus erfahrenen Entwicklern, Kryptographen und Blockchain-Architekten arbeitet unermüdlich daran, die Grenzen des Möglichen in der dezentralen Technologie zu erweitern.',
        'about.stat1': 'Projekte eingesetzt',
        'about.stat2': 'Aktive Nutzer',
        'about.stat3': 'Betriebszeit',
        'contact.title': 'Bleiben Sie verbunden',
        'contact.subtitle': 'Abonnieren Sie unseren Newsletter für die neuesten Blockchain-Einblicke und Updates',
        'contact.placeholder': 'ihre@email.de',
        'contact.submit': 'Abonnieren',
        'contact.success': '✅ Vielen Dank! Sie wurden erfolgreich angemeldet.',
        'contact.duplicate': '⚠️ Diese E-Mail ist bereits abonniert.',
        'contact.error': '❌ Bitte geben Sie eine gültige E-Mail-Adresse ein.',
        'affiliate.title': 'Partnerprogramme',
        'affiliate.subtitle': 'Empfohlene Tools und Dienste für Blockchain-Enthusiasten',
        'affiliate.item1.title': 'Handelsplattform',
        'affiliate.item1.desc': 'Fortschrittlicher Krypto-Handel mit niedrigen Gebühren',
        'affiliate.item2.title': 'Hardware-Wallet',
        'affiliate.item2.desc': 'Sichern Sie Ihre Vermögenswerte mit Top-Wallets',
        'affiliate.item3.title': 'Blockchain-Kurs',
        'affiliate.item3.desc': 'Meistern Sie die Blockchain-Entwicklung von Grund auf',
        'affiliate.learn': 'Mehr erfahren →',
        'ads.label': '— Werbung —',
        'ads.placeholder': 'Ihre Anzeige hier — Google AdSense',
        'footer.desc': 'Pionier der Zukunft dezentraler Technologie mit innovativen Blockchain-Lösungen.',
        'footer.links': 'Schnelllinks',
        'footer.legal': 'Rechtliches',
        'footer.privacy': 'Datenschutz',
        'footer.terms': 'Nutzungsbedingungen',
        'footer.cookies': 'Cookie-Richtlinie',
        'footer.rights': 'Alle Rechte vorbehalten.'
    },
    ar: {
        'nav.home': 'الرئيسية',
        'nav.features': 'المميزات',
        'nav.about': 'عن الموقع',
        'nav.contact': 'اتصل بنا',
        'hero.badge': '🚀 تقنية الجيل القادم',
        'hero.subtitle': 'نقود مستقبل التكنولوجيا اللامركزية بحلول بلوكتشين متطورة',
        'hero.cta': 'ابدأ الآن',
        'hero.learn': 'اعرف المزيد',
        'features.title': 'مميزات ثورية',
        'features.subtitle': 'اكتشف ما يجعل BlockGenius أفضل منصة بلوكتشين',
        'features.f1.title': 'تتبع الحيتان',
        'features.f1.desc': 'تتبع تحركات كبار المستثمرين وتدفقات السيولة الذكية في الوقت الفعلي.',
        'features.f2.title': 'ابتكار الذكاء الاصطناعي',
        'features.f2.desc': 'استكشاف تطبيقات الذكاء الاصطناعي لزيادة الأرباح وتحسين استراتيجيات التداول.',
        'features.f3.title': 'أمن العملات الرقمية',
        'features.f3.desc': 'أفضل ممارسات تأمين المحافظ الرقمية وحماية أصولك.',
        'features.f4.title': 'مشروع Gold 314000',
        'features.f4.desc': 'رؤية مبتكرة لربط العملات الرقمية باحتياطيات الذهب.',
        'features.f5.title': 'التركيز على المنفعة',
        'features.f5.desc': 'التركيز على العملات ذات المنفعة الحقيقية مثل XLM و XRP و Hedera.',
        'features.f6.title': 'التحول الرقمي',
        'features.f6.desc': 'حلول تقنية ومحاسبية للشركات في انتقالها إلى Web3.',
        'updates.title': 'آخر التحديثات',
        'updates.subtitle': 'ابق على اطلاع بأحدث الأخبار والرؤى والتحديثات من BlockGenius',
        'updates.item1.title': 'لوحة تتبع الحيتان',
        'updates.item1.desc': 'مراقبة فورية لتحركات الحيتان الرقمية الكبيرة وتدفقات الأموال الذكية عبر أفضل البورصات.',
        'updates.item2.title': 'تكامل Gold 314000',
        'updates.item2.desc': 'مشروع رائد يربط تقنية البلوكتشين باحتياطيات الذهب لأصول رقمية مستقرة.',
        'updates.item3.title': 'استراتيجيات تداول بالذكاء الاصطناعي',
        'updates.item3.desc': 'استفد من الذكاء الاصطناعي لتحليل الأسواق وتنفيذ استراتيجيات تداول مربحة تلقائياً.',
        'updates.cta': 'عرض كل التحديثات',
        'about.title': 'عن BlockGenius',
        'about.p1': 'BlockGenius في طليعة ابتكارات البلوكتشين، تجمع بين التكنولوجيا المتطورة والتصميم الرؤيوي لخلق حلول تمكّن الشركات والأفراد في جميع أنحاء العالم.',
        'about.p2': 'فريقنا من المطورين الخبراء والمشفرين ومهندسي البلوكتشين يعمل بلا كلل لدفع حدود الممكن في التكنولوجيا اللامركزية.',
        'about.stat1': 'مشروع منشور',
        'about.stat2': 'مستخدم نشط',
        'about.stat3': 'وقت تشغيل',
        'contact.title': 'ابق على اتصال',
        'contact.subtitle': 'اشترك في نشرتنا البريدية لأحدث insights وتحديثات البلوكتشين',
        'contact.placeholder': 'بريدك@الإلكتروني.com',
        'contact.submit': 'اشتراك',
        'contact.success': '✅ شكراً لك! تم الاشتراك بنجاح.',
        'contact.duplicate': '⚠️ هذا البريد الإلكتروني مشترك بالفعل.',
        'contact.error': '❌ الرجاء إدخال بريد إلكتروني صحيح.',
        'affiliate.title': 'برامج الشراكة',
        'affiliate.subtitle': 'أدوات وخدمات موصى بها لعشاق البلوكتشين',
        'affiliate.item1.title': 'منصة تداول',
        'affiliate.item1.desc': 'تداول عملات رقمية متقدم برسوم منخفضة',
        'affiliate.item2.title': 'محفظة أجهزة',
        'affiliate.item2.desc': 'احم أصولك بأفضل المحافظ',
        'affiliate.item3.title': 'دورة بلوكتشين',
        'affiliate.item3.desc': 'أتقن تطوير البلوكتشين من الصفر',
        'affiliate.learn': 'اعرف المزيد ←',
        'ads.label': '— إعلان —',
        'ads.placeholder': 'إعلانك هنا — Google AdSense',
        'footer.desc': 'نقود مستقبل التكنولوجيا اللامركزية بحلول بلوكتشين مبتكرة.',
        'footer.links': 'روابط سريعة',
        'footer.legal': 'قانوني',
        'footer.privacy': 'سياسة الخصوصية',
        'footer.terms': 'شروط الخدمة',
        'footer.cookies': 'سياسة الكوكيز',
        'footer.rights': 'جميع الحقوق محفوظة.'
    }
};

// ===== LANGUAGE SWITCHER =====
let currentLang = 'en';

function toggleLangDropdown() {
    const menu = document.getElementById('langMenu');
    const menuMobile = document.getElementById('langMenuMobile');
    if (menu) menu.classList.toggle('hidden');
    if (menuMobile) menuMobile.classList.toggle('hidden');
}

function switchLang(lang) {
    currentLang = lang;
    
    // Update dropdown button text
    const langLabels = { en: 'EN', de: 'DE', ar: 'AR' };
    const currentLangEl = document.getElementById('currentLang');
    if (currentLangEl) currentLangEl.textContent = langLabels[lang] || 'EN';
    
    // Update active state on dropdown options
    document.querySelectorAll('.lang-option').forEach(opt => {
        opt.classList.toggle('active', opt.dataset.lang === lang);
    });
    
    // Update all translatable elements
    document.querySelectorAll('[data-i18n]').forEach(el => {
        const key = el.dataset.i18n;
        if (translations[lang] && translations[lang][key]) {
            el.textContent = translations[lang][key];
        }
    });
    
    // Update placeholders
    document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
        const key = el.dataset.i18nPlaceholder;
        if (translations[lang] && translations[lang][key]) {
            el.placeholder = translations[lang][key];
        }
    });
    
    // Handle RTL for Arabic
    if (lang === 'ar') {
        document.documentElement.setAttribute('dir', 'rtl');
        document.documentElement.setAttribute('lang', 'ar');
    } else {
        document.documentElement.setAttribute('dir', 'ltr');
        document.documentElement.setAttribute('lang', lang);
    }
    
    // Close dropdowns
    const menu = document.getElementById('langMenu');
    const menuMobile = document.getElementById('langMenuMobile');
    if (menu) menu.classList.add('hidden');
    if (menuMobile) menuMobile.classList.add('hidden');
    
    // Save preference
    localStorage.setItem('blockgenius_lang', lang);
}

// Close language dropdown when clicking outside
document.addEventListener('click', function(e) {
    const dropdowns = document.querySelectorAll('.lang-dropdown');
    dropdowns.forEach(dropdown => {
        if (!dropdown.contains(e.target)) {
            const menu = dropdown.querySelector('#langMenu, #langMenuMobile');
            if (menu) menu.classList.add('hidden');
        }
    });
});

// ===== MOBILE MENU =====
function toggleMobileMenu() {
    const menu = document.getElementById('mobileMenu');
    menu.classList.toggle('hidden');
}

// Close mobile menu on link click
document.querySelectorAll('#mobileMenu a').forEach(link => {
    link.addEventListener('click', () => {
        document.getElementById('mobileMenu').classList.add('hidden');
    });
});

// ===== EMAIL VALIDATION (Security) =====
function validateEmail(email) {
    // RFC 5322 simplified email regex
    const emailRegex = /^[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$/;
    
    // Additional security checks
    if (!email || email.length > 254) return false;
    if (email.includes('..') || email.startsWith('.') || email.endsWith('.')) return false;
    if (email.includes('--') || email.startsWith('-') || email.endsWith('-')) return false;
    
    return emailRegex.test(email);
}

// Sanitize email input (prevent XSS)
function sanitizeEmail(email) {
    return email
        .replace(/</g, '<')
        .replace(/>/g, '>')
        .replace(/"/g, '"')
        .replace(/'/g, '&#x27;')
        .replace(/\//g, '&#x2F;')
        .trim()
        .toLowerCase();
}

// ===== SUBSCRIBE FORM =====
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('subscribeForm');
    const emailInput = document.getElementById('emailInput');
    const formMessage = document.getElementById('formMessage');
    
    // Load saved language preference
    const savedLang = localStorage.getItem('blockgenius_lang');
    if (savedLang && translations[savedLang]) {
        switchLang(savedLang);
    }
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const rawEmail = emailInput.value;
        const email = sanitizeEmail(rawEmail);
        
        // Client-side validation
        if (!validateEmail(email)) {
            formMessage.className = 'mt-4 text-center text-sm text-red-400';
            formMessage.textContent = translations[currentLang]['contact.error'];
            formMessage.classList.remove('hidden');
            return;
        }
        
        // Show loading state
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.textContent;
        submitBtn.textContent = '...';
        submitBtn.disabled = true;
        
        try {
            const response = await fetch('/subscribe', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ email: email })
            });
            
            const data = await response.json();
            
            if (data.status === 'success') {
                formMessage.className = 'mt-4 text-center text-sm text-neon-green';
                formMessage.textContent = translations[currentLang]['contact.success'];
                emailInput.value = '';
            } else if (data.status === 'duplicate') {
                formMessage.className = 'mt-4 text-center text-sm text-yellow-400';
                formMessage.textContent = translations[currentLang]['contact.duplicate'];
            } else {
                formMessage.className = 'mt-4 text-center text-sm text-red-400';
                formMessage.textContent = translations[currentLang]['contact.error'];
            }
        } catch (error) {
            formMessage.className = 'mt-4 text-center text-sm text-red-400';
            formMessage.textContent = translations[currentLang]['contact.error'];
        }
        
        formMessage.classList.remove('hidden');
        submitBtn.textContent = originalText;
        submitBtn.disabled = false;
        
        // Auto-hide message after 5 seconds
        setTimeout(() => {
            formMessage.classList.add('hidden');
        }, 5000);
    });
    
    // Real-time validation feedback
    emailInput.addEventListener('input', function() {
        if (this.value.length > 0) {
            if (validateEmail(this.value)) {
                this.className = 'flex-1 px-6 py-4 bg-gray-900 border border-neon-green/50 rounded-xl focus:border-neon-green focus:ring-2 focus:ring-neon-green/20 outline-none transition-all text-white placeholder-gray-600';
            } else {
                this.className = 'flex-1 px-6 py-4 bg-gray-900 border border-red-500/50 rounded-xl focus:border-red-500 focus:ring-2 focus:ring-red-500/20 outline-none transition-all text-white placeholder-gray-600';
            }
        } else {
            this.className = 'flex-1 px-6 py-4 bg-gray-900 border border-gray-800 rounded-xl focus:border-neon-blue focus:ring-2 focus:ring-neon-blue/20 outline-none transition-all text-white placeholder-gray-600';
        }
    });
});

// ===== HERO TICKER =====
let tickerData = null;
let tickerInterval = null;

function formatTickerPrice(price) {
    if (price >= 1000) return '$' + price.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    if (price >= 1) return '$' + price.toFixed(4);
    return '$' + price.toFixed(6);
}

function formatTickerChange(change) {
    const sign = change >= 0 ? '+' : '';
    return sign + change.toFixed(2) + '%';
}

function buildTickerHTML(data) {
    const prices = data.prices || [];
    const news = data.news || [];
    let html = '';

    // Duplicate the content for seamless infinite scroll
    for (let dup = 0; dup < 2; dup++) {
        // Crypto Prices
        prices.forEach(coin => {
            const changeClass = coin.change_24h >= 0 ? 'positive' : 'negative';
            const changeIcon = coin.change_24h >= 0 ? '▲' : '▼';
            html += '<div class="ticker-item">';
            html += '<span class="ticker-symbol">' + coin.symbol + '</span>';
            html += '<span class="ticker-price">' + formatTickerPrice(coin.price) + '</span>';
            html += '<span class="ticker-change ' + changeClass + '">' + changeIcon + ' ' + formatTickerChange(coin.change_24h) + '</span>';
            html += '</div>';
        });

        // Separator between prices and news
        html += '<div class="ticker-separator">✦</div>';

        // News Headlines
        news.forEach(item => {
            const url = item.url && item.url !== '#' ? item.url : '#';
            const target = item.url && item.url !== '#' ? ' target="_blank" rel="noopener noreferrer"' : '';
            html += '<div class="ticker-news">';
            html += '<span class="ticker-news-icon">📰</span>';
            html += '<a href="' + url + '"' + target + ' class="ticker-news-title">' + item.title + '</a>';
            html += '<span class="ticker-news-source">' + item.source + '</span>';
            html += '</div>';
        });

        // Final separator
        html += '<div class="ticker-separator">✦</div>';
    }

    return html;
}

async function fetchTickerData(lang) {
    try {
        const response = await fetch('/api/ticker?lang=' + (lang || 'en'));
        if (!response.ok) throw new Error('Failed to fetch ticker data');
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('[Ticker] Fetch error:', error);
        return null;
    }
}

function updateTicker(lang) {
    const track = document.getElementById('tickerTrack');
    if (!track) return;

    fetchTickerData(lang).then(data => {
        if (data && data.prices && data.prices.length > 0) {
            tickerData = data;
            const html = buildTickerHTML(data);
            track.innerHTML = html;
            // Apply scrolling animation
            track.classList.add('ticker-scrolling');
        }
    });
}

// Initialize ticker on page load
document.addEventListener('DOMContentLoaded', function() {
    // Initial ticker load
    const savedLang = localStorage.getItem('blockgenius_lang') || 'en';
    updateTicker(savedLang);

    // Refresh ticker every 5 seconds for near real-time updates
    tickerInterval = setInterval(function() {
        const currentLang = localStorage.getItem('blockgenius_lang') || 'en';
        updateTicker(currentLang);
    }, 5000);
});

// ===== NEWSLETTER MODAL =====
function openNewsletterModal() {
    const modal = document.getElementById('newsletterModal');
    if (modal) modal.classList.remove('hidden');
}

function closeNewsletterModal() {
    const modal = document.getElementById('newsletterModal');
    if (modal) modal.classList.add('hidden');
}

// Close modal on outside click
document.addEventListener('DOMContentLoaded', function() {
    const modal = document.getElementById('newsletterModal');
    if (modal) {
        modal.addEventListener('click', function(e) {
            if (e.target === this) {
                closeNewsletterModal();
            }
        });
    }

    // Modal subscribe form
    const modalForm = document.getElementById('modalSubscribeForm');
    if (modalForm) {
        modalForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            const emailInput = document.getElementById('modalEmail');
            const email = sanitizeEmail(emailInput.value);
            
            if (!validateEmail(email)) {
                alert('Please enter a valid email address.');
                return;
            }
            
            const submitBtn = modalForm.querySelector('button[type="submit"]');
            const originalText = submitBtn.textContent;
            submitBtn.textContent = '⏳ Subscribing...';
            submitBtn.disabled = true;
            
            try {
                const response = await fetch('/subscribe', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ email: email })
                });
                const data = await response.json();
                
                if (data.status === 'success') {
                    // Close modal and redirect to services
                    closeNewsletterModal();
                    window.location.href = '/services';
                } else if (data.status === 'duplicate') {
                    alert('This email is already subscribed!');
                    closeNewsletterModal();
                    window.location.href = '/services';
                } else {
                    alert('Something went wrong. Please try again.');
                }
            } catch (error) {
                alert('Network error. Please try again.');
            }
            
            submitBtn.textContent = originalText;
            submitBtn.disabled = false;
        });
    }
});

// Override switchLang to also update ticker when language changes
const originalSwitchLang = window.switchLang;
window.switchLang = function(lang) {
    // Call original switchLang function
    if (typeof originalSwitchLang === 'function') {
        originalSwitchLang(lang);
    } else {
        // Fallback if original wasn't defined yet
        currentLang = lang;
        const langLabels = { en: 'EN', de: 'DE', ar: 'AR' };
        const currentLangEl = document.getElementById('currentLang');
        if (currentLangEl) currentLangEl.textContent = langLabels[lang] || 'EN';
        document.querySelectorAll('.lang-option').forEach(opt => {
            opt.classList.toggle('active', opt.dataset.lang === lang);
        });
        document.querySelectorAll('[data-i18n]').forEach(el => {
            const key = el.dataset.i18n;
            if (translations[lang] && translations[lang][key]) {
                el.textContent = translations[lang][key];
            }
        });
        document.querySelectorAll('[data-i18n-placeholder]').forEach(el => {
            const key = el.dataset.i18nPlaceholder;
            if (translations[lang] && translations[lang][key]) {
                el.placeholder = translations[lang][key];
            }
        });
        if (lang === 'ar') {
            document.documentElement.setAttribute('dir', 'rtl');
            document.documentElement.setAttribute('lang', 'ar');
        } else {
            document.documentElement.setAttribute('dir', 'ltr');
            document.documentElement.setAttribute('lang', lang);
        }
        const menu = document.getElementById('langMenu');
        const menuMobile = document.getElementById('langMenuMobile');
        if (menu) menu.classList.add('hidden');
        if (menuMobile) menuMobile.classList.add('hidden');
        localStorage.setItem('blockgenius_lang', lang);
    }

    // Update ticker with new language
    updateTicker(lang);
};
