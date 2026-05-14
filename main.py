from fastapi import FastAPI, Request, HTTPException, Depends, Form, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, field_validator
import re
import os
import json
import hashlib
import secrets
from datetime import datetime, timedelta
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from database import (init_db, save_email, verify_admin, change_password,
                      get_all_posts, get_post, get_post_by_slug, create_post,
                      update_post, delete_post, get_all_social_links,
                      update_social_link, get_setting, update_setting,
                      get_all_settings, get_all_contact_info,
                      update_contact_info, get_all_subscribers, delete_subscriber,
                      get_all_services, get_service, get_service_by_slug,
                      create_service, update_service, delete_service,
                      get_all_features, get_feature, create_feature,
                      update_feature, delete_feature)
from ticker_service import get_ticker_data

# Get the base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Initialize database on startup
init_db()

app = FastAPI(title="BlockGenius")

# Mount static files with absolute path
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

# Setup templates with absolute path
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# ===== CONFIGURATION =====
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "BlockGenius@2026!")
SESSION_SECRET = secrets.token_hex(32)

# ===== HIDDEN ADMIN CONFIG =====
# Secret admin path - change this to your preferred secret URL
ADMIN_SECRET_PATH = "bg-management-gate-2026"
# Secret access key required as query parameter
ADMIN_ACCESS_KEY = "granted"

# ===== HELPER FUNCTIONS =====
def generate_slug(title: str) -> str:
    """Generate a URL-friendly slug from a title."""
    slug = title.lower()
    # Replace spaces and special chars
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[-\s]+', '-', slug)
    slug = slug.strip('-')
    return slug

def check_admin_session(request: Request):
    """Check if user has valid admin session."""
    session = request.cookies.get("admin_session")
    if not session:
        return False
    try:
        data = json.loads(session)
        if data.get("username") == ADMIN_USERNAME and data.get("expires", 0) > datetime.now().timestamp():
            return True
    except:
        pass
    return False

def check_admin_access(request: Request) -> bool:
    """Check if the request has the secret access key."""
    return request.query_params.get("access") == ADMIN_ACCESS_KEY

def create_session() -> str:
    """Create a new admin session token."""
    session = {
        "username": ADMIN_USERNAME,
        "expires": (datetime.now() + timedelta(hours=1)).timestamp(),  # 1 hour session
        "token": secrets.token_hex(16)
    }
    return json.dumps(session)

# ===== EMAIL VALIDATION MODEL =====
class EmailRequest(BaseModel):
    email: str

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        email_regex = r'^[a-zA-Z0-9.!#$%&' + "'" + r'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$'
        
        if not v or len(v) > 254:
            raise ValueError('Invalid email length')
        
        if not re.match(email_regex, v):
            raise ValueError('Invalid email format')
        
        if any(char in v for char in ['<', '>', '"', "'", ';', '--', '/*', '*/']):
            raise ValueError('Invalid characters in email')
        
        return v.lower().strip()

