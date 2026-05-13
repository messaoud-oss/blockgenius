import sqlite3
import os
import hashlib
import json
import secrets
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any

DB_PATH = os.path.join(os.path.dirname(__file__), "blockgenius.db")

def get_db():
    """Get database connection with row factory."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn

def init_db():
    """Initialize the database and create all tables."""
    conn = get_db()
    cursor = conn.cursor()
    
    # Existing subscribers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Admin users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Posts table (articles + affiliate products)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            slug TEXT NOT NULL UNIQUE,
            content TEXT,
            excerpt TEXT,
            post_type TEXT NOT NULL DEFAULT 'article' CHECK(post_type IN ('article', 'affiliate')),
            image_url TEXT,
            affiliate_link TEXT,
            affiliate_terms TEXT,
            status TEXT NOT NULL DEFAULT 'draft' CHECK(status IN ('draft', 'published')),
            author TEXT DEFAULT 'BlockGenius',
            meta_title TEXT,
            meta_description TEXT,
            og_image TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Add affiliate_terms column if it doesn't exist (migration for existing DBs)
    try:
        cursor.execute("ALTER TABLE posts ADD COLUMN affiliate_terms TEXT")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    # Social links table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS social_links (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            platform TEXT NOT NULL UNIQUE,
            url TEXT NOT NULL,
            icon TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Settings table (privacy policy, about us, etc.)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS settings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT NOT NULL UNIQUE,
            value TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Contact info table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contact_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            info_type TEXT NOT NULL UNIQUE,
            value TEXT NOT NULL,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Features table (dynamic homepage features)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS features (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            icon TEXT NOT NULL DEFAULT '🚀',
            sort_order INTEGER DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('draft', 'published')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Insert default features if not exists
    cursor.execute("SELECT COUNT(*) FROM features")
    if cursor.fetchone()[0] == 0:
        default_features = [
            ("Whale Tracking", "Track movements of major investors and smart liquidity flows in real-time.", "🐋", 1, "published"),
            ("AI Innovation", "Explore AI applications to maximize profits and optimize trading strategies.", "🤖", 2, "published"),
            ("Crypto Security", "Best practices for securing digital wallets and protecting your assets.", "🛡️", 3, "published"),
            ("Gold 314000 Project", "Innovative vision to link cryptocurrencies with gold reserves.", "🥇", 4, "published"),
            ("Utility Focus", "Focus on real utility coins like XLM, XRP, and Hedera with tangible use cases.", "🎯", 5, "published"),
            ("Digital Transformation", "Tech and accounting solutions for businesses transitioning to Web3.", "🏢", 6, "published")
        ]
        for feat in default_features:
            cursor.execute("""
                INSERT INTO features (title, description, icon, sort_order, status)
                VALUES (?, ?, ?, ?, ?)
            """, feat)
    
    # Services/Packages table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS services (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            slug TEXT NOT NULL UNIQUE,
            subtitle TEXT,
            description TEXT,
            features TEXT,
            price TEXT,
            icon TEXT,
            color TEXT,
            sort_order INTEGER DEFAULT 0,
            status TEXT NOT NULL DEFAULT 'published' CHECK(status IN ('draft', 'published')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Add payment_link column if it doesn't exist (migration)
    try:
        cursor.execute("ALTER TABLE services ADD COLUMN payment_link TEXT DEFAULT ''")
    except sqlite3.OperationalError:
        pass  # Column already exists
    
    # Insert default services if not exists
    cursor.execute("SELECT COUNT(*) FROM services")
    if cursor.fetchone()[0] == 0:
        default_services = [
            ("الانطلاقة الذكية", "smart-launch", "انطلق في عالم البلوكتشين بثقة", "باقة مثالية للشركات الناشئة والأفراد الراغبين في دخول عالم العملات الرقمية والبلوكتشين بأقل التكاليف وأعلى كفاءة.", json.dumps(["إنشاء محفظة رقمية آمنة", "استشارة أولية مجانية", "دليل البدء السريع", "دعم فني لمدة شهر", "تقرير أسبوعي عن السوق"]), "$499", "🚀", "neon-blue", 1, "published"),
            ("التحول الرقمي", "digital-transformation", "حوّل أعمالك إلى العصر الرقمي", "باقة شاملة للشركات التي تسعى لدمج تقنية البلوكتشين في عملياتها اليومية وتحقيق التحول الرقمي الكامل.", json.dumps(["تطوير عقود ذكية مخصصة", "دمج أنظمة الدفع بالعملات الرقمية", "تدريب فريق العمل", "استضافة آمنة على البلوكتشين", "دعم فني لمدة 6 أشهر", "تقرير شهري عن الأداء"]), "$2,999", "💎", "neon-purple", 2, "published"),
            ("المستثمر الاستراتيجي", "strategic-investor", "استثمار ذكي في عالم العملات الرقمية", "باقة متقدمة للمستثمرين المحترفين الباحثين عن فرص استثمارية متميزة في العملات الرقمية والمشاريع الناشئة.", json.dumps(["تحليل متقدم للسوق", "إدارة محفظة استثمارية", "وصول حصري للمشاريع الناشئة", "تتبع الحيتان والتدفقات الذكية", "استشارات أسبوعية مع خبراء", "تقرير استثماري شامل شهرياً", "أولوية في العروض الحصرية"]), "$9,999", "👑", "neon-yellow", 3, "published")
        ]
        for svc in default_services:
            cursor.execute("""
                INSERT INTO services (title, slug, subtitle, description, features, price, icon, color, sort_order, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, svc)
    
    # Insert default admin if not exists (username: admin, password: BlockGenius@2026!)
    cursor.execute("SELECT COUNT(*) FROM admins")
    if cursor.fetchone()[0] == 0:
        password_hash = hashlib.sha256("BlockGenius@2026!".encode()).hexdigest()
        cursor.execute("INSERT INTO admins (username, password_hash) VALUES (?, ?)",
                      ("admin", password_hash))
    
    # Insert default social links if not exists
    default_socials = [
        ("youtube", "https://youtube.com/@blockgenius", "📺"),
        ("tiktok", "https://tiktok.com/@blockgenius", "🎵"),
        ("telegram", "https://t.me/blockgenius", "✈️"),
        ("x", "https://x.com/blockgenius", "🐦")
    ]
    for platform, url, icon in default_socials:
        cursor.execute("INSERT OR IGNORE INTO social_links (platform, url, icon) VALUES (?, ?, ?)",
                      (platform, url, icon))
    
    # Insert default settings if not exists
    default_settings = [
        ("privacy_policy", "BlockGenius respects your privacy. This policy explains how we collect, use, and protect your personal information.\n\n## Information We Collect\nWe only collect email addresses that you voluntarily provide through our subscription form.\n\n## How We Use Your Information\nYour email is used solely for sending newsletters and updates about BlockGenius. We never share your information with third parties.\n\n## Data Protection\nWe implement appropriate security measures to protect your personal information against unauthorized access, alteration, or disclosure.\n\n## Contact\nFor any privacy-related questions, please contact us through our website."),
        ("about_us", "BlockGenius is at the forefront of blockchain innovation, combining cutting-edge technology with visionary design to create solutions that empower businesses and individuals worldwide.\n\nOur team of expert developers, cryptographers, and blockchain architects work tirelessly to push the boundaries of what is possible in decentralized technology.\n\n## Our Mission\nTo democratize access to blockchain technology and make it accessible to everyone.\n\n## Our Vision\nA world where decentralized technology empowers every individual and organization to reach their full potential."),
        ("site_name", "BlockGenius"),
        ("site_description", "BlockGenius - Pioneering the future of blockchain technology with innovative solutions."),
        ("footer_text", "All rights reserved.")
    ]
    for key, value in default_settings:
        cursor.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (key, value))
    
    # Insert default contact info if not exists
    default_contacts = [
        ("email", "contact@blockgenius.com"),
        ("phone", "+1 (555) 123-4567"),
        ("address", "123 Blockchain Street, Crypto City, CC 10001"),
        ("facebook", "https://facebook.com/blockgenius"),
        ("whatsapp", "https://wa.me/15551234567")
    ]
    for info_type, value in default_contacts:
        cursor.execute("INSERT OR IGNORE INTO contact_info (info_type, value) VALUES (?, ?)", (info_type, value))
    
    conn.commit()
    conn.close()
    print('Database initialized successfully')

