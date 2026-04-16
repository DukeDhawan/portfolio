import os
import re

files_to_update = ["index1.html", "index2.html", "index3.html", "index4.html"]

replacements = {
    "index1.html": """            <header class="max-w-4xl mb-16">
                <div class="flex items-center gap-2 mb-4">
                    <span class="h-px w-12 bg-primary"></span>
                    <span class="text-[10px] tracking-[0.2em] uppercase font-bold text-primary">Deployment Canvas</span>
                </div>
                <h1 class="text-5xl font-extrabold tracking-tighter text-on-surface mb-6">Engineering <br /><span class="text-primary">Projects</span></h1>
                <p class="text-outline text-lg max-w-2xl font-light leading-relaxed">
                    A curated selection of robust, scalable applications engineered for performance.
                </p>
            </header>""",
            
    "index2.html": """            <header class="max-w-4xl mb-16">
                <div class="flex items-center gap-2 mb-4">
                    <span class="h-px w-12 bg-primary"></span>
                    <span class="text-[10px] tracking-[0.2em] uppercase font-bold text-primary">Scientific Endeavors</span>
                </div>
                <h1 class="text-5xl font-extrabold tracking-tighter text-on-surface mb-6">Academic <br /><span class="text-primary">Research</span></h1>
                <p class="text-outline text-lg max-w-2xl font-light leading-relaxed">
                    Exploring decentralized systems, computational mechanics, and high-performance algorithms.
                </p>
            </header>""",
            
    "index4.html": """            <header class="max-w-4xl mb-16">
                <div class="flex items-center gap-2 mb-4">
                    <span class="h-px w-12 bg-primary"></span>
                    <span class="text-[10px] tracking-[0.2em] uppercase font-bold text-primary">Development Arsenal</span>
                </div>
                <h1 class="text-5xl font-extrabold tracking-tighter text-on-surface mb-6">Technical <br /><span class="text-primary">Stack</span></h1>
                <p class="text-outline text-lg max-w-2xl font-light leading-relaxed">
                    A robust suite of programming languages, frameworks, and deployment mechanics driving the infrastructure.
                </p>
            </header>"""
}

for f in files_to_update:
    if not os.path.exists(f):
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()

    # 1. Remove the old static aside that occupied the left edge!
    # That left static aside starts with `<!-- NavigationDrawer (Sidebar) -->`
    pattern_aside = r'(?s)\s*<!-- NavigationDrawer \(Sidebar\) -->\s*<aside.*?</aside>'
    content = re.sub(pattern_aside, '', content)

    # 2. Modify wrapper `<div class="flex max-w-7xl mx-auto min-h-screen">` into full width
    pattern_wrapper = r'<div class="flex [^>]*min-h-screen[^"]*">'
    # If the wrapper matches anything like it, replace
    wrapper_replacement = '<div class="w-full min-h-[100vh] flex flex-col">'
    content = re.sub(pattern_wrapper, wrapper_replacement, content)
    
    # 3. Modify `<main class="...">` to stretch
    # Originally `<main class="flex-1 p-8 md:p-12 ...">`
    # Replace `<main class="` with `<main class="w-full px-4 sm:px-8 lg:px-12 py-8 lg:py-16 `
    def main_replacer(match):
        classes = match.group(0)
        classes = classes.replace("flex-1", "")
        # Remove padding so we can inject our own
        classes = re.sub(r'p-\d+|px-\d+|py-\d+|md:p-\d+|md:px-\d+|md:py-\d+', '', classes)
        # remove space-y
        classes = re.sub(r'space-y-\d+', '', classes)
        classes = classes.replace('class="', 'class="w-full px-4 sm:px-8 lg:px-12 py-10 lg:py-16 space-y-16 ')
        # compact multiple spaces
        classes = re.sub(r'\s+', ' ', classes)
        return classes

    content = re.sub(r'<main\s+class="[^"]*">', main_replacer, content)

    # 4. Repair the inner header if corrupted
    # In index1.html, it has `<header class="mb-16">` but the inner contents were squashed by `<header class="sticky` due to greedy/non-greedy regex mishap!
    # To fix, replace the squashed header inside main with replacements[f]
    if f in replacements:
        # Match `<header class="mb-16">...` up to the FIRST `<!--` or `<div class="grid`
        # Because we accidentally injected a whole top nav header in it!
        # The easiest way: <main[^>]*>\s*<header.*?</header>\s*</div>\s*(?:</div>\s*)*</div>
        # Actually, let's just forcefully find `<main[^>]*>\s*<header.*?</header>` Wait, no! The rogue header I injected had a closing </header>. But since the original was `<header class="mb-16">`, the outer tags were corrupted or nested.
        # Just match `<main[^>]*>\s*<header.*?</header>` BUT NOT global, and replace with replacements[f]
        # Wait, inside main, if I injected the Top Navbar, it starts with `<header class="mb-16">\n <div class="flex items-center justify-between` ... it ends up as a HUGE block.
        # Let's match `<main[^>]*>\s*(<header.*?</header>)` because it's the first element.
        main_match = re.search(r'(<main[^>]*>)\s*(<header.*?</header>\s*(?:</div>)*)', content, flags=re.DOTALL)
        if main_match:
            # Check if it has 'duke dhawan' inside, which means it was corrupted
            if 'Duke Dhawan' in main_match.group(2):
                content = content[:main_match.start(2)] + replacements[f] + content[main_match.end(2):]
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
    print(f"Applied 100vw layout and cleaned static sidebars on {f}")

# Sanity check: Ensure index3.html doesn't have the static aside
