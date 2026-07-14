import re

def rewrite_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    exp_old = r'<div class="bento-grid">[\s\S]*?</div>\s*</div>\s*</section>'
    
    exp_new = """<div class="journey-timeline">
                <div class="journey-line"></div>
                
                <!-- Experience 1 -->
                <div class="journey-step left" data-aos="fade-right">
                    <div class="journey-dot"></div>
                    <div class="bento-item bento-glass journey-card">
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
                </div>

                <!-- Experience 2 -->
                <div class="journey-step right" data-aos="fade-left">
                    <div class="journey-dot"></div>
                    <div class="bento-item bento-glass journey-card">
                        <div class="bento-header">
                            <div class="company-icon bangkit">
                                <i class="fas fa-graduation-cap"></i>
                            </div>
                            <div class="bento-title-group">
                                <h3 class="bento-title">Bangkit Academy 2024</h3>
                                <div class="bento-subtitle">
                                    <span class="company-name">Google, GoTo, Traveloka</span>
                                    <span class="card-divider">&bull;</span>
                                    <span class="card-type">Scholarship Program</span>
                                </div>
                            </div>
                            <div class="bento-date">Feb '24 - Jun '24</div>
                        </div>
                        <div class="bento-body">
                            <p class="bento-paragraph">Selected as one of the 4,650 participants from 55,000 applicants. Mastered Android development (Kotlin) and collaborated on a capstone project integrating mobile, cloud computing, and machine learning.</p>
                        </div>
                        <div class="bento-footer tech-pills">
                            <span>Kotlin</span><span>Firebase</span>
                        </div>
                    </div>
                </div>

                <!-- Experience 3 -->
                <div class="journey-step left" data-aos="fade-right">
                    <div class="journey-dot"></div>
                    <div class="bento-item bento-glass journey-card">
                        <div class="bento-header">
                            <div class="company-icon kaci">
                                <i class="fas fa-bullhorn"></i>
                            </div>
                            <div class="bento-title-group">
                                <h3 class="bento-title">Mobile Developer (KAM)</h3>
                                <div class="bento-subtitle">
                                    <span class="company-name">Student Activity Credit System</span>
                                    <span class="card-divider">&bull;</span>
                                    <span class="card-type">Cross-Degree Collaboration</span>
                                </div>
                            </div>
                            <div class="bento-date">2024 - 2025</div>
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
        </div>
    </section>"""
    
    html = re.sub(exp_old, exp_new, html)

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

def rewrite_css():
    with open('style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    grid_old = r'\.bento-grid \{[\s\S]*?/\* ====== ACHIEVEMENTS ====== \*/'
    
    grid_new = """/* ====== JOURNEY TIMELINE ====== */
.journey-timeline {
    position: relative;
    max-width: 1000px;
    margin: 0 auto;
    padding: 20px 0;
}

.journey-line {
    position: absolute;
    left: 50%;
    transform: translateX(-50%);
    top: 0;
    bottom: 0;
    width: 4px;
    background: linear-gradient(
        to bottom,
        transparent,
        var(--border-color) 5%,
        var(--border-color) 95%,
        transparent
    );
    z-index: 1;
}

.journey-step {
    display: flex;
    justify-content: flex-end;
    padding-right: 50%;
    position: relative;
    margin-bottom: 60px;
    width: 100%;
}

.journey-step.right {
    justify-content: flex-start;
    padding-right: 0;
    padding-left: 50%;
    margin-top: 60px; /* Offset the alternating cards */
}

.journey-step:last-child {
    margin-bottom: 0;
}

.journey-dot {
    position: absolute;
    right: -10px;
    top: 50px;
    width: 20px;
    height: 20px;
    background: var(--bg-card);
    border: 4px solid var(--accent-orange);
    border-radius: 50%;
    z-index: 2;
    box-shadow: 0 0 20px 5px var(--accent-orange-glow);
    transition: var(--transition);
}

.journey-step.right .journey-dot {
    left: -10px;
    right: auto;
    border-color: var(--accent-teal);
    box-shadow: 0 0 20px 5px var(--accent-teal-glow);
}

.journey-card {
    width: 100%;
    margin-right: 50px;
}

.journey-step.right .journey-card {
    margin-right: 0;
    margin-left: 50px;
}

/* Base Bento/Glass styles we keep */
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

.journey-step.right .bento-item::before {
    background: linear-gradient(90deg, transparent, var(--accent-teal), transparent);
}
.journey-step.right .bento-item:hover {
    border-color: rgba(254, 202, 87, 0.2);
}

.bento-header {
    display: flex;
    align-items: flex-start;
    gap: 20px;
    margin-bottom: 24px;
}

.bento-title-group {
    flex: 1;
}

.bento-title {
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 6px;
}

.bento-subtitle {
    font-size: 0.9rem;
}

.bento-date {
    font-family: var(--font-mono);
    font-size: 0.8rem;
    color: var(--accent-teal);
    background: rgba(254, 202, 87, 0.1);
    padding: 8px 16px;
    border-radius: 20px;
    white-space: nowrap;
}

.journey-step.left .bento-date {
    color: var(--accent-orange);
    background: rgba(255, 107, 107, 0.1);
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

.journey-step.right .bento-details li::before {
    background: var(--accent-teal);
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
    gap: 10px;
}

.tech-pills span {
    font-family: var(--font-mono);
    font-size: 0.75rem;
    font-weight: 600;
    padding: 6px 16px;
    background: rgba(0,0,0,0.2);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 100px;
    color: var(--text-muted);
}

@media (max-width: 900px) {
    .journey-line {
        left: 24px;
    }
    .journey-step, .journey-step.right {
        justify-content: flex-start;
        padding-right: 0;
        padding-left: 60px;
        margin-top: 0;
        margin-bottom: 40px;
    }
    .journey-dot {
        left: 14px;
        right: auto;
    }
    .journey-step.right .journey-dot {
        left: 14px;
    }
    .journey-card, .journey-step.right .journey-card {
        margin-right: 0;
        margin-left: 0;
    }
    .bento-header {
        flex-direction: column;
        gap: 16px;
    }
}

/* ====== ACHIEVEMENTS ====== */"""
    
    css = re.sub(grid_old, grid_new, css)

    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)

if __name__ == '__main__':
    rewrite_html()
    rewrite_css()
    print("Journey redesign applied successfully.")
