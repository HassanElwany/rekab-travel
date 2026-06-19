with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

import re

# We need to replace the </div> that closes the feature-card with </a> 
# ONLY if the feature-card was opened with <a href="..." class="feature-card">

# Instead of regex, let's just replace the exact blocks.
# The block looks like:
# <a href="..." class="feature-card">
#   <img ...>
#   <div class="feature-content">
#     <h3>...</h3>
#     <p>...</p>  <-- optional
#   </div>
# </div>

# Let's fix them manually in python by finding `<a ... class="feature-card">` and then the corresponding `</div>` that closes it.

lines = content.split('\n')
out_lines = []

in_a_card = False
div_depth = 0

for line in lines:
    if '<a href=' in line and 'class="feature-card"' in line:
        in_a_card = True
        div_depth = 0 # feature-card itself doesn't add to div_depth since it's an a tag now
        out_lines.append(line)
        continue
    
    if in_a_card:
        if '<div' in line:
            div_depth += 1
        if '</div>' in line:
            if div_depth == 0:
                # This is the closing tag of the feature-card, which should be </a>
                line = line.replace('</div>', '</a>')
                in_a_card = False
            else:
                div_depth -= 1
    
    out_lines.append(line)

with open("index.html", "w", encoding="utf-8") as f:
    f.write('\n'.join(out_lines))

print("Fixed closing tags in index.html")
