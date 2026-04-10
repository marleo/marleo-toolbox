import os
import re

PAGES_DIR = 'pages'
INDEX_FILE = 'index.html'

def generate_cards():
    if not os.path.exists(PAGES_DIR):
        print(f"Directory {PAGES_DIR} does not exist.")
        return ""

    files = [f for f in os.listdir(PAGES_DIR) if f.endswith('.html')]
    if not files:
        return "<p style='color: var(--text-muted);'>No tools found in pages folder.</p>"

    cards_html = ""
    for filename in files:
        filepath = os.path.join(PAGES_DIR, filename)
        
        title = filename.replace('.html', '').replace('_', ' ').title()
        description = "A utility tool."
        
        # Try to extract title and description from the file itself
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
                # Extract <title> if exists
                title_match = re.search(r'<title>(.*?)</title>', content, re.IGNORECASE)
                if title_match:
                    title = title_match.group(1).strip()
                    
                # Extract <meta name="description"> if exists
                desc_match = re.search(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', content, re.IGNORECASE)
                if desc_match:
                    description = desc_match.group(1).strip()
        except:
            pass

        link = f"{PAGES_DIR}/{filename}"

        cards_html += f"""
            <a href="{link}" class="tool-card">
                <div class="card-icon">
                    <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
                        <path stroke-linecap="round" stroke-linejoin="round" d="M3.75 13.5l10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75z" />
                    </svg>
                </div>
                <h2 class="tool-title">{title}</h2>
                <p class="tool-description">{description}</p>
            </a>
"""
    return cards_html

def update_index():
    with open(INDEX_FILE, 'r', encoding='utf-8') as f:
        content = f.read()

    cards_html = generate_cards()

    # Replace content between TOOLS_START and TOOLS_END
    pattern = re.compile(r'(<!-- TOOLS_START -->\s*).*?(\s*<!-- TOOLS_END -->)', re.DOTALL)
    new_content = pattern.sub(rf'\1{cards_html}\2', content)

    with open(INDEX_FILE, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"Successfully updated {INDEX_FILE} with tools from {PAGES_DIR}/")

if __name__ == '__main__':
    update_index()