# ===== PUBLIC ROUTES =====
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Serve the main landing page with dynamic data."""
    settings = get_all_settings()
    social_links = get_all_social_links()
    contact_info = get_all_contact_info()
    posts = get_all_posts(post_type="article", status="published")
    affiliate_products = get_all_posts(post_type="affiliate", status="published")
    features = get_all_features(status="published")
    
    template = templates.get_template("index.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        social_links=social_links,
        contact_info=contact_info,
        features=features,
        posts=posts[:3],  # Latest 3 articles
        affiliate_products=affiliate_products[:3]  # Latest 3 affiliate products
    ))

@app.post("/subscribe")
async def subscribe(email_req: EmailRequest):
    """Handle email subscription."""
    try:
        success = save_email(email_req.email)
        if success:
            return JSONResponse(
                content={"status": "success", "message": "Email subscribed successfully"},
                status_code=200
            )
        else:
            return JSONResponse(
                content={"status": "duplicate", "message": "Email already subscribed"},
                status_code=200
            )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={"status": "error", "message": "Internal server error"}
        )

@app.get("/privacy", response_class=HTMLResponse)
async def privacy_policy(request: Request):
    """Serve Privacy Policy page with dynamic content."""
    settings = get_all_settings()
    privacy_content = get_setting("privacy_policy") or "Our Privacy Policy is being updated. Please check back later."
    template = templates.get_template("privacy.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        privacy_content=privacy_content
    ))

@app.get("/terms", response_class=HTMLResponse)
async def terms_of_service(request: Request):
    """Serve Terms of Service page."""
    settings = get_all_settings()
    template = templates.get_template("terms.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings
    ))

@app.get("/cookies", response_class=HTMLResponse)
async def cookie_policy(request: Request):
    """Serve Cookie Policy page."""
    template = templates.get_template("cookies.html")
    return HTMLResponse(content=template.render(request=request))

@app.get("/about", response_class=HTMLResponse)
async def about_page(request: Request):
    """Serve About Us page with dynamic content."""
    settings = get_all_settings()
    about_content = get_setting("about_us") or "BlockGenius is at the forefront of blockchain innovation, combining cutting-edge technology with visionary design to create solutions that empower businesses and individuals worldwide."
    template = templates.get_template("about.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        about_content=about_content
    ))

@app.get("/contact", response_class=HTMLResponse)
async def contact_page(request: Request):
    """Serve Contact page with dynamic info."""
    settings = get_all_settings()
    contact_info = get_all_contact_info()
    social_links = get_all_social_links()
    template = templates.get_template("contact.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        contact_info=contact_info,
        social_links=social_links
    ))

@app.get("/blog", response_class=HTMLResponse)
async def blog_list(request: Request):
    """Serve blog listing page."""
    settings = get_all_settings()
    posts = get_all_posts(post_type="article", status="published")
    template = templates.get_template("blog.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        posts=posts
    ))

@app.get("/blog/{slug}", response_class=HTMLResponse)
async def blog_post(request: Request, slug: str):
    """Serve individual blog post."""
    settings = get_all_settings()
    post = get_post_by_slug(slug)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    template = templates.get_template("post.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        post=post
    ))

# ===== HIDDEN ADMIN ROUTES (Secret Path) =====
ADMIN_PREFIX = f"/{ADMIN_SECRET_PATH}"

@app.get(f"{ADMIN_PREFIX}/login", response_class=HTMLResponse)
async def admin_login_page(request: Request):
    """Serve admin login page - requires secret access key."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}", status_code=303)
    template = templates.get_template("admin/login.html")
    return HTMLResponse(content=template.render(request=request, admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY))

@app.post(f"{ADMIN_PREFIX}/login")
async def admin_login(request: Request, username: str = Form(...), password: str = Form(...)):
    """Handle admin login."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if verify_admin(username, password):
        session = create_session()
        response = RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}", status_code=303)
        response.set_cookie(
            key="admin_session",
            value=session,
            httponly=True,
            secure=False,
            samesite="lax",
            max_age=3600  # 1 hour
        )
        return response
    template = templates.get_template("admin/login.html")
    return HTMLResponse(content=template.render(
        request=request,
        error="Invalid username or password",
        admin_prefix=ADMIN_PREFIX,
        access_key=ADMIN_ACCESS_KEY
    ))

@app.get(f"{ADMIN_PREFIX}/logout")
async def admin_logout():
    """Handle admin logout - kills session completely."""
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("admin_session")
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

@app.get(f"{ADMIN_PREFIX}", response_class=HTMLResponse)
async def admin_dashboard(request: Request):
    """Serve admin dashboard."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    posts = get_all_posts()
    subscribers = get_all_subscribers()
    social_links = get_all_social_links()
    settings = get_all_settings()
    contact_info = get_all_contact_info()
    
    template = templates.get_template("admin/dashboard.html")
    return HTMLResponse(content=template.render(
        request=request,
        posts=posts,
        subscribers=subscribers,
        social_links=social_links,
        settings=settings,
        contact_info=contact_info,
        admin_prefix=ADMIN_PREFIX,
        access_key=ADMIN_ACCESS_KEY,
        stats={
            "total_posts": len(posts),
            "published_posts": len([p for p in posts if str(p.get('status', '') or '') == 'published']),
            "draft_posts": len([p for p in posts if str(p.get('status', '') or '') == 'draft']),
            "total_subscribers": len(subscribers),
            "total_articles": len([p for p in posts if str(p.get('post_type', '') or '') == 'article']),
            "total_affiliates": len([p for p in posts if str(p.get('post_type', '') or '') == 'affiliate'])
        }
    ))

