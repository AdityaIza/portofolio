(function () {
  'use strict';

  var CASE_STUDIES = {
    'brd-platform': {
      org: 'Telkomsel Smart Office (via PT Infomedia Nusantara)',
      title: 'Centralized BRD Management & LLM Solution Review Platform',
      problem: 'Customer Care Management teams previously maintained 50+ Business Requirement Documents as scattered Word files on individual laptops, creating version drift, manual review bottlenecks, and no shared search across initiatives.',
      architecture: 'Built as a full-stack Next.js and React web application backed by Bun, ElysiaJS, Prisma ORM, and PostgreSQL, exposing 41 OpenAPI/Swagger REST endpoints with per-user chat isolation for Gemini and Claude API calls.',
      deliverables: [
        'Five-step BRD generator wizard replacing scattered local Word files with automated Word (.docx) and PDF export.',
        'Five-role RBAC governance with 10-stage Kanban portfolio tracking, structured revision loops, and full audit trails.',
        'Interactive LLM document Q&A, UI prototype review, and Recharts operational dashboards adopted department-wide.'
      ],
      accessLabel: 'Internal enterprise platform (source code and internal workflows under NDA).'
    },
    'compliance-platform': {
      org: 'Telkomsel Smart Office (via PT Infomedia Nusantara)',
      title: 'National GraPARI Operational & Compliance Platform',
      problem: 'Nationwide operations across 480+ GraPARI outlets in all 4 Indonesian Areas (3,050+ employees, 680+ accounts, 76 partners) required a reliable, self-hosted rebuild to manage outlet profiles, weighted compliance checklists, partner fee reporting, and reconciliation approvals without manual spreadsheet errors.',
      architecture: 'Rebuilt end-to-end in Python and Flask (8 core operational modules, 60 routes, 34 templates) backed by PostgreSQL and isolated Docker Compose deployment, guarded by 26 automated pytest unit and integration tests.',
      deliverables: [
        'National outlet directory across all 4 operational Areas and 480+ GraPARI outlets with coordinate mapping, 35 equipment parameters, and 117 official weighted operational criteria.',
        'Bulk CSV and Excel import/export pipelines covering operational plans, 60-criteria compliance audits, and quarterly fee summaries.',
        'Maker-checker approval workflows, authenticated evidence downloads, RBAC user administration, and full 8-module live UAT verification (0 JS/500 errors, 12 prioritized defects documented).'
      ],
      accessLabel: 'Internal enterprise platform (source code and internal workflows under NDA).'
    },
    'fwc': {
      org: 'PT Kereta Cepat Indonesia China (KCIC)',
      title: 'Frequent Woosh Card (FWC) Platform',
      problem: 'Membership registration, ticketing workflows, and discount voucher coordination across Whoosh stations previously relied heavily on manual cross-department handoffs.',
      architecture: 'Full-stack web platform built with Next.js, Bun, ElysiaJS, Prisma ORM, and PostgreSQL, protected with Cloudflare, Firebase, and reCAPTCHA for production station workloads.',
      deliverables: [
        'Deployed live across all 4 Whoosh High-Speed Rail stations and promoted publicly on Whoosh trains and KCIC official Instagram channels.',
        'Adopted across Finance, Marketing, Customer Care, and Sales departments to automate end-to-end membership and voucher workflows.',
        'Reduced approximately 80% of previously manual operational processes.'
      ],
      accessLabel: 'Internal production system at KCIC (source code under NDA).'
    },
    'kpi-system': {
      org: 'PT Kereta Cepat Indonesia China (KCIC)',
      title: 'KCIC KPI Management System',
      problem: 'Tracking departmental KPIs across more than 2,000 employees required consistent data capture and scalable reporting without coupling every department into one monolith.',
      architecture: 'Structured using Microservices architecture and Docker containers with Next.js frontend dashboards and PostgreSQL persistence.',
      deliverables: [
        'Live in production and rolled out company-wide across 2,000+ KCIC employees for standardized departmental performance tracking.',
        'Delivered through daily standups, weekly progress reviews, and containerized deployment with QA, Product Owner, and DevOps teams via Jira and Git.'
      ],
      accessLabel: 'Internal production system at KCIC (source code under NDA).'
    },
    'kawa': {
      org: 'Pamulang University (S1 Information Systems & S2 Informatics)',
      title: 'KAWA (Kredit Aktivitas Mahasiswa)',
      problem: 'Campus student conduct reporting and Kredit Aktivitas Mahasiswa point adjustments were handled manually on paper, slowing officer follow-up and record reconciliation.',
      architecture: 'Flutter mobile client communicating with REST APIs, Firebase authentication, camera capture, and CCTV facial recognition services.',
      deliverables: [
        'Digitized the full workflow from violation capture and officer notification to credit point deduction and student summons.',
        'Secured IDR 150,000,000 in incubation funding for continued development.',
        'Registered as an official copyrighted computer program with Indonesia Directorate General of Intellectual Property (DJKI).'
      ],
      accessLabel: 'University collaboration under NDA; copyright registered with DJKI.'
    },
    'pangankita': {
      org: 'Bangkit Academy 2024 (Google, GoTo & Traveloka)',
      title: 'PanganKita Direct Agricultural Platform',
      problem: 'Smallholder farmers often face long intermediary chains that reduce price transparency and margins between harvest and retail consumers.',
      architecture: 'Native Android application written in Kotlin with Retrofit networking, TensorFlow Lite food classification, and a Google Cloud backend built by a 7-person cross-functional team.',
      deliverables: [
        'Implemented direct farmer-to-consumer listing and discovery flows in Kotlin.',
        'Integrated machine-learning produce classification with cloud APIs and presented the live build to Google, GoTo, and Traveloka judges.'
      ],
      accessLabel: 'Open source capstone organization on GitHub.',
      repoUrl: 'https://github.com/pangan-kita'
    }
  };

  var root = document.documentElement;
  var themeToggle = document.getElementById('theme-toggle');
  var themeLabel = document.getElementById('theme-toggle-label');

  function syncThemeControl() {
    var isDark = root.getAttribute('data-theme') === 'dark';
    if (themeToggle) {
      themeToggle.setAttribute('aria-pressed', String(isDark));
    }
    if (themeLabel) {
      themeLabel.textContent = isDark ? 'Light' : 'Dark';
    }
  }

  syncThemeControl();

  if (themeToggle) {
    themeToggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try {
        localStorage.setItem('aditya-theme', next);
      } catch (e) {
        // Ignore storage errors in restricted browsing contexts.
      }
      syncThemeControl();
    });
  }

  var menuToggle = document.getElementById('menu-toggle');
  var mobileDrawer = document.getElementById('mobile-drawer');
  var drawerClose = document.getElementById('drawer-close');

  function setDrawerOpen(open) {
    if (!mobileDrawer || !menuToggle) return;
    mobileDrawer.hidden = !open;
    menuToggle.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open && drawerClose) {
      drawerClose.focus();
    } else if (!open) {
      menuToggle.focus();
    }
  }

  if (menuToggle && mobileDrawer) {
    menuToggle.addEventListener('click', function () {
      setDrawerOpen(mobileDrawer.hidden);
    });

    if (drawerClose) {
      drawerClose.addEventListener('click', function () {
        setDrawerOpen(false);
      });
    }

    mobileDrawer.addEventListener('click', function (e) {
      if (e.target.hasAttribute('data-close-drawer') || e.target.classList.contains('mobile-nav-link')) {
        setDrawerOpen(false);
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !mobileDrawer.hidden) {
        setDrawerOpen(false);
      }
    });
  }

  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-link'));
  var sections = Array.prototype.slice.call(document.querySelectorAll('main section[id]'));

  if ('IntersectionObserver' in window && sections.length && navLinks.length) {
    var sectionObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var activeId = entry.target.getAttribute('id');
        navLinks.forEach(function (link) {
          if (link.getAttribute('data-section') === activeId) {
            link.setAttribute('aria-current', 'location');
          } else {
            link.removeAttribute('aria-current');
          }
        });
      });
    }, { rootMargin: '-25% 0px -60% 0px', threshold: 0 });

    sections.forEach(function (sec) {
      sectionObserver.observe(sec);
    });
  }

  var filterBtns = Array.prototype.slice.call(document.querySelectorAll('.filter-btn'));
  var projectCards = Array.prototype.slice.call(document.querySelectorAll('#projects-grid .project-card'));
  var searchInput = document.getElementById('project-search');
  var projectsStatus = document.getElementById('projects-status');
  var projectsEmpty = document.getElementById('projects-empty');
  var resetProjectsBtn = document.getElementById('reset-projects');
  var activeCategory = 'all';

  function applyProjectFilters() {
    var query = searchInput ? searchInput.value.trim().toLowerCase() : '';
    var visibleCount = 0;
    var visibleSecondary = [];

    projectCards.forEach(function (card) {
      card.classList.remove('is-solo-last');
      var cats = (card.getAttribute('data-categories') || '').split(/\s+/);
      var keywords = (card.getAttribute('data-keywords') || '') + ' ' + card.textContent.toLowerCase();
      var matchesCat = activeCategory === 'all' || cats.indexOf(activeCategory) !== -1;
      var matchesQuery = !query || keywords.indexOf(query) !== -1;
      var show = matchesCat && matchesQuery;
      card.hidden = !show;
      if (show) {
        visibleCount += 1;
        if (!card.classList.contains('project-flagship')) {
          visibleSecondary.push(card);
        }
      }
    });

    if (visibleSecondary.length % 2 === 1) {
      visibleSecondary[visibleSecondary.length - 1].classList.add('is-solo-last');
    }

    if (projectsStatus) {
      projectsStatus.textContent = 'Showing ' + visibleCount + ' of ' + projectCards.length + ' projects';
    }
    if (projectsEmpty) {
      projectsEmpty.hidden = visibleCount > 0;
    }
  }

  applyProjectFilters();

  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      activeCategory = btn.getAttribute('data-filter') || 'all';
      filterBtns.forEach(function (b) {
        var active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      applyProjectFilters();
    });
  });

  if (searchInput) {
    searchInput.addEventListener('input', applyProjectFilters);
  }

  if (resetProjectsBtn) {
    resetProjectsBtn.addEventListener('click', function () {
      activeCategory = 'all';
      if (searchInput) searchInput.value = '';
      filterBtns.forEach(function (b) {
        var active = b.getAttribute('data-filter') === 'all';
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      applyProjectFilters();
    });
  }

  var lastDialogTrigger = null;

  function wireDialogClose(dialog) {
    if (!dialog) return;
    dialog.addEventListener('click', function (e) {
      if (e.target === dialog || e.target.hasAttribute('data-close-dialog')) {
        dialog.close();
      }
    });
    dialog.addEventListener('close', function () {
      if (lastDialogTrigger && typeof lastDialogTrigger.focus === 'function') {
        lastDialogTrigger.focus();
      }
    });
  }

  var caseDialog = document.getElementById('case-dialog');
  var caseOrg = document.getElementById('case-dialog-org');
  var caseTitle = document.getElementById('case-dialog-title');
  var caseBody = document.getElementById('case-dialog-body');
  var caseFoot = document.getElementById('case-dialog-foot');
  wireDialogClose(caseDialog);

  document.querySelectorAll('[data-open-case]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var id = btn.getAttribute('data-open-case');
      var data = CASE_STUDIES[id];
      if (!data || !caseDialog) return;

      lastDialogTrigger = btn;
      caseOrg.textContent = data.org;
      caseTitle.textContent = data.title;

      caseBody.replaceChildren();

      var hProblem = document.createElement('h3');
      hProblem.textContent = 'Problem Context';
      var pProblem = document.createElement('p');
      pProblem.textContent = data.problem;

      var hArch = document.createElement('h3');
      hArch.textContent = 'Architecture & Stack';
      var pArch = document.createElement('p');
      pArch.textContent = data.architecture;

      var hDel = document.createElement('h3');
      hDel.textContent = 'Key Deliverables';
      var ul = document.createElement('ul');
      data.deliverables.forEach(function (item) {
        var li = document.createElement('li');
        li.textContent = item;
        ul.appendChild(li);
      });

      var hAccess = document.createElement('h3');
      hAccess.textContent = 'Access';
      var pAccess = document.createElement('p');
      pAccess.textContent = data.accessLabel;

      caseBody.append(hProblem, pProblem, hArch, pArch, hDel, ul, hAccess, pAccess);

      caseFoot.replaceChildren();
      if (data.repoUrl) {
        var repoLink = document.createElement('a');
        repoLink.href = data.repoUrl;
        repoLink.target = '_blank';
        repoLink.rel = 'noopener noreferrer';
        repoLink.className = 'btn btn-primary btn-sm';
        repoLink.textContent = 'Open GitHub repository';
        caseFoot.appendChild(repoLink);
      }
      var closeBtn = document.createElement('button');
      closeBtn.type = 'button';
      closeBtn.className = 'btn btn-secondary btn-sm';
      closeBtn.textContent = 'Close';
      closeBtn.setAttribute('data-close-dialog', '');
      caseFoot.appendChild(closeBtn);

      caseDialog.showModal();
    });
  });

  var toggleCertsBtn = document.getElementById('toggle-certs');
  var certExtraList = document.getElementById('cert-extra-list');

  if (toggleCertsBtn && certExtraList) {
    toggleCertsBtn.addEventListener('click', function () {
      var willShow = certExtraList.hidden;
      certExtraList.hidden = !willShow;
      toggleCertsBtn.setAttribute('aria-expanded', String(willShow));
      toggleCertsBtn.textContent = willShow ? 'Show fewer certificates' : 'Show all 11 certificates';
    });
  }

  var certDialog = document.getElementById('cert-dialog');
  var certDialogId = document.getElementById('cert-dialog-id');
  var certDialogTitle = document.getElementById('cert-dialog-title');
  var certDialogImg = document.getElementById('cert-dialog-img');
  var certDialogVerify = document.getElementById('cert-dialog-verify');
  var certLoading = document.getElementById('cert-loading');
  var certError = document.getElementById('cert-error');
  wireDialogClose(certDialog);

  if (certDialogImg) {
    certDialogImg.addEventListener('load', function () {
      certLoading.hidden = true;
      certError.hidden = true;
      certDialogImg.hidden = false;
    });
    certDialogImg.addEventListener('error', function () {
      certLoading.hidden = true;
      certDialogImg.hidden = true;
      certError.hidden = false;
    });
  }

  document.querySelectorAll('[data-cert-img]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!certDialog) return;
      lastDialogTrigger = btn;
      var imgSrc = btn.getAttribute('data-cert-img');
      var title = btn.getAttribute('data-cert-title') || 'Certificate preview';
      var id = btn.getAttribute('data-cert-id') || '';
      var verifyUrl = btn.getAttribute('data-cert-url') || '#';

      certDialogId.textContent = 'Dicoding Credential ID: ' + id;
      certDialogTitle.textContent = title;
      certDialogVerify.href = verifyUrl;

      certLoading.hidden = false;
      certError.hidden = true;
      certDialogImg.hidden = true;
      certDialogImg.alt = title + ' certificate';
      certDialogImg.src = imgSrc;

      if (certDialogImg.complete && certDialogImg.naturalWidth > 0) {
        certLoading.hidden = true;
        certDialogImg.hidden = false;
      }

      certDialog.showModal();
    });
  });

  var photoDialog = document.getElementById('photo-dialog');
  var photoDialogTag = document.getElementById('photo-dialog-tag');
  var photoDialogTitle = document.getElementById('photo-dialog-title');
  var photoDialogImg = document.getElementById('photo-dialog-img');
  var photoDialogCaption = document.getElementById('photo-dialog-caption');
  wireDialogClose(photoDialog);

  document.querySelectorAll('[data-photo-src]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      if (!photoDialog) return;
      lastDialogTrigger = btn;
      var src = btn.getAttribute('data-photo-src');
      var tag = btn.getAttribute('data-photo-tag') || 'Beyond Work';
      var title = btn.getAttribute('data-photo-title') || tag;
      var caption = btn.getAttribute('data-photo-caption') || '';
      var imgEl = btn.querySelector('img');
      var alt = imgEl ? imgEl.getAttribute('alt') : caption;

      photoDialogTag.textContent = tag;
      photoDialogTitle.textContent = title;
      photoDialogImg.src = src;
      photoDialogImg.alt = alt || '';
      photoDialogCaption.textContent = caption;
      photoDialog.showModal();
    });
  });

  // Assemble contact address at runtime to deter static HTML email-scraping bots.
  function resolveContactEmail() {
    var user = [97, 100, 105, 116, 121, 97, 105, 122, 97, 53, 54]
      .map(function (c) { return String.fromCharCode(c); })
      .join('');
    var domain = ['gmail', 'com'].join('.');
    return user + '@' + domain;
  }

  document.querySelectorAll('[data-mail-trigger]').forEach(function (link) {
    link.addEventListener('click', function (e) {
      e.preventDefault();
      window.location.href = 'mailto:' + resolveContactEmail();
    });
  });

  var copyEmailBtn = document.getElementById('copy-email-btn');
  var copyFeedback = document.getElementById('copy-feedback');

  if (copyEmailBtn && copyFeedback) {
    copyEmailBtn.addEventListener('click', function () {
      var addr = resolveContactEmail();

      function showSuccess() {
        copyFeedback.textContent = 'Copied ' + addr + ' to clipboard.';
      }

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(addr).then(showSuccess).catch(function () {
          copyFeedback.textContent = 'Email address: ' + addr;
        });
      } else {
        var temp = document.createElement('textarea');
        temp.value = addr;
        temp.setAttribute('readonly', '');
        temp.style.position = 'absolute';
        temp.style.left = '-9999px';
        document.body.appendChild(temp);
        temp.select();
        try {
          document.execCommand('copy');
          showSuccess();
        } catch (e) {
          copyFeedback.textContent = 'Email address: ' + addr;
        }
        document.body.removeChild(temp);
      }
    });
  }
})();
