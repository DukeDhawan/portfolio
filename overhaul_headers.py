import os
import re

new_header_template = """<header class="sticky top-0 w-full z-50 bg-surface/90 backdrop-blur border-b border-border-default shadow-[0_10px_30px_-10px_rgba(0,0,0,0.05)]">
        <div class="flex items-center justify-between max-w-7xl mx-auto px-4 lg:px-8 h-16 w-full relative">
            
            <!-- Extreme Left (Navigation Hub) -->
            <div class="flex items-center gap-3 w-1/4 min-w-fit cursor-pointer group" onclick="toggleSidebar()" title="Open Menu">
                <span class="material-symbols-outlined text-primary text-[28px] group-hover:scale-110 transition-transform" data-icon="menu">menu</span>
                <span class="text-xl font-bold tracking-tighter text-primary hover:opacity-80 transition-opacity hidden sm:block whitespace-nowrap">Duke Dhawan</span>
            </div>
            
            <!-- Exact Center (Resume Cluster) -->
            <div class="flex flex-1 justify-center items-center gap-3">
                <button onclick="openResumeModal()" class="px-4 py-2 rounded-lg text-xs lg:text-sm whitespace-nowrap font-bold text-primary border border-primary hover:bg-primary/10 active:scale-95 transition-all flex items-center justify-center gap-2">
                    <span class="sm:hidden material-symbols-outlined text-[18px]">visibility</span>
                    <span class="hidden sm:block uppercase tracking-wider">Preview Resume</span>
                </button>
                <a href="./DUKE DHAWAN.pdf" download="Duke_Dhawan_Resume" class="bg-primary-container text-on-primary-container px-4 py-2 rounded-lg text-xs lg:text-sm whitespace-nowrap font-bold hover:brightness-110 active:scale-95 border border-primary-container shadow-md transition-all flex items-center justify-center gap-2">
                    <span class="sm:hidden material-symbols-outlined text-[18px]">download</span>
                    <span class="hidden sm:block uppercase tracking-wider">Download Resume</span>
                </a>
            </div>

            <!-- Extreme Right (Control Center) -->
            <div class="flex items-center justify-end w-1/4 min-w-fit flex-shrink-0">
                <div id="theme-switcher-group" class="relative flex items-center bg-surface-container border border-border-default rounded-full p-1 shadow-sm">
                    <!-- Sliding Pill background -->
                    <div id="theme-pill" class="absolute left-1 top-1 bottom-1 w-8 rounded-full bg-surface-lowest dark:bg-surface-high shadow-sm border border-border-default/50 transition-transform duration-300 ease-out z-0"></div>
                    
                    <button data-theme="light" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">light_mode</span>
                        <span class="absolute top-[120%] right-0 lg:right-auto lg:left-1/2 lg:-translate-x-1/2 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">Light</span>
                    </button>
                    
                    <button data-theme="dark" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">dark_mode</span>
                        <span class="absolute top-[120%] right-0 lg:right-auto lg:left-1/2 lg:-translate-x-1/2 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">Dark</span>
                    </button>
                    
                    <button data-theme="system" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">desktop_windows</span>
                        <span class="absolute top-[120%] right-0 lg:right-auto lg:left-1/2 lg:-translate-x-1/2 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">System</span>
                    </button>
                </div>
            </div>
            
        </div>
    </header>"""

new_sidebar_template = """    <!-- Sidebar Drawer Overlay -->
    <div id="sidebarOverlay" class="fixed inset-0 z-[100] bg-black/60 backdrop-blur-[15px] opacity-0 pointer-events-none transition-opacity duration-300" onclick="toggleSidebar()"></div>
    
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

files_to_update = ["index.html", "index1.html", "index2.html", "index3.html", "index4.html"]

for f in files_to_update:
    if not os.path.exists(f):
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Let's handle the messed up header. Since index3.html has TWO closing </header> tags near each other due to the user's manual change.
    # The best reliable way is to find `<header class="sticky top-0 w-full z-50` and grab everything until the `<!-- Engineering Timeline Bento -->` or whatever is next?
    # No, we can just replace everything from `<header class="sticky top-0 w-full z-50` to the LAST `</header>` before `<main>` or something.
    
    # A robust regex:
    # We find `<header class="sticky top-0` and replace up to the FIRST `<div class="flex max-w-7xl` or similar that appears after. No, `index.html` has `<main class="max-w-7xl`.
    
    # Let's split content using `<header class="sticky...` and `</header>`.
    # To fix index3.html specifically, we can remove multiple headers if they are consecutive.
    # Actually `re.sub` with `(?s)<header class="sticky top-0 w-full z-50[^>]*>.*?</header>`
    # If the user put two headers, we can replace ALL of them that match sticky top-0.
    
    new_content = re.sub(r'(?s)<header class="sticky top-0 w-full z-50[^>]*>.*?</header>', new_header_template, content, count=1)
    
    # In index3.html, the user made a mess in the diff:
    # They added a new <header...  inside the existing one? No, they replaced `<div class="flex items-center gap-2 mb-4">` in main with a `<header class="sticky...>`.
    # Wait, the diff shows they literally pasted the entire top header inside the `<main class="flex-1 p-8 md:p-12 space-y-16"><header class="max-w-4xl">` section!
    # Yes, they replaced the page heading inside <main> with another top bar!!!
    # I MUST repair index3.html main heading.
    
    if f == "index3.html":
        # The user accidentally removed:
        original_main_header = """            <header class="max-w-4xl">
                <div class="flex items-center gap-2 mb-4">
                    <span class="h-px w-12 bg-primary"></span>
                    <span class="text-[10px] tracking-[0.2em] uppercase font-bold text-primary">Timeline of Growth</span>
                </div>
                <h1 class="text-5xl font-extrabold tracking-tighter text-on-surface mb-6">Credentials &amp; <br /><span class="text-primary">Professional Journey</span></h1>
                <p class="text-outline text-lg max-w-2xl font-light leading-relaxed">
                    A sequence of disciplined engineering, community leadership, and academic rigor. Each milestone represents a phase of technical mastery and operational precision.
                </p>
            </header>"""
        # I need to restore this. Where is it? It was right after `<main class="flex-1 p-8 md:p-12 space-y-16">`.
        # I will replace `<main class="flex-1 p-8 md:p-12 space-y-16">.*?(?=<!-- Engineering Timeline Bento -->)` with the correct block.
        fix_main_pattern = r'(?s)(<main class="flex-1 p-8 md:p-12 space-y-16">\s*)<header class="max-w-4xl">.*?(?=<!-- Engineering Timeline Bento -->)'
        if re.search(fix_main_pattern, new_content):
            new_content = re.sub(fix_main_pattern, r'\g<1>' + original_main_header + '\n\n            ', new_content)
        else:
            # If they just replaced the header inside... it might be just `<header class="sticky...` inside main.
            # I'll just find and nuke the rogue sticky header in main.
            pass

    # Now replace the sidebar drawer.
    # It replaces from `<!-- Sidebar Drawer Overlay -->` to `</body>`
    new_content = re.sub(r'(?s)<!-- Sidebar Drawer Overlay -->.*?</body>', new_sidebar_template, new_content)
    
    # If the file didn't matched because the user corrupted the comment or something, let's also ensure safety:
    if "<!-- Sidebar Drawer Overlay" not in new_content:
        new_content = new_content.replace("</body>", new_sidebar_template)

    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
    print(f"Overhauled {f}")