# ===== AUTHENTICATION =====
def verify_admin(username: str, password: str) -> bool:
    """Verify admin credentials."""
    conn = get_db()
    cursor = conn.cursor()
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    cursor.execute("SELECT id FROM admins WHERE username = ? AND password_hash = ?",
                  (username, password_hash))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def change_password(username: str, old_password: str, new_password: str) -> bool:
    """Change admin password."""
    if not verify_admin(username, old_password):
        return False
    conn = get_db()
    cursor = conn.cursor()
    new_hash = hashlib.sha256(new_password.encode()).hexdigest()
    cursor.execute("UPDATE admins SET password_hash = ? WHERE username = ?",
                  (new_hash, username))
    conn.commit()
    conn.close()
    return True

# ===== POSTS MANAGEMENT =====
def get_all_posts(post_type: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
    """Get all posts with optional filters."""
    conn = get_db()
    cursor = conn.cursor()
    query = "SELECT * FROM posts"
    params: List[str] = []
    conditions: List[str] = []
    
    if post_type:
        conditions.append("post_type = ?")
        params.append(post_type)
    if status:
        conditions.append("status = ?")
        params.append(status)
    
    if conditions:
        query += " WHERE " + " AND ".join(conditions)
    
    query += " ORDER BY created_at DESC"
    cursor.execute(query, params)
    posts = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return posts

def get_post(post_id: int) -> Optional[Dict[str, Any]]:
    """Get a single post by ID."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts WHERE id = ?", (post_id,))
    post = cursor.fetchone()
    conn.close()
    return dict(post) if post else None

def get_post_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    """Get a single post by slug."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM posts WHERE slug = ? AND status = 'published'", (slug,))
    post = cursor.fetchone()
    conn.close()
    return dict(post) if post else None

