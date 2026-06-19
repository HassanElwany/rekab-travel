import os
import glob

# Find all the dynamically generated html files (the SEO pages)
# The SEO pages are exactly these 7 files.
seo_files = [
    "حجز-تذاكر-طيران-الرياض.html",
    "تأشيرات-السفر.html",
    "حجز-فنادق.html",
    "باقات-عمرة-وحج.html",
    "برامج-شهر-العسل.html",
    "دراسة-بالخارج.html",
    "تامين-سفر.html"
]

target_content = """                <li><a href="index.html">الرئيسية</a></li>
                <li><a href="index.html#services">خدماتنا</a></li>
                <li><a href="index.html#packages">الباقات السياحية</a></li>
                <li><a href="corporate.html">خدمات الشركات</a></li>"""

replacement = """                <li><a href="index.html">الرئيسية</a></li>
                <li><a href="index.html#services">خدماتنا</a></li>
                <li><a href="index.html#packages">الباقات السياحية</a></li>
                <li><a href="corporate.html">خدمات الشركات</a></li>
                <li><a href="blogs.html">المدونة</a></li>"""

for f in seo_files:
    if os.path.exists(f):
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # also some of them might have 'خدمات الشركات B2B' depending on my previous python script.
        # Let's do a more robust replace for the nav-links block.
        # Actually in my python script `generate_pages.py`, I used:
        # <li><a href="corporate.html">خدمات الشركات B2B</a></li>
        
        if '<li><a href="corporate.html">خدمات الشركات B2B</a></li>' in content:
            content = content.replace('<li><a href="corporate.html">خدمات الشركات B2B</a></li>', '<li><a href="corporate.html">خدمات الشركات B2B</a></li>\n                <li><a href="blogs.html">المدونة</a></li>')
        elif '<li><a href="corporate.html">خدمات الشركات</a></li>' in content:
            content = content.replace('<li><a href="corporate.html">خدمات الشركات</a></li>', '<li><a href="corporate.html">خدمات الشركات</a></li>\n                <li><a href="blogs.html">المدونة</a></li>')
            
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)

print("Updated navbars in SEO pages")
