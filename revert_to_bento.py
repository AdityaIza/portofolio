import re

def rewrite_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    exp_old = r'<section class="experience" id="experience">[\s\S]*?<!-- ====== ACHIEVEMENTS SECTION ====== -->'
    
    exp_new = """<section class="experience" id="experience">
        <div class="section-container relative">
            
            <div class="experience-header">
                <span class="section-label">MY JOURNEY</span>
                <h2 class="section-title-center">Experience & Works</h2>
                <div class="section-dots">
                    <span class="dot-line"></span>
                    <span class="dot orange"></span>
                    <span class="dot teal"></span>
                </div>
            </div>
            
            <!-- Subtle background path to signify journey -->
            <svg class="journey-bg-path" viewBox="0 0 1000 600" preserveAspectRatio="none">
                <path d="M 0,100 C 400,-100 600,600 1000,200" fill="none" stroke="url(#gradient)" stroke-width="4" stroke-dasharray="15 15" opacity="0.3"/>
                <defs>
                    <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stop-color="#ff6b6b" />
                        <stop offset="100%" stop-color="#feca57" />
                    </linearGradient>
                </defs>
            </svg>

            <div class="bento-grid">
                <!-- Experience 1 (Wide & Featured) -->
                <div class="bento-item wide bento-glass" data-aos="fade-up">
                    <div class="bento-header">
                        <div class="company-icon">
                            <i class="fas fa-train"></i>
                        </div>
                        <div class="bento-title-group">
                            <h3 class="bento-title">Assist HPIT in Internal Dev</h3>
                            <div class="bento-subtitle">
                                <span class="company-name">PT Kereta Cepat Indonesia China</span>
                                <span class="card-divider">&bull;</span>
                                <span class="card-type">Internship</span>
                            </div>
                        </div>
                        <div class="bento-date">Dec 2025 - Jun 2026</div>
                    </div>
                    <div class="bento-body">
                        <ul class="bento-details">
                            <li>Develop and enhance internal application UI/UX using modern web frameworks including <b>Next.js, React, Vue, and Nuxt</b>.</li>
                            <li>Build and maintain cross-platform mobile applications for Android and iOS using <b>Flutter, React Native, and Kotlin</b>.</li>
                            <li>Manage complex application logic and integrate APIs with robust back-end services utilizing <b>Node.js, Bun, and Elysia</b>.</li>
                            <li>Implement security solutions leveraging <b>Cloudflare, Firebase, and reCAPTCHA</b>.</li>
                        </ul>
                    </div>
                    <div class="bento-footer tech-pills">
                        <span>Next.js</span><span>Elysia JS</span><span>Bun</span><span>PostgreSQL</span>
                    </div>
                </div>

                <!-- Experience 2 (Square) -->
                <div class="bento-item bento-glass" data-aos="fade-up">
                    <div class="bento-header vertical">
                        <div class="company-icon bangkit">
                            <i class="fas fa-graduation-cap"></i>
                        </div>
                        <div class="bento-date small">Feb '24 - Jun '24</div>
                    </div>
                    <h3 class="bento-title mt-3">Bangkit Academy 2024</h3>
                    <div class="bento-subtitle mb-3">
                        <span class="company-name">Google, GoTo, Traveloka</span><br>
                        <span class="card-type">Scholarship Program</span>
                    </div>
                    <div class="bento-body">
                        <p class="bento-paragraph">Selected as one of the 4,650 participants from 55,000 applicants. Mastered Android development (Kotlin) and collaborated on a capstone project integrating mobile, cloud computing, and machine learning.</p>
                    </div>
                    <div class="bento-footer tech-pills">
                        <span>Kotlin</span><span>Firebase</span>
                    </div>
                </div>

                <!-- Experience 3 (Square / Tall) -->
                <div class="bento-item bento-glass" data-aos="fade-up">
                    <div class="bento-header vertical">
                        <div class="company-icon kaci">
                            <i class="fas fa-bullhorn"></i>
                        </div>
                        <div class="bento-date small">2024 - 2025</div>
                    </div>
                    <h3 class="bento-title mt-3">Mobile Developer (KAM)</h3>
                    <div class="bento-subtitle mb-3">
                        <span class="company-name">Student Activity Credit System</span><br>
                        <span class="card-type">Cross-Degree Collaboration</span>
                    </div>
                    <div class="bento-body">
                        <p class="bento-paragraph">Developed a mobile reporting system for student violations using <b>Flutter</b> and <b>Machine Learning</b>. The project holds a formal valuation exceeding <b>100 Million IDR</b>.</p>
                    </div>
                    <div class="bento-footer tech-pills">
                        <span>Flutter</span><span>REST API</span><span>ML</span>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ====== ACHIEVEMENTS SECTION ====== -->"""
    
    html = re.sub(exp_old, exp_new, html)
    with open('index.html', 'w', encoding='utf-8') as f: f.write(html)


