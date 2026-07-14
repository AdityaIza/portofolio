import re

def rewrite_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    exp_old = r'<div class="journey-timeline">[\s\S]*?</div>\s*</div>\s*</section>'
    
    exp_new = """<div class="stacking-container">
                
                <!-- Experience 1 -->
                <div class="stacking-card bento-glass">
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

                <!-- Experience 2 -->
                <div class="stacking-card bento-glass">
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

                <!-- Experience 3 -->
                <div class="stacking-card bento-glass">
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
    </section>"""
    
    html = re.sub(exp_old, exp_new, html)

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

def rewrite_css():
    with open('style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    # The grid_old regex needs to match the journey timeline CSS we added earlier.
    exp_old = r'/\* ====== JOURNEY TIMELINE ====== \*/[\s\S]*?/\* ====== ACHIEVEMENTS ====== \*/'
    
    exp_new = """/* ====== STACKING CARDS JOURNEY ====== */
.stacking-container {
    position: relative;
    max-width: 900px;
    margin: 0 auto;
    padding: 20px 0 100px 0;
    display: flex;
    flex-direction: column;
    gap: 40px; /* spacing between cards before they stick */
}

/* Redefining bento-glass for solid stacking */
.stacking-card {
    position: sticky;
    top: 100px; /* Base stick height */
    
    /* We use solid background instead of blur so underlying text doesn't clash */
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 24px;
    padding: 40px;
    display: flex;
    flex-direction: column;
    box-shadow: 0 -15px 30px rgba(0,0,0,0.5); /* Shadow on top to distinguish stacked layers */
    transition: transform 0.3s ease;
    z-index: 10;
}

/* Progressive top sticking logic for stagger effect */
.stacking-card:nth-child(1) {
    top: 100px;
    z-index: 11;
}

.stacking-card:nth-child(2) {
    top: 130px;
    z-index: 12;
}

.stacking-card:nth-child(3) {
    top: 160px;
    z-index: 13;
}

/* Decorative top border */
.stacking-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; height: 4px;
    background: linear-gradient(90deg, var(--accent-orange), var(--accent-teal));
    border-top-left-radius: 24px;
    border-top-right-radius: 24px;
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

.stacking-card:nth-child(odd) .bento-date {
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

.stacking-card:nth-child(even) .bento-details li::before {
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
    .bento-header {
        flex-direction: column;
        gap: 16px;
    }
}

/* ====== ACHIEVEMENTS ====== */"""
    
    css = re.sub(exp_old, exp_new, css)

    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)

if __name__ == '__main__':
    rewrite_html()
    rewrite_css()
    print("Stacking redesign applied successfully.")
