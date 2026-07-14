import re

def rewrite_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. ABOUT SECTION REDESIGN
    about_old = r'<!-- ====== ABOUT SECTION ====== -->[\s\S]*?<!-- ====== TECHNOLOGIES SECTION ====== -->'
    
    about_new = """<!-- ====== ABOUT SECTION ====== -->
    <section class="about" id="about">
        <div class="section-container">
            <h2 class="section-title-center">About Me</h2>
            <div class="portfolio-underline"></div>
            
            <div class="about-editorial">
                <div class="about-image-wrapper" data-aos="fade-right">
                    <div class="organic-blob"></div>
                    <img src="profile.jpeg" alt="Aditya Iza Nurrahman" class="profile-img-organic">
                    <div class="experience-badge float-badge">
                        <div class="badge-icon"><i class="fas fa-code"></i></div>
                        <div class="badge-text">
                            <span class="badge-label">Experience</span>
                            <span class="badge-title">Fullstack Dev</span>
                        </div>
                    </div>
                </div>
                
                <div class="about-glass-card" data-aos="fade-left" data-aos-delay="100">
                    <div class="glass-content">
                        <p class="lead-text">I'm a fresh graduate Information Systems student at Universitas Pamulang with a strong passion for fullstack development.</p>
                        <p>My journey began at Bangkit Academy 2024, where I honed my skills in Android development using Kotlin, and has since expanded into building robust web applications using Next.js.</p>
                        <p>Lately, I've been diving deep into Flutter for cross-platform mobile apps while simultaneously crafting responsive web experiences that focus on performance and clean design. I enjoy working on real-world projects that solve complex problems across both ecosystems.</p>
                        <p>I'm proficient with REST APIs, Git, MVVM/MVC architectures, and technologies like Firebase, GetX, and Prisma. Whether it's implementing face recognition in mobile apps or building scalable management systems for the web, I thrive on the challenge of learning and adapting to new technologies.</p>
                        <div class="github-link-wrapper">
                            <a href="https://github.com/AdityaIza" target="_blank" class="github-btn">
                                <i class="fab fa-github"></i> github.com/AdityaIza
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ====== TECHNOLOGIES SECTION ====== -->"""
    
    html = re.sub(about_old, about_new, html)

    # 2. EXPERIENCE SECTION REDESIGN
    exp_old = r'<!-- ====== EXPERIENCE SECTION ====== -->[\s\S]*?<!-- ====== ACHIEVEMENTS SECTION ====== -->'
    
    exp_new = """<!-- ====== EXPERIENCE SECTION ====== -->
    <section class="experience" id="experience">
        <div class="section-container">
            <div class="experience-header">
                <span class="section-label">MY JOURNEY</span>
                <h2 class="section-title-center">Experience & Works</h2>
                <div class="portfolio-underline"></div>
            </div>
            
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
                <div class="bento-item bento-glass" data-aos="fade-up" data-aos-delay="100">
                    <div class="bento-header vertical">
                        <div class="company-icon bangkit">
                            <i class="fas fa-graduation-cap"></i>
                        </div>
                        <div class="bento-date small">Feb 2024 - Jun 2024</div>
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
                <div class="bento-item bento-glass" data-aos="fade-up" data-aos-delay="200">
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

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

def rewrite_css():
    with open('style.css', 'r', encoding='utf-8') as f:
        css = f.read()

    about_old = r'/\* ====== ABOUT ====== \*/[\s\S]*?/\* ====== TECHNOLOGIES ====== \*/'
    
    about_new = """/* ====== ABOUT EDITORIAL REDESIGN ====== */
.about {
    padding: 120px 0;
    overflow: hidden;
}

.about-editorial {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: center;
    min-height: 600px;
    margin-top: 40px;
}

.about-image-wrapper {
    position: absolute;
    left: 0;
    width: 45%;
    height: 500px;
    z-index: 1;
}

