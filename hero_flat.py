import re

def rewrite_css():
    with open('style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    # Remove 3D rotation on .code-window
    css = css.replace('transform: rotateY(-15deg) rotateX(5deg);', 'transform: translateY(0);')
    css = css.replace('transform: rotateY(-5deg) rotateX(2deg) translateY(-10px);', 'transform: translateY(-10px);')
    css = css.replace('transform: rotateY(15deg) rotateX(5deg);', 'transform: translateY(0);')
    css = css.replace('transform: rotateY(5deg) rotateX(2deg) translateY(-10px);', 'transform: translateY(-10px);')

    # Increase Hero top padding so it doesn't hit the navbar
    hero_old = r'\.hero \{\s*min-height: 100vh;\s*display: flex;\s*align-items: center;\s*position: relative;\s*overflow: hidden;\s*padding-top: 72px;\s*padding-bottom: 120px;\s*\}'
    hero_new = """.hero {
    min-height: 100vh;
    display: flex;
    align-items: center;
    position: relative;
    overflow: hidden;
    padding-top: 140px; 
    padding-bottom: 120px; 
}"""
    if re.search(hero_old, css):
        css = re.sub(hero_old, hero_new, css)

    # Give hero-greeting margin-top to strictly push it down from top edge
    greeting_old = r'\.hero-greeting \{\s*display: flex;\s*align-items: center;\s*gap: 16px;\s*margin-bottom: 20px;\s*\}'
    greeting_new = """.hero-greeting {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 20px;
    margin-top: 60px; /* Forces spacing down from roof */
}"""
    if re.search(greeting_old, css):
        css = re.sub(greeting_old, greeting_new, css)

    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)

if __name__ == '__main__':
    rewrite_css()
    print("Hero flat and padding applied.")
