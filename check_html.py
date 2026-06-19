from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []
        
    def handle_starttag(self, tag, attrs):
        if tag not in ['img', 'meta', 'link', 'br', 'hr', 'input']:
            self.stack.append((tag, self.getpos()))
            
    def handle_endtag(self, tag):
        if tag not in ['img', 'meta', 'link', 'br', 'hr', 'input']:
            if not self.stack:
                self.errors.append(f"Unexpected end tag <{tag}> at {self.getpos()}")
                return
            last_tag, pos = self.stack.pop()
            if last_tag != tag:
                self.errors.append(f"Mismatched end tag: Expected </{last_tag}> from {pos}, got </{tag}> at {self.getpos()}")
                
parser = MyHTMLParser()
with open('index.html', 'r', encoding='utf-8') as f:
    parser.feed(f.read())
    
for err in parser.errors:
    print(err)
if parser.stack:
    print("Unclosed tags:", parser.stack)
if not parser.errors and not parser.stack:
    print("HTML is balanced!")