def create_post(title: str, slug: str, content: str = "", excerpt: str = "",
                post_type: str = "article", image_url: str = "",
                affiliate_link: str = "", affiliate_terms: str = "",
                status: str = "draft",
                author: str = "BlockGenius", meta_title: str = "",
                meta_description: str = "", og_image: str = "") -> Optional[int]:
    """Create a new post."""
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO posts (title, slug, content, excerpt, post_type, image_url,
                             affiliate_link, affiliate_terms, status, author, meta_title, meta_description, og_image)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (title, slug, content, excerpt, post_type, image_url,
              affiliate_link, affiliate_terms, status, author, meta_title or title,
              meta_description or (excerpt[:160] if excerpt else title),
              og_image or image_url))
        conn.commit()
        post_id = cursor.lastrowid
        conn.close()
        return post_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def update_post(post_id: int, title: Optional[str] = None, slug: Optional[str] = None,
                content: Optional[str] = None, excerpt: Optional[str] = None,
                post_type: Optional[str] = None, image_url: Optional[str] = None,
                affiliate_link: Optional[str] = None, affiliate_terms: Optional[str] = None,
                status: Optional[str] = None,
                author: Optional[str] = None, meta_title: Optional[str] = None,
                meta_description: Optional[str] = None, og_image: Optional[str] = None) -> bool:
    """Update an existing post."""
    conn = get_db()
    cursor = conn.cursor()
    
    fields: List[str] = []
    values: List[Any] = []
    
    if title is not None:
        fields.append("title = ?")
        values.append(title)
    if slug is not None:
        fields.append("slug = ?")
        values.append(slug)
    if content is not None:
        fields.append("content = ?")
        values.append(content)
    if excerpt is not None:
        fields.append("excerpt = ?")
        values.append(excerpt)
    if post_type is not None:
        fields.append("post_type = ?")
        values.append(post_type)
    if image_url is not None:
        fields.append("image_url = ?")
        values.append(image_url)
    if affiliate_link is not None:
        fields.append("affiliate_link = ?")
        values.append(affiliate_link)
    if affiliate_terms is not None:
        fields.append("affiliate_terms = ?")
        values.append(affiliate_terms)
    if status is not None:
        fields.append("status = ?")
        values.append(status)
    if author is not None:
        fields.append("author = ?")
        values.append(author)
    if meta_title is not None:
        fields.append("meta_title = ?")
        values.append(meta_title)
    if meta_description is not None:
        fields.append("meta_description = ?")
        values.append(meta_description)
    if og_image is not None:
        fields.append("og_image = ?")
        values.append(og_image)
    
    fields.append("updated_at = CURRENT_TIMESTAMP")
    values.append(post_id)
    
    query = f"UPDATE posts SET {', '.join(fields)} WHERE id = ?"
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def delete_post(post_id: int) -> bool:
    """Delete a post."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM posts WHERE id = ?", (post_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# ===== SOCIAL LINKS MANAGEMENT =====
def get_all_social_links() -> List[Dict[str, Any]]:
    """Get all social links."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM social_links ORDER BY platform")
    links = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return links