# ===== ADMIN: POSTS MANAGEMENT =====
@app.get(f"{ADMIN_PREFIX}/posts", response_class=HTMLResponse)
async def admin_posts(request: Request, post_type: Optional[str] = None, status: Optional[str] = None):
    """Serve posts management page."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    # Fix: Ensure post_type and status are never None to prevent template errors
    post_type = str(post_type or "")
    status = str(status or "")
    posts = get_all_posts(post_type=post_type if post_type else None, status=status if status else None)
    template = templates.get_template("admin/posts.html")
    return HTMLResponse(content=template.render(
        request=request,
        posts=posts,
        current_type=post_type,
        current_status=status,
        admin_prefix=ADMIN_PREFIX,
        access_key=ADMIN_ACCESS_KEY
    ))

@app.get(f"{ADMIN_PREFIX}/posts/new", response_class=HTMLResponse)
async def admin_new_post(request: Request):
    """Serve new post form."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    template = templates.get_template("admin/post_form.html")
    return HTMLResponse(content=template.render(request=request, post=None, admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY))

@app.post(f"{ADMIN_PREFIX}/posts/new")
async def admin_create_post(
    request: Request,
    title: str = Form(...),
    content: str = Form(""),
    excerpt: str = Form(""),
    post_type: str = Form("article"),
    image_url: str = Form(""),
    affiliate_link: str = Form(""),
    affiliate_terms: str = Form(""),
    status: str = Form("draft"),
    author: str = Form("BlockGenius"),
    meta_title: str = Form(""),
    meta_description: str = Form(""),
    og_image: str = Form("")
):
    """Create a new post."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    slug = generate_slug(title)
    
    base_slug = slug
    counter = 1
    while get_post_by_slug(slug):
        slug = f"{base_slug}-{counter}"
        counter += 1
    
    post_id = create_post(
        title=title, slug=slug, content=content, excerpt=excerpt,
        post_type=post_type, image_url=image_url, affiliate_link=affiliate_link,
        affiliate_terms=affiliate_terms,
        status=status, author=author, meta_title=meta_title,
        meta_description=meta_description, og_image=og_image
    )
    
    if post_id:
        return RedirectResponse(url=f"{ADMIN_PREFIX}/posts/edit/{post_id}?access={ADMIN_ACCESS_KEY}&success=created", status_code=303)
    else:
        template = templates.get_template("admin/post_form.html")
        return HTMLResponse(content=template.render(
            request=request, post=None, error="Failed to create post. Slug may already exist.",
            admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY
        ))

@app.get(f"{ADMIN_PREFIX}/posts/edit/{{post_id}}", response_class=HTMLResponse)
async def admin_edit_post(request: Request, post_id: int):
    """Serve edit post form."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    post = get_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    template = templates.get_template("admin/post_form.html")
    return HTMLResponse(content=template.render(
        request=request, post=post,
        success=request.query_params.get("success"),
        admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY
    ))

