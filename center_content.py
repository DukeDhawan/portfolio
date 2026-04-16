import os
import re

files_to_update = ["index1.html", "index2.html", "index3.html"]

for f in files_to_update:
    if not os.path.exists(f):
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Update <main> class
    # Current class: <main class="w-full px-4 sm:px-8 lg:px-12 py-10 lg:py-16 space-y-16 ">
    def main_replacer(match):
        classes = match.group(0)
        # Ensure we don't duplicate
        if "max-w-[1200px]" not in classes:
            classes = classes.replace('w-full', 'w-full max-w-[1200px] mx-auto')
        return classes

    content = re.sub(r'<main\s+class="[^"]*">', main_replacer, content)

    # In index3.html, center the timeline grid
    if f == "index3.html":
        # `<div class="grid grid-cols-1 gap-12 relative max-w-5xl">`
        content = content.replace('class="grid grid-cols-1 gap-12 relative max-w-5xl"', 'class="grid grid-cols-1 gap-12 relative max-w-5xl mx-auto"')
        
    # In index2.html, center the sections or inner wrappers if needed, but <main> mx-auto handles it.
    if f == "index2.html":
        # Maybe `<div class="flex flex-col md:flex-row gap-12 items-start mt-8">` itself is fine within mx-auto.
        pass
        
    # In index1.html, center the project grids if they have a max width constraint
    if f == "index1.html":
        pass

    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
    print(f"Applied centered max-width 1200px to {f}")