.organic-blob {
    position: absolute;
    inset: -20px;
    background: linear-gradient(135deg, var(--accent-orange), var(--accent-teal));
    border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
    animation: morph 8s ease-in-out infinite;
    opacity: 0.15;
    z-index: -1;
}

@keyframes morph {
    0% { border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%; }
    25% { border-radius: 58% 42% 75% 25% / 76% 46% 54% 24%; }
    50% { border-radius: 50% 50% 33% 67% / 55% 27% 73% 45%; }
    75% { border-radius: 33% 67% 58% 42% / 63% 68% 32% 37%; }
    100% { border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%; }
}

.profile-img-organic {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 30% 70% 70% 30% / 30% 30% 70% 70%;
    animation: morph 8s ease-in-out infinite both;
    animation-delay: 0.5s;
    transition: var(--transition);
    border: 2px solid rgba(255, 255, 255, 0.1);
    filter: grayscale(15%) contrast(1.1);
}

.about-image-wrapper:hover .profile-img-organic {
    filter: grayscale(0%) contrast(1.2);
    box-shadow: 0 0 40px var(--accent-orange-glow);
}

.float-badge {
    bottom: 40px;
    right: -40px;
    animation: float 6s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-15px); }
}

.about-glass-card {
    position: absolute;
    right: 0;
    width: 65%;
    background: rgba(42, 47, 56, 0.7);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 24px;
    padding: 50px;
    z-index: 2;
    box-shadow: 0 30px 60px rgba(0,0,0,0.4);
    transform: translateY(30px);
}

.glass-content .lead-text {
    font-size: 1.25rem;
    color: var(--text-primary);
    font-weight: 600;
    margin-bottom: 24px;
    line-height: 1.6;
}

.glass-content p {
    color: var(--text-secondary);
    margin-bottom: 16px;
    font-size: 0.95rem;
    line-height: 1.7;
}

.github-link-wrapper {
    margin-top: 32px;
}

.github-btn {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 12px 24px;
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: 12px;
    color: var(--text-primary);
    font-family: var(--font-mono);
    font-size: 0.85rem;
    font-weight: 600;
    transition: var(--transition);
}

.github-btn:hover {
    background: var(--accent-orange);
    color: white;
    border-color: var(--accent-orange);
    transform: translateY(-3px);
    box-shadow: 0 10px 20px var(--accent-orange-glow);
}

@media (max-width: 1024px) {
    .about-editorial {
        flex-direction: column;
        justify-content: flex-start;
        height: auto;
    }
    .about-image-wrapper {
        position: relative;
        width: 80%;
        height: 400px;
        margin: 0 auto 40px;
    }
    .about-glass-card {
        position: relative;
        width: 100%;
        transform: translateY(0);
        padding: 30px;
        right: auto;
    }
}

/* ====== TECHNOLOGIES ====== */"""
    
    css = re.sub(about_old, about_new, css)

    exp_old = r'/\* ====== EXPERIENCE ====== \*/[\s\S]*?/\* ====== ACHIEVEMENTS ====== \*/'
    
    exp_new = """/* ====== EXPERIENCE BENTO GRID ====== */
.experience {
    padding: 120px 0;
    background: linear-gradient(to bottom, var(--bg-primary) 0%, var(--bg-secondary) 100%);
}

.experience-header {
    text-align: center;
    margin-bottom: 60px;
}

.bento-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-auto-rows: minmax(300px, auto);
    gap: 24px;
}

.bento-item {
    background: rgba(42, 47, 56, 0.4);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
    border-radius: 24px;
    padding: 32px;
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
    padding-left: 20px;
    color: var(--text-secondary);
    font-size: 0.9rem;
    line-height: 1.6;
}

.bento-details li::before {
    content: '';
    position: absolute;
    left: 0;
    top: 10px;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--accent-orange);
}

.bento-paragraph {
    color: var(--text-secondary);
    font-size: 0.9rem;
    line-height: 1.7;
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
    
    css = re.sub(exp_old, exp_new, css)

    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)

if __name__ == '__main__':
    rewrite_html()
    rewrite_css()
    print("Redesign applied successfully.")