@app.post(f"{ADMIN_PREFIX}/posts/edit/{{post_id}}")
async def admin_update_post(
    request: Request,
    post_id: int,
    title: str = Form(...),
    content: str = Form(""),
    excerpt: str = Form(""),
    post_type: str = Form("article"),
    image_url: str = Form(""),
    affiliate_link: str = Form(""),
    affiliate_terms: str = Form(""),
    status: str = Form("draft"),
    author: str = Form("BlockGenius"),
    meta_title: str = Form(""),
    meta_description: str = Form(""),
    og_image: str = Form("")
):
    """Update a post."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    slug = generate_slug(title)
    
    update_post(
        post_id=post_id, title=title, slug=slug, content=content,
        excerpt=excerpt, post_type=post_type, image_url=image_url,
        affiliate_link=affiliate_link, affiliate_terms=affiliate_terms,
        status=status, author=author,
        meta_title=meta_title, meta_description=meta_description, og_image=og_image
    )
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}/posts/edit/{post_id}?access={ADMIN_ACCESS_KEY}&success=updated", status_code=303)

@app.post(f"{ADMIN_PREFIX}/posts/delete/{{post_id}}")
async def admin_delete_post(request: Request, post_id: int):
    """Delete a post."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    delete_post(post_id)
    return RedirectResponse(url=f"{ADMIN_PREFIX}/posts?access={ADMIN_ACCESS_KEY}&success=deleted", status_code=303)

# ===== ADMIN: SOCIAL LINKS =====
@app.post(f"{ADMIN_PREFIX}/social/update")
async def admin_update_social(request: Request):
    """Update all social links at once."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    form_data = await request.form()
    for field_name, field_value in form_data.multi_items():
        if field_name.startswith("url_"):
            platform = field_name[4:]  # Remove "url_" prefix to get platform name
            url = str(field_value)  # Convert to string (form values can be UploadFile | str)
            update_social_link(platform, url)
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=social&success=updated", status_code=303)

# ===== ADMIN: SETTINGS =====
@app.post(f"{ADMIN_PREFIX}/settings/update")
async def admin_update_settings(
    request: Request,
    privacy_policy: str = Form(""),
    about_us: str = Form(""),
    site_name: str = Form("BlockGenius"),
    site_description: str = Form(""),
    footer_text: str = Form("")
):
    """Update site settings."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    update_setting("privacy_policy", privacy_policy)
    update_setting("about_us", about_us)
    update_setting("site_name", site_name)
    update_setting("site_description", site_description)
    update_setting("footer_text", footer_text)
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=settings&success=updated", status_code=303)

# ===== ADMIN: CONTACT INFO =====
@app.post(f"{ADMIN_PREFIX}/contact/update")
async def admin_update_contact(
    request: Request,
    email: str = Form(""),
    phone: str = Form(""),
    address: str = Form(""),
    facebook: str = Form(""),
    whatsapp: str = Form("")
):
    """Update contact information including social media."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    update_contact_info("email", email)
    update_contact_info("phone", phone)
    update_contact_info("address", address)
    update_contact_info("facebook", facebook)
    update_contact_info("whatsapp", whatsapp)
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=contact&success=updated", status_code=303)

# ===== ADMIN: SUBSCRIBERS =====
@app.post(f"{ADMIN_PREFIX}/subscribers/delete/{{subscriber_id}}")
async def admin_delete_subscriber(request: Request, subscriber_id: int):
    """Delete a subscriber."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    delete_subscriber(subscriber_id)
    return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=subscribers&success=deleted", status_code=303)

