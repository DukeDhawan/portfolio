import os
import re

new_header_template = """<header class="sticky top-0 w-full z-50 bg-surface/90 backdrop-blur border-b border-border-default shadow-[0_10px_30px_-10px_rgba(0,0,0,0.05)]">
        <div class="flex items-center justify-between w-full px-4 sm:px-8 h-16 relative">
            
            <!-- Extreme Left (Navigation Hub) -->
            <div class="flex items-center gap-3 cursor-pointer group z-10" onclick="toggleSidebar()" title="Open Menu">
                <span class="material-symbols-outlined text-primary text-[28px] group-hover:scale-110 transition-transform" data-icon="menu">menu</span>
                <span class="text-xl font-bold tracking-tighter text-primary hover:opacity-80 transition-opacity whitespace-nowrap">Duke Dhawan</span>
            </div>
            
            <!-- Absolute Center (Resume Cluster) -->
            <div class="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 hidden sm:flex items-center gap-2 md:gap-3 w-max pointer-events-auto">
                <button onclick="openResumeModal()" class="px-3 md:px-4 py-2 rounded-lg text-xs lg:text-sm whitespace-nowrap font-bold text-primary border border-primary hover:bg-primary/10 active:scale-95 transition-all flex items-center justify-center gap-1 md:gap-2">
                    <span class="md:hidden material-symbols-outlined text-[18px]">visibility</span>
                    <span class="hidden md:block uppercase tracking-wider">Preview Resume</span>
                </button>
                <a href="./DUKE DHAWAN.pdf" download="Duke_Dhawan_Resume" class="bg-primary-container text-on-primary-container px-3 md:px-4 py-2 rounded-lg text-xs lg:text-sm whitespace-nowrap font-bold hover:brightness-110 active:scale-95 border border-primary-container shadow-md transition-all flex items-center justify-center gap-1 md:gap-2">
                    <span class="md:hidden material-symbols-outlined text-[18px]">download</span>
                    <span class="hidden md:block uppercase tracking-wider">Download Resume</span>
                </a>
            </div>

            <!-- Extreme Right (Control Center) -->
            <div class="flex items-center justify-end z-10">
                <div id="theme-switcher-group" class="relative flex items-center bg-surface-container border border-border-default rounded-full p-1 shadow-sm">
                    <!-- Sliding Pill background -->
                    <div id="theme-pill" class="absolute left-1 top-1 bottom-1 w-8 rounded-full bg-surface-lowest dark:bg-surface-high shadow-sm border border-border-default/50 transition-transform duration-300 ease-out z-0"></div>
                    
                    <button data-theme="light" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">light_mode</span>
                        <span class="absolute top-[120%] right-0 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">Light</span>
                    </button>
                    
                    <button data-theme="dark" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">dark_mode</span>
                        <span class="absolute top-[120%] right-0 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">Dark</span>
                    </button>
                    
                    <button data-theme="system" class="theme-btn relative z-10 w-8 h-8 flex items-center justify-center rounded-full text-outline transition-colors group">
                        <span class="material-symbols-outlined text-[18px]">desktop_windows</span>
                        <span class="absolute top-[120%] right-0 bg-surface-high text-on-surface px-2 py-1 text-[10px] rounded opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none whitespace-nowrap border border-border-default shadow-lg uppercase tracking-wider font-bold">System</span>
                    </button>
                </div>
            </div>
            
        </div>
    </header>"""

files_to_update = ["index.html", "index1.html", "index2.html", "index3.html", "index4.html"]

for f in files_to_update:
    if not os.path.exists(f):
        continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Let's replace the single main top header block with the new absolute header
    new_content = re.sub(r'(?s)<header class="sticky top-0 w-full z-50[^>]*>.*?</header>', new_header_template, content, count=1)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(new_content)
    print(f"Enforced absolute full-width header on {f}")
