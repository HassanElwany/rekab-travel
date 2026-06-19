import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Fix the navbar links
# Currently it has:
# <li><a href="#corporate">خدمات الشركات B2B</a></li>
# <li><a href="#reviews">آراء العملاء</a></li>
# We want to change #corporate to corporate.html and add the blogs.html link.

nav_block = """                <li><a href="#corporate">خدمات الشركات B2B</a></li>
                <li><a href="#reviews">آراء العملاء</a></li>"""
new_nav_block = """                <li><a href="corporate.html">خدمات الشركات B2B</a></li>
                <li><a href="blogs.html">المدونة</a></li>
                <li><a href="#reviews">آراء العملاء</a></li>"""

if nav_block in content:
    content = content.replace(nav_block, new_nav_block)

# 2. Fix the feature cards wrapper
href_map = {
    'حجز تذاكر الطيران': 'حجز-تذاكر-طيران-الرياض.html',
    'حجوزات الفنادق والمنتجعات': 'حجز-فنادق.html',
    'التأمين الطبي للسفر': 'تامين-سفر.html',
    'الدراسة بالخارج': 'دراسة-بالخارج.html',
    'تأشيرات السفر': 'تأشيرات-السفر.html',
    'تنظيم رحلات العمرة والحج': 'باقات-عمرة-وحج.html',
    'رحلات للعائلات وبرامج شهر العسل': 'برامج-شهر-العسل.html',
}

for alt_text, link in href_map.items():
    # Replace the opening <div class="feature-card"> that contains this alt text
    # Since there might be newlines and formatting:
    pattern = r'<div class="feature-card">(\s*<img[^>]*alt="' + re.escape(alt_text) + r'"[^>]*>.*?</div>\s*)</div>'
    replacement = r'<a href="' + link + r'" class="feature-card">\1</a>'
    content = re.sub(pattern, replacement, content, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Repaired index.html")