def rewrite_css():
    with open('style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    css_old = r'/\* ====== STACKING CARDS JOURNEY ====== \*/[\s\S]*?/\* ====== ACHIEVEMENTS ====== \*/'
    
    css_new = """/* ====== EXPERIENCE BENTO GRID ====== */
.experience {
    padding: 120px 0;
    background: linear-gradient(to bottom, var(--bg-primary) 0%, var(--bg-secondary) 100%);
    position: relative;
}

.relative { position: relative; }

.journey-bg-path {
    position: absolute;
    top: 20%;
    left: 0;
    width: 100%;
    height: 60%;
    pointer-events: none;
    z-index: 0;
}

.experience-header {
    text-align: center;
    margin-bottom: 80px;
    position: relative;
    z-index: 2;
}

.bento-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-auto-rows: minmax(320px, auto);
    gap: 32px;
    position: relative;
    z-index: 2;
}

.bento-item {
    background: rgba(42, 47, 56, 0.4);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: 24px;
    padding: 40px;
    display: flex;
    flex-direction: column;
    transition: var(--transition);
    position: relative;
    overflow: hidden;
}

.bento-item::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, transparent, var(--accent-orange), transparent);
    transform: translateX(-100%);
    transition: transform 0.6s ease;
}

.bento-item:hover {
    transform: translateY(-8px);
    background: rgba(42, 47, 56, 0.6);
    border-color: rgba(255, 107, 107, 0.2);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
}

.bento-item:hover::before {
    transform: translateX(100%);
}

.bento-item.wide {
    grid-column: span 2;
}

.bento-header {
    display: flex;
    align-items: flex-start;
    gap: 16px;
    margin-bottom: 24px;
}

.bento-header.vertical {
    flex-direction: column;
    gap: 20px;
}

.bento-title-group {
    flex: 1;
}

.bento-title {
    font-size: 1.25rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 4px;
}

.mt-3 { margin-top: 12px; }
.mb-3 { margin-bottom: 12px; }

.bento-subtitle {
    font-size: 0.85rem;
}

.bento-date {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    color: var(--accent-teal);
    background: rgba(254, 202, 87, 0.1);
    padding: 6px 12px;
    border-radius: 20px;
}

.bento-date.small {
    padding: 4px 10px;
    font-size: 0.7rem;
}

.bento-body {
    flex: 1;
}

.bento-details {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.bento-details li {
    position: relative;
    padding-left: 24px;
    color: var(--text-secondary);
    font-size: 0.95rem;
    line-height: 1.8;
    margin-bottom: 12px;
}

.bento-details li::before {
    content: '';
    position: absolute;
    left: 0;
    top: 12px;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent-orange);
}

.bento-paragraph {
    color: var(--text-secondary);
    font-size: 0.95rem;
    line-height: 1.8;
}

.bento-footer {
    margin-top: 24px;
    padding-top: 24px;
    border-top: 1px solid rgba(255,255,255,0.05);
}

.tech-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

.tech-pills span {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    font-weight: 600;
    padding: 6px 14px;
    background: rgba(0,0,0,0.2);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 100px;
    color: var(--text-muted);
}

@media (max-width: 900px) {
    .bento-grid {
        grid-template-columns: 1fr;
    }
    .bento-item.wide {
        grid-column: span 1;
    }
}

/* ====== ACHIEVEMENTS ====== */"""

    css = re.sub(css_old, css_new, css)
    with open('style.css', 'w', encoding='utf-8') as f: f.write(css)

if __name__ == '__main__':
    rewrite_html()
    rewrite_css()
    print("Reverted to staggered bento.")
