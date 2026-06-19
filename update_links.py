with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

replacements = {
    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/top-view-passport-tickets-arrangement-683x1024.jpg" alt="حجز تذاكر الطيران">':
    '<a href="حجز-تذاكر-طيران-الرياض.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/top-view-passport-tickets-arrangement-683x1024.jpg" alt="حجز تذاكر الطيران">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-204416.jpg" alt="حجوزات الفنادق والمنتجعات">':
    '<a href="حجز-فنادق.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-204416.jpg" alt="حجوزات الفنادق والمنتجعات">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-205509.jpg" alt="التأمين الطبي للسفر">':
    '<a href="تامين-سفر.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-205509.jpg" alt="التأمين الطبي للسفر">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/top-view-glasses-with-academic-cap-globe.jpg" alt="الدراسة بالخارج">':
    '<a href="دراسة-بالخارج.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/top-view-glasses-with-academic-cap-globe.jpg" alt="الدراسة بالخارج">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-210700.jpg" alt="تأشيرات السفر">':
    '<a href="تأشيرات-السفر.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-210700.jpg" alt="تأشيرات السفر">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-211323.jpg" alt="تنظيم رحلات العمرة والحج">':
    '<a href="باقات-عمرة-وحج.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-211323.jpg" alt="تنظيم رحلات العمرة والحج">',

    '<div class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-234224.jpg" alt="رحلات للعائلات وبرامج شهر العسل">':
    '<a href="برامج-شهر-العسل.html" class="feature-card">\n                    <img src="https://rekabtravel.com/wp-content/uploads/2025/05/Screenshot-2025-05-17-234224.jpg" alt="رحلات للعائلات وبرامج شهر العسل">',
}

for old, new in replacements.items():
    if old in content:
        content = content.replace(old, new)
        
        # also replace the closing div for that specific card if we can identify it. 
        # Actually it's simpler to just change the feature-card to anchor tag for those specific ones.
        # So we have to replace the closing </div> of feature-card with </a>.
        # But wait, replacing just closing tags is hard globally. 
        # Let's do it safely with regex.

import re

# We want to replace <div class="feature-card">...</div> with <a href="..." class="feature-card">...</a>
# Since Python's re.sub can be tricky with nested divs, we know feature-card only contains:
# img, div.feature-content (with h3, p inside), and that's it.
# Structure:
# <div class="feature-card">
#   <img ...>
#   <div class="feature-content">
#      ...
#   </div>
# </div>

pattern = re.compile(r'<div class="feature-card">(.*?)</div>\s*</div>', re.DOTALL)
# wait, the inner div closes, then the outer div closes. So we match up to the second </div>.

# Let's write a safer loop over lines.
lines = content.split('\n')
out_lines = []
in_card = False
card_href = None

href_map = {
    'حجز تذاكر الطيران': 'حجز-تذاكر-طيران-الرياض.html',
    'حجوزات الفنادق والمنتجعات': 'حجز-فنادق.html',
    'التأمين الطبي للسفر': 'تامين-سفر.html',
    'الدراسة بالخارج': 'دراسة-بالخارج.html',
    'تأشيرات السفر': 'تأشيرات-السفر.html',
    'تنظيم رحلات العمرة والحج': 'باقات-عمرة-وحج.html',
    'رحلات للعائلات وبرامج شهر العسل': 'برامج-شهر-العسل.html',
}

div_stack = 0
for line in lines:
    if '<div class="feature-card">' in line:
        # Check if next lines match a known image alt
        card_href = None
        for k, v in href_map.items():
            # We don't have lookahead in line-by-line easily.
            pass
        out_lines.append(line)
    else:
        out_lines.append(line)

# Let's just do a simpler approach.
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="حجز تذاكر الطيران"[^>]*>.*?</div>\s*)</div>',
    r'<a href="حجز-تذاكر-طيران-الرياض.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="حجوزات الفنادق والمنتجعات"[^>]*>.*?</div>\s*)</div>',
    r'<a href="حجز-فنادق.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="التأمين الطبي للسفر"[^>]*>.*?</div>\s*)</div>',
    r'<a href="تامين-سفر.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="الدراسة بالخارج"[^>]*>.*?</div>\s*)</div>',
    r'<a href="دراسة-بالخارج.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="تأشيرات السفر"[^>]*>.*?</div>\s*)</div>',
    r'<a href="تأشيرات-السفر.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="تنظيم رحلات العمرة والحج"[^>]*>.*?</div>\s*)</div>',
    r'<a href="باقات-عمرة-وحج.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)
content = re.sub(
    r'<div class="feature-card">(\s*<img[^>]*alt="رحلات للعائلات وبرامج شهر العسل"[^>]*>.*?</div>\s*)</div>',
    r'<a href="برامج-شهر-العسل.html" class="feature-card">\1</a>',
    content, flags=re.DOTALL
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("Updated links.")