# ===== ADMIN: PASSWORD CHANGE =====
@app.post(f"{ADMIN_PREFIX}/change-password")
async def admin_change_password(
    request: Request,
    current_password: str = Form(...),
    new_password: str = Form(...),
    confirm_password: str = Form(...)
):
    """Change admin password."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    if new_password != confirm_password:
        return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=security&error=passwords_dont_match", status_code=303)
    
    if len(new_password) < 8:
        return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=security&error=password_too_short", status_code=303)
    
    if change_password(ADMIN_USERNAME, current_password, new_password):
        return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=security&success=password_changed", status_code=303)
    else:
        return RedirectResponse(url=f"{ADMIN_PREFIX}?access={ADMIN_ACCESS_KEY}&tab=security&error=wrong_password", status_code=303)

# ===== SERVICES PAGE =====
@app.get("/services", response_class=HTMLResponse)
async def services_page(request: Request):
    """Serve Services page with dynamic packages."""
    settings = get_all_settings()
    services = get_all_services(status="published")
    template = templates.get_template("services.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings,
        services=services
    ))

# ===== ADMIN: SERVICES MANAGEMENT =====
@app.get(f"{ADMIN_PREFIX}/services", response_class=HTMLResponse)
async def admin_services(request: Request):
    """Serve services management page."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    services = get_all_services()
    template = templates.get_template("admin/services.html")
    return HTMLResponse(content=template.render(
        request=request,
        services=services,
        admin_prefix=ADMIN_PREFIX,
        access_key=ADMIN_ACCESS_KEY
    ))

@app.get(f"{ADMIN_PREFIX}/services/new", response_class=HTMLResponse)
async def admin_new_service(request: Request):
    """Serve new service form."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    template = templates.get_template("admin/service_form.html")
    return HTMLResponse(content=template.render(request=request, service=None, admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY))

@app.post(f"{ADMIN_PREFIX}/services/new")
async def admin_create_service(
    request: Request,
    title: str = Form(...),
    subtitle: str = Form(""),
    description: str = Form(""),
    features: str = Form(""),
    price: str = Form(""),
    icon: str = Form("📦"),
    color: str = Form("neon-blue"),
    sort_order: int = Form(0),
    status: str = Form("draft"),
    payment_link: str = Form("")
):
    """Create a new service."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    slug = generate_slug(title)
    
    # Parse features as JSON array
    features_list = [f.strip() for f in features.split('\n') if f.strip()]
    features_json = json.dumps(features_list)
    
    service_id = create_service(
        title=title, slug=slug, subtitle=subtitle, description=description,
        features=features_json, price=price, icon=icon, color=color,
        sort_order=sort_order, status=status
    )
    
    # Update payment_link separately (migration-safe)
    if service_id and payment_link:
        from database import get_db
        conn = get_db()
        cursor = conn.cursor()
        try:
            cursor.execute("UPDATE services SET payment_link = ? WHERE id = ?", (payment_link, service_id))
            conn.commit()
        except:
            pass
        conn.close()
    
    if service_id:
        return RedirectResponse(url=f"{ADMIN_PREFIX}/services/edit/{service_id}?access={ADMIN_ACCESS_KEY}&success=created", status_code=303)
    else:
        template = templates.get_template("admin/service_form.html")
        return HTMLResponse(content=template.render(
            request=request, service=None, error="Failed to create service. Slug may already exist.",
            admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY
        ))

@app.get(f"{ADMIN_PREFIX}/services/edit/{{service_id}}", response_class=HTMLResponse)
async def admin_edit_service(request: Request, service_id: int):
    """Serve edit service form."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    service = get_service(service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    template = templates.get_template("admin/service_form.html")
    return HTMLResponse(content=template.render(
        request=request, service=service,
        success=request.query_params.get("success"),
        admin_prefix=ADMIN_PREFIX, access_key=ADMIN_ACCESS_KEY
    ))

@app.post(f"{ADMIN_PREFIX}/services/edit/{{service_id}}")
async def admin_update_service(
    request: Request,
    service_id: int,
    title: str = Form(...),
    subtitle: str = Form(""),
    description: str = Form(""),
    features: str = Form(""),
    price: str = Form(""),
    icon: str = Form("📦"),
    color: str = Form("neon-blue"),
    sort_order: int = Form(0),
    status: str = Form("draft")
):
    """Update a service."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    slug = generate_slug(title)
    
    # Parse features as JSON array
    features_list = [f.strip() for f in features.split('\n') if f.strip()]
    features_json = json.dumps(features_list)
    
    update_service(
        service_id=service_id, title=title, slug=slug, subtitle=subtitle,
        description=description, features=features_json, price=price,
        icon=icon, color=color, sort_order=sort_order, status=status
    )
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}/services/edit/{service_id}?access={ADMIN_ACCESS_KEY}&success=updated", status_code=303)