def update_social_link(platform: str, url: str) -> bool:
    """Update a social link."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE social_links SET url = ?, updated_at = CURRENT_TIMESTAMP WHERE platform = ?
    """, (url, platform))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# ===== SETTINGS MANAGEMENT =====
def get_setting(key: str) -> str:
    """Get a setting value by key. Always returns a string, never None."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
    result = cursor.fetchone()
    conn.close()
    if result and result[0] is not None:
        return str(result[0])
    return ""

def update_setting(key: str, value: str) -> bool:
    """Update a setting."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE settings SET value = ?, updated_at = CURRENT_TIMESTAMP WHERE key = ?
    """, (value, key))
    if cursor.rowcount == 0:
        cursor.execute("INSERT INTO settings (key, value) VALUES (?, ?)", (key, value))
    conn.commit()
    conn.close()
    return True

def get_all_settings() -> Dict[str, str]:
    """Get all settings as a dictionary."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT key, value FROM settings")
    settings: Dict[str, str] = {}
    for row in cursor.fetchall():
        key = row['key'] or ""
        value = row['value'] or ""
        settings[key] = value
    conn.close()
    return settings

# ===== CONTACT INFO MANAGEMENT =====
def get_all_contact_info() -> List[Dict[str, Any]]:
    """Get all contact info."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contact_info")
    contacts = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return contacts

def update_contact_info(info_type: str, value: str) -> bool:
    """Update contact info."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE contact_info SET value = ?, updated_at = CURRENT_TIMESTAMP WHERE info_type = ?
    """, (value, info_type))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# ===== SUBSCRIBERS =====
def save_email(email: str) -> bool:
    """Save an email to the database. Returns True if successful, False if duplicate."""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO subscribers (email) VALUES (?)", (email,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False

def get_all_subscribers() -> List[Dict[str, Any]]:
    """Get all subscribers."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM subscribers ORDER BY subscribed_at DESC")
    subscribers = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return subscribers

def delete_subscriber(subscriber_id: int) -> bool:
    """Delete a subscriber."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM subscribers WHERE id = ?", (subscriber_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# ===== SERVICES MANAGEMENT =====
def get_all_services(status: Optional[str] = None) -> List[Dict[str, Any]]:
    """Get all services with optional status filter."""
    conn = get_db()
    cursor = conn.cursor()
    if status:
        cursor.execute("SELECT * FROM services WHERE status = ? ORDER BY sort_order ASC", (status,))
    else:
        cursor.execute("SELECT * FROM services ORDER BY sort_order ASC")
    services = [dict(row) for row in cursor.fetchall()]
    # Parse features JSON
    for svc in services:
        if svc.get('features'):
            try:
                svc['features'] = json.loads(svc['features'])
            except (json.JSONDecodeError, TypeError):
                svc['features'] = []
        else:
            svc['features'] = []
    conn.close()
    return services

def get_service(service_id: int) -> Optional[Dict[str, Any]]:
    """Get a single service by ID."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services WHERE id = ?", (service_id,))
    svc = cursor.fetchone()
    conn.close()
    if svc:
        svc = dict(svc)
        if svc.get('features'):
            try:
                svc['features'] = json.loads(svc['features'])
            except (json.JSONDecodeError, TypeError):
                svc['features'] = []
        else:
            svc['features'] = []
        return svc
    return None

