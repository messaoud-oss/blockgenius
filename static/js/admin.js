// ===== BlockGenius Admin Panel JavaScript =====

// ===== TAB SYSTEM =====
function switchTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Show selected tab
    const selectedTab = document.getElementById(`tab-${tabName}`);
    if (selectedTab) {
        selectedTab.classList.add('active');
    }
    
    // Update sidebar links
    document.querySelectorAll('.tab-link').forEach(link => {
        link.classList.remove('active');
        if (link.dataset.tab === tabName) {
            link.classList.add('active');
        }
    });
    
    // Update URL hash
    window.location.hash = tabName;
    
    // Close mobile sidebar
    const sidebar = document.getElementById('sidebar');
    if (sidebar && window.innerWidth < 768) {
        sidebar.classList.remove('open');
    }
}

// ===== SIDEBAR TOGGLE (Mobile) =====
function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    sidebar.classList.toggle('open');
}

// ===== LOAD TAB FROM URL HASH =====
document.addEventListener('DOMContentLoaded', function() {
    const hash = window.location.hash.replace('#', '');
    if (hash && document.getElementById(`tab-${hash}`)) {
        switchTab(hash);
    }
    
    // Close sidebar on outside click (mobile)
    document.addEventListener('click', function(e) {
        const sidebar = document.getElementById('sidebar');
        const toggleBtn = document.querySelector('[onclick="toggleSidebar()"]');
        if (window.innerWidth < 768 && 
            sidebar && 
            !sidebar.contains(e.target) && 
            toggleBtn && 
            !toggleBtn.contains(e.target)) {
            sidebar.classList.remove('open');
        }
    });
});

// ===== FORM VALIDATION =====
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        const submitBtn = this.querySelector('button[type="submit"]');
        if (submitBtn) {
            submitBtn.classList.add('btn-loading');
            submitBtn.innerHTML = '⏳ Processing...';
        }
    });
});

// ===== CONFIRM DIALOGUES =====
function confirmDelete(message) {
    return confirm(message || 'Are you sure you want to delete this?');
}

// ===== AFFILIATE TERMS TOGGLE =====
document.addEventListener('DOMContentLoaded', function() {
    const postTypeSelect = document.querySelector('select[name="post_type"]');
    const affiliateTermsSection = document.getElementById('affiliateTermsSection');
    
    if (postTypeSelect && affiliateTermsSection) {
        function toggleAffiliateTerms() {
            if (postTypeSelect.value === 'affiliate') {
                affiliateTermsSection.classList.remove('hidden');
            } else {
                affiliateTermsSection.classList.add('hidden');
            }
        }
        postTypeSelect.addEventListener('change', toggleAffiliateTerms);
        toggleAffiliateTerms();
    }
});

// ===== AUTO-HIDE MESSAGES =====
document.addEventListener('DOMContentLoaded', function() {
    const messages = document.querySelectorAll('.animate-fadeIn');
    messages.forEach(msg => {
        setTimeout(() => {
            msg.style.transition = 'opacity 0.5s ease';
            msg.style.opacity = '0';
            setTimeout(() => msg.remove(), 500);
        }, 5000);
    });
});

// ===== KEYBOARD SHORTCUTS =====
document.addEventListener('keydown', function(e) {
    // Ctrl+1 through Ctrl+7 for tabs
    if (e.ctrlKey && e.key >= '1' && e.key <= '7') {
        e.preventDefault();
        const tabs = ['overview', 'posts', 'social', 'settings', 'contact', 'subscribers', 'security'];
        const index = parseInt(e.key) - 1;
        if (tabs[index]) {
            switchTab(tabs[index]);
        }
    }
});

console.log('🚀 BlockGenius Admin Panel loaded');
console.log('💡 Tip: Use Ctrl+1 through Ctrl+7 to switch tabs');