@app.post(f"{ADMIN_PREFIX}/services/delete/{{service_id}}")
async def admin_delete_service(request: Request, service_id: int):
    """Delete a service."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    delete_service(service_id)
    return RedirectResponse(url=f"{ADMIN_PREFIX}/services?access={ADMIN_ACCESS_KEY}&success=deleted", status_code=303)

# ===== LEGAL NOTICE PAGE =====
@app.get("/legal", response_class=HTMLResponse)
async def legal_notice(request: Request):
    """Serve Legal Notice page."""
    settings = get_all_settings()
    template = templates.get_template("legal.html")
    return HTMLResponse(content=template.render(
        request=request,
        settings=settings
    ))

# ===== ADMIN: FEATURES MANAGEMENT =====
@app.get(f"{ADMIN_PREFIX}/features", response_class=HTMLResponse)
async def admin_features(request: Request):
    """Serve features management page."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    features = get_all_features()
    template = templates.get_template("admin/features.html")
    return HTMLResponse(content=template.render(
        request=request,
        features=features,
        admin_prefix=ADMIN_PREFIX,
        access_key=ADMIN_ACCESS_KEY
    ))

@app.post(f"{ADMIN_PREFIX}/features/create")
async def admin_create_feature(
    request: Request,
    title: str = Form(...),
    description: str = Form(""),
    icon: str = Form("🚀"),
    sort_order: int = Form(0),
    status: str = Form("published")
):
    """Create a new feature."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    feature_id = create_feature(
        title=title, description=description, icon=icon,
        sort_order=sort_order, status=status
    )
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}/features?access={ADMIN_ACCESS_KEY}&success=created", status_code=303)

@app.post(f"{ADMIN_PREFIX}/features/update/{{feature_id}}")
async def admin_update_feature(
    request: Request,
    feature_id: int,
    title: str = Form(...),
    description: str = Form(""),
    icon: str = Form("🚀"),
    sort_order: int = Form(0),
    status: str = Form("published")
):
    """Update a feature."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    update_feature(
        feature_id=feature_id, title=title, description=description,
        icon=icon, sort_order=sort_order, status=status
    )
    
    return RedirectResponse(url=f"{ADMIN_PREFIX}/features?access={ADMIN_ACCESS_KEY}&success=updated", status_code=303)

@app.post(f"{ADMIN_PREFIX}/features/delete/{{feature_id}}")
async def admin_delete_feature(request: Request, feature_id: int):
    """Delete a feature."""
    if not check_admin_access(request):
        raise HTTPException(status_code=404, detail="Page not found")
    if not check_admin_session(request):
        return RedirectResponse(url=f"{ADMIN_PREFIX}/login?access={ADMIN_ACCESS_KEY}", status_code=303)
    
    delete_feature(feature_id)
    return RedirectResponse(url=f"{ADMIN_PREFIX}/features?access={ADMIN_ACCESS_KEY}&success=deleted", status_code=303)

# ===== API ENDPOINTS FOR DYNAMIC DATA =====
@app.get("/api/settings")
async def api_settings():
    """Get all settings as JSON."""
    settings = get_all_settings()
    social_links = get_all_social_links()
    contact_info = get_all_contact_info()
    return JSONResponse({
        "settings": settings,
        "social_links": social_links,
        "contact_info": contact_info
    })

@app.get("/api/posts")
async def api_posts(post_type: Optional[str] = None, status: str = "published"):
    """Get posts as JSON."""
    posts = get_all_posts(post_type=post_type, status=status)
    return JSONResponse({"posts": posts})

# ===== TICKER API =====
@app.get("/api/ticker")
async def ticker_data(lang: str = "en"):
    """Get ticker data (crypto prices + news) with caching and translation."""
    data = await get_ticker_data(lang)
    return JSONResponse(data)

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
