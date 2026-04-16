import os
import re

files_to_update = ["index.html", "index1.html", "index2.html", "index3.html", "index4.html"]

sidebar_html = """
    <!-- Sidebar Drawer Overlay -->
    <div id="sidebarOverlay" class="fixed inset-0 z-[100] bg-black/60 backdrop-blur-md opacity-0 pointer-events-none transition-opacity duration-300" onclick="toggleSidebar()"></div>
    
    <!-- Sidebar Drawer -->
    <aside id="sideDrawer" class="fixed inset-y-0 left-0 z-[101] w-64 md:w-80 bg-surface shadow-2xl border-r border-border-default transform -translate-x-full transition-transform duration-300 flex flex-col">
        <div class="flex items-center justify-between p-6 border-b border-border-default">
            <div class="flex items-center gap-3">
                <span class="text-xl font-bold tracking-tighter text-primary">Duke Dhawan</span>
            </div>
            <button onclick="toggleSidebar()" class="p-2 rounded-full hover:bg-surface-container-high text-outline hover:text-primary transition-colors flex items-center justify-center group" title="Close Sidebar">
                <span class="material-symbols-outlined group-hover:rotate-90 transition-transform" data-icon="close">close</span>
            </button>
        </div>
        <nav class="flex flex-col p-4 gap-2 flex-1 overflow-y-auto">
            <a href="index.html" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="home">home</span> HOME
            </a>
            <a href="index.html#about" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="person">person</span> ABOUT
            </a>
            <a href="index1.html" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="account_tree">account_tree</span> PROJECTS
            </a>
            <a href="index2.html" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="biotech">biotech</span> RESEARCH
            </a>
            <a href="index4.html" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="layers">layers</span> STACK
            </a>
            <a href="index3.html" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="work_history">work_history</span> EXPERIENCE
            </a>
            <a href="index.html#contact" class="flex items-center gap-4 px-4 py-3 rounded-lg hover:bg-surface-container-high text-on-surface transition-colors font-medium hover:text-primary group">
                <span class="material-symbols-outlined text-outline group-hover:text-primary transition-colors" data-icon="mail">mail</span> CONTACT
            </a>
        </nav>
        <div class="p-6 border-t border-border-default">
            <p class="text-xs text-outline font-['Inter'] tracking-widest uppercase">System Online</p>
        </div>
    </aside>

    <!-- Sidebar Drawer Script -->
    <script>
        function toggleSidebar() {
            const overlay = document.getElementById('sidebarOverlay');
            const drawer = document.getElementById('sideDrawer');
            
            const isOpen = !drawer.classList.contains('-translate-x-full');
            
            if (isOpen) {
                // close
                overlay.classList.add('opacity-0', 'pointer-events-none');
                drawer.classList.add('-translate-x-full');
                drawer.classList.remove('drawer-open');
                document.body.style.overflow = '';
            } else {
                // open
                overlay.classList.remove('opacity-0', 'pointer-events-none');
                drawer.classList.remove('-translate-x-full');
                drawer.classList.add('drawer-open');
                document.body.style.overflow = 'hidden';
            }
        }

        // Close sidebar when clicking links inside it
        document.querySelectorAll('#sideDrawer nav a').forEach(link => {
            link.addEventListener('click', () => {
                const overlay = document.getElementById('sidebarOverlay');
                const drawer = document.getElementById('sideDrawer');
                overlay.classList.add('opacity-0', 'pointer-events-none');
                drawer.classList.add('-translate-x-full');
                drawer.classList.remove('drawer-open');
                document.body.style.overflow = '';
            });
        });
    </script>
</body>"""

for f in files_to_update:
    if not os.path.exists(f):
        print(f"Skipping {f}, does not exist.")
        continue
    
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Check if we already injected sidebar
    if "sidebarOverlay" in content:
        print(f"Sidebar already inserted in {f}")
    else:
        # Inject sidebar right before </body>
        content = content.replace("</body>", sidebar_html)
    
    # Now replace the <header> block.
    # The header has a container div <div class="flex justify-between items-center max-w-7xl mx-auto px-8 h-16">
    # Wait, in index4.html, the header class is different, but the inner div is exactly:
    # <div class="flex justify-between items-center max-w-7xl mx-auto px-8 h-16">
    
    # We will use regex to capture the three parts.
    pattern = r'(<div class="flex justify-between items-center max-w-7xl mx-auto px-\d+ h-16[^">]*">)\s*<div class="flex items-center gap-3">.*?</div>\s*<nav[^>]*>(.*?)</nav>\s*<div class="flex items-center gap-4">(.*?)</div>\s*</div>'
    
    def replacer(match):
        nav_content = match.group(2)
        right_content = match.group(3)
        
        return f'''<div class="flex items-center justify-between max-w-7xl mx-auto px-4 sm:px-8 h-16 w-full gap-4">
            <!-- Left Zone (Brand) -->
            <div class="flex items-center w-1/4 min-w-fit gap-3 cursor-pointer group hover:scale-105 transition-transform" onclick="toggleSidebar()" title="Open Sidebar">
                <span class="material-symbols-outlined text-primary opacity-80 group-hover:opacity-100 transition-opacity" data-icon="menu">menu</span>
                <span class="text-xl font-bold tracking-tighter text-primary">Duke Dhawan</span>
            </div>
            
            <!-- Center Zone (Navigation) -->
            <nav class="hidden lg:flex flex-1 justify-center gap-4 xl:gap-8 items-center whitespace-nowrap">
{nav_content}
            </nav>

            <!-- Right Zone (Utility) -->
            <div class="flex items-center justify-end w-1/4 min-w-fit gap-4">
{right_content}
            </div>
        </div>'''
        
    new_content, count = re.subn(pattern, replacer, content, flags=re.DOTALL)
    if count > 0:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated header in {f}")
    else:
        print(f"Could not match pattern in {f}")
