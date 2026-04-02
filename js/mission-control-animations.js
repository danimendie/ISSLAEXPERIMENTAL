/* ============================================
   ISSLA RISK — MISSION CONTROL ANIMATIONS
   GSAP + ScrollTrigger utilities
   Surgical. Precise. Covert.
   ============================================ */
(function() {
  'use strict';

  var isslaAnimations = window.isslaAnimations = window.isslaAnimations || {};

  /* --- REDUCED MOTION CHECK --- */
  var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ============================================
     1. MISSION BAR — staggered entrance
     ============================================ */
  isslaAnimations.initMissionBar = function() {
    if (typeof gsap === 'undefined') return;
    if (reducedMotion) return;

    var items = document.querySelectorAll('.mission-item');
    if (!items.length) return;

    gsap.from(items, {
      opacity: 0,
      y: -10,
      duration: 0.4,
      stagger: 0.08,
      ease: 'power2.out',
      delay: 0.3
    });
  };

  /* ============================================
     2. HERO — mission briefing entrance
     ============================================ */
  isslaAnimations.initMissionHero = function() {
    if (typeof gsap === 'undefined') return;

    var tl = gsap.timeline({ delay: 0.2 });

    if (reducedMotion) {
      gsap.set(['.hero-tag', '.hero-title', '.hero-sub', '.hero-ctas', '.hero-stats'], {
        opacity: 1
      });
      return;
    }

    tl.from('.hero-tag', { opacity: 0, y: 20, duration: 0.6, ease: 'power2.out' })
      .from('.hero-title', { opacity: 0, y: 30, duration: 0.8, ease: 'power2.out' }, '-=0.3')
      .from('.hero-sub', { opacity: 0, y: 20, duration: 0.6, ease: 'power2.out' }, '-=0.4')
      .from('.hero-ctas .btn', { opacity: 0, y: 15, duration: 0.5, stagger: 0.1, ease: 'power2.out' }, '-=0.3')
      .from('.hero-stats', { opacity: 0, y: 15, duration: 0.5, ease: 'power2.out' }, '-=0.2')
      .from('.hero-corner', { opacity: 0, scale: 0.5, duration: 0.4, stagger: 0.1, ease: 'power2.out' }, '-=0.6');

    // Subtle continuous pulse on title accent
    gsap.to('.hero-title em', {
      textShadow: '0 0 30px rgba(0,240,255,0.4)',
      duration: 2,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut'
    });
  };

  /* ============================================
     3. PAIN CARDS — fear reveals
     ============================================ */
  isslaAnimations.initPainCards = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var cards = document.querySelectorAll('.pain-card');
    if (!cards.length) return;

    cards.forEach(function(card, i) {
      gsap.from(card, {
        scrollTrigger: {
          trigger: card,
          start: 'top 85%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        y: 40,
        duration: 0.7,
        delay: i * 0.1,
        ease: 'power2.out'
      });
    });
  };

  /* ============================================
     4. SERVICE TABS — panel transitions
     ============================================ */
  isslaAnimations.initServiceTabs = function() {
    var tabs = document.querySelectorAll('.service-tab');
    var panels = document.querySelectorAll('.service-panel');

    if (!tabs.length) return;

    tabs.forEach(function(tab) {
      tab.addEventListener('click', function() {
        var target = tab.getAttribute('data-tab');

        // Update tabs
        tabs.forEach(function(t) { t.classList.remove('active'); });
        tab.classList.add('active');

        // Animate panel switch
        panels.forEach(function(panel) {
          if (panel.id === 'panel-' + target) {
            if (reducedMotion) {
              panel.classList.add('active');
              panel.style.display = 'block';
            } else {
              panel.classList.add('active');
              gsap.from(panel, {
                opacity: 0,
                x: 20,
                duration: 0.4,
                ease: 'power2.out'
              });
            }
          } else {
            panel.classList.remove('active');
          }
        });
      });
    });

    // First tab active by default
    if (panels.length && !document.querySelector('.service-panel.active')) {
      panels[0].classList.add('active');
    }
  };

  /* ============================================
     5. METHOD STREAMS — surgical reveals
     ============================================ */
  isslaAnimations.initMethodStreams = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var streams = document.querySelectorAll('.method-stream');
    if (!streams.length) return;

    streams.forEach(function(stream, i) {
      gsap.from(stream, {
        scrollTrigger: {
          trigger: stream,
          start: 'top 80%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        y: 50,
        rotateX: 10,
        duration: 0.8,
        delay: i * 0.15,
        ease: 'power2.out'
      });
    });
  };

  /* ============================================
     6. CASE CARDS — classified reveal
     ============================================ */
  isslaAnimations.initCaseCards = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var cards = document.querySelectorAll('.case-card');
    if (!cards.length) return;

    cards.forEach(function(card, i) {
      gsap.from(card, {
        scrollTrigger: {
          trigger: card,
          start: 'top 80%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        y: 40,
        duration: 0.7,
        delay: i * 0.12,
        ease: 'power2.out'
      });
    });
  };

  /* ============================================
     7. SATELLITE MAP — city dots animation
     ============================================ */
  isslaAnimations.initCoverageMap = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var mapWrap = document.querySelector('.map-viewport');
    var infoPanel = document.querySelector('.map-info-panel');

    if (mapWrap) {
      gsap.from(mapWrap, {
        scrollTrigger: {
          trigger: mapWrap,
          start: 'top 80%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        y: 30,
        duration: 0.8,
        ease: 'power2.out'
      });
    }

    if (infoPanel) {
      gsap.from(infoPanel, {
        scrollTrigger: {
          trigger: infoPanel,
          start: 'top 80%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        x: 20,
        duration: 0.6,
        delay: 0.2,
        ease: 'power2.out'
      });
    }

    // Country buttons update info panel
    var countryBtns = document.querySelectorAll('.map-country-btn');
    var countryName = document.getElementById('map-country-name');

    countryBtns.forEach(function(btn) {
      btn.addEventListener('click', function() {
        countryBtns.forEach(function(b) { b.classList.remove('active'); });
        btn.classList.add('active');
        if (countryName) {
          countryName.textContent = btn.getAttribute('data-country-name') || 'All Regions';
        }
      });
    });
  };

  /* ============================================
     8. SECTION FADES — general scroll reveals
     ============================================ */
  isslaAnimations.initSectionReveals = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var reveals = document.querySelectorAll('.section-header, .section-eyebrow, .section-title, .section-sub');
    if (!reveals.length) return;

    reveals.forEach(function(el) {
      gsap.from(el, {
        scrollTrigger: {
          trigger: el,
          start: 'top 85%',
          toggleActions: 'play none none none'
        },
        opacity: 0,
        y: 25,
        duration: 0.6,
        ease: 'power2.out'
      });
    });
  };

  /* ============================================
     9. CTA SECTION — mission request
     ============================================ */
  isslaAnimations.initCTASection = function() {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    var cta = document.querySelector('.cta-inner');
    if (!cta) return;

    var tl = gsap.timeline({
      scrollTrigger: {
        trigger: cta,
        start: 'top 80%',
        toggleActions: 'play none none none'
      }
    });

    if (reducedMotion) {
      gsap.set(cta.children, { opacity: 1 });
      return;
    }

    tl.from('.cta-stamp', { opacity: 0, scale: 0.8, rotate: -10, duration: 0.5, ease: 'back.out(1.5)' })
      .from('.cta-title', { opacity: 0, y: 30, duration: 0.6, ease: 'power2.out' }, '-=0.2')
      .from('.cta-sub', { opacity: 0, y: 20, duration: 0.5, ease: 'power2.out' }, '-=0.3')
      .from('.cta-details .cta-detail', { opacity: 0, y: 15, duration: 0.4, stagger: 0.1, ease: 'power2.out' }, '-=0.2')
      .from('.cta-inner .btn', { opacity: 0, y: 15, duration: 0.4, ease: 'power2.out' }, '-=0.2');
  };

  /* ============================================
     10. GLITCH TEXT — for classified elements
     ============================================ */
  isslaAnimations.initGlitchText = function(selector) {
    if (reducedMotion) return;
    var elements = document.querySelectorAll(selector || '.glitch-text');
    if (!elements.length) return;

    elements.forEach(function(el) {
      el.addEventListener('mouseenter', function() {
        if (reducedMotion) return;
        gsap.to(el, {
          skewX: 5,
          duration: 0.05,
          repeat: 3,
          yoyo: true,
          ease: 'power2.out',
          onComplete: function() {
            gsap.set(el, { skewX: 0 });
          }
        });
      });
    });
  };

  /* ============================================
     INIT ALL
     ============================================ */
  isslaAnimations.initAll = function() {
    this.initMissionBar();
    this.initMissionHero();
    this.initPainCards();
    this.initServiceTabs();
    this.initMethodStreams();
    this.initCaseCards();
    this.initCoverageMap();
    this.initSectionReveals();
    this.initCTASection();
    this.initGlitchText();
  };

})();