def get_service_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    """Get a single service by slug."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM services WHERE slug = ? AND status = 'published'", (slug,))
    svc = cursor.fetchone()
    conn.close()
    if svc:
        svc = dict(svc)
        if svc.get('features'):
            try:
                svc['features'] = json.loads(svc['features'])
            except (json.JSONDecodeError, TypeError):
                svc['features'] = []
        else:
            svc['features'] = []
        return svc
    return None

def create_service(title: str, slug: str, subtitle: str = "", description: str = "",
                   features: str = "[]", price: str = "", icon: str = "📦",
                   color: str = "neon-blue", sort_order: int = 0,
                   status: str = "draft") -> Optional[int]:
    """Create a new service."""
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO services (title, slug, subtitle, description, features, price, icon, color, sort_order, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (title, slug, subtitle, description, features, price, icon, color, sort_order, status))
        conn.commit()
        service_id = cursor.lastrowid
        conn.close()
        return service_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def update_service(service_id: int, title: Optional[str] = None, slug: Optional[str] = None,
                   subtitle: Optional[str] = None, description: Optional[str] = None,
                   features: Optional[str] = None, price: Optional[str] = None,
                   icon: Optional[str] = None, color: Optional[str] = None,
                   sort_order: Optional[int] = None, status: Optional[str] = None) -> bool:
    """Update an existing service."""
    conn = get_db()
    cursor = conn.cursor()
    
    fields: List[str] = []
    values: List[Any] = []
    
    if title is not None:
        fields.append("title = ?")
        values.append(title)
    if slug is not None:
        fields.append("slug = ?")
        values.append(slug)
    if subtitle is not None:
        fields.append("subtitle = ?")
        values.append(subtitle)
    if description is not None:
        fields.append("description = ?")
        values.append(description)
    if features is not None:
        fields.append("features = ?")
        values.append(features)
    if price is not None:
        fields.append("price = ?")
        values.append(price)
    if icon is not None:
        fields.append("icon = ?")
        values.append(icon)
    if color is not None:
        fields.append("color = ?")
        values.append(color)
    if sort_order is not None:
        fields.append("sort_order = ?")
        values.append(sort_order)
    if status is not None:
        fields.append("status = ?")
        values.append(status)
    
    fields.append("updated_at = CURRENT_TIMESTAMP")
    values.append(service_id)
    
    query = f"UPDATE services SET {', '.join(fields)} WHERE id = ?"
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def delete_service(service_id: int) -> bool:
    """Delete a service."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM services WHERE id = ?", (service_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

# ===== FEATURES MANAGEMENT =====
def get_all_features(status: Optional[str] = None) -> List[Dict[str, Any]]:
    """Get all features with optional status filter."""
    conn = get_db()
    cursor = conn.cursor()
    if status:
        cursor.execute("SELECT * FROM features WHERE status = ? ORDER BY sort_order ASC", (status,))
    else:
        cursor.execute("SELECT * FROM features ORDER BY sort_order ASC")
    features = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return features

def get_feature(feature_id: int) -> Optional[Dict[str, Any]]:
    """Get a single feature by ID."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM features WHERE id = ?", (feature_id,))
    feat = cursor.fetchone()
    conn.close()
    return dict(feat) if feat else None

def create_feature(title: str, description: str, icon: str = "🚀",
                   sort_order: int = 0, status: str = "published") -> Optional[int]:
    """Create a new feature."""
    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO features (title, description, icon, sort_order, status)
            VALUES (?, ?, ?, ?, ?)
        """, (title, description, icon, sort_order, status))
        conn.commit()
        feature_id = cursor.lastrowid
        conn.close()
        return feature_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def update_feature(feature_id: int, title: Optional[str] = None,
                   description: Optional[str] = None, icon: Optional[str] = None,
                   sort_order: Optional[int] = None, status: Optional[str] = None) -> bool:
    """Update an existing feature."""
    conn = get_db()
    cursor = conn.cursor()
    
    fields: List[str] = []
    values: List[Any] = []
    
    if title is not None:
        fields.append("title = ?")
        values.append(title)
    if description is not None:
        fields.append("description = ?")
        values.append(description)
    if icon is not None:
        fields.append("icon = ?")
        values.append(icon)
    if sort_order is not None:
        fields.append("sort_order = ?")
        values.append(sort_order)
    if status is not None:
        fields.append("status = ?")
        values.append(status)
    
    fields.append("updated_at = CURRENT_TIMESTAMP")
    values.append(feature_id)
    
    query = f"UPDATE features SET {', '.join(fields)} WHERE id = ?"
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

def delete_feature(feature_id: int) -> bool:
    """Delete a feature."""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM features WHERE id = ?", (feature_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0

if __name__ == "__main__":
    init_db()
