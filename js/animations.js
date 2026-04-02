/**
 * ISSLA Risk — LATAM Archival Experience
 * GSAP Animation Utilities
 * "Paper rustle" feel — dignified, not glitchy
 */

(function() {
  'use strict';

  /* ----------------------------------------------------------
     UTILITY: Check for reduced motion preference
  ---------------------------------------------------------- */
  function prefersReducedMotion() {
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }

  /* ----------------------------------------------------------
     1. STAMP ANIMATION — "Stamp falls onto paper"
  ---------------------------------------------------------- */
  function initStampAnimation() {
    if (typeof gsap === 'undefined') return;
    
    document.querySelectorAll('.stamp').forEach(function(stamp) {
      // Skip if already animated
      if (stamp.classList.contains('stamp-animated')) return;
      stamp.classList.add('stamp-animated');
      
      gsap.fromTo(stamp,
        { scale: 1.5, rotation: -15, opacity: 0, y: -20 },
        {
          scale: 1,
          rotation: -3,
          opacity: 0.8,
          y: 0,
          duration: 0.5,
          ease: 'back.out(1.4)',
          scrollTrigger: {
            trigger: stamp,
            start: 'top 90%',
            toggleActions: 'play none none none'
          }
        }
      );
    });
  }

  /* ----------------------------------------------------------
     2. ARCHIVAL CARD ENTRANCE — "Page laid on desk"
  ---------------------------------------------------------- */
  function initArchivalCards() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.archival-card', { opacity: 1, y: 0, rotation: 0 });
      return;
    }
    
    document.querySelectorAll('.archival-card').forEach(function(card, i) {
      gsap.fromTo(card,
        { y: 40, opacity: 0, rotation: -1.5 },
        {
          y: 0,
          opacity: 1,
          rotation: 0,
          duration: 0.7,
          delay: i * 0.08,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: card,
            start: 'top 88%',
            toggleActions: 'play none none none'
          }
        }
      );
    });
  }

  /* ----------------------------------------------------------
     3. REDACTION REVEAL — "Text unblacked"
  ---------------------------------------------------------- */
  function initRedactionReveal() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      document.querySelectorAll('.redaction-bar').forEach(function(el) {
        el.classList.add('revealed');
      });
      return;
    }
    
    document.querySelectorAll('.redaction-bar').forEach(function(bar) {
      gsap.fromTo(bar, 
        { clipPath: 'inset(0 100% 0 0)' },
        {
          clipPath: 'inset(0 0% 0 0)',
          duration: 1.0,
          ease: 'power2.inOut',
          scrollTrigger: {
            trigger: bar,
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    });
  }

  /* ----------------------------------------------------------
     4. CREDENTIAL BAR — "Stamps revealed"
  ---------------------------------------------------------- */
  function initCredentialBar() {
    if (typeof gsap === 'undefined') return;
    
    var credentialItems = document.querySelectorAll('.credential-item');
    if (credentialItems.length === 0) return;
    
    if (prefersReducedMotion()) {
      gsap.set(credentialItems, { opacity: 1, y: 0 });
      return;
    }
    
    gsap.fromTo(credentialItems,
      { y: -10, opacity: 0 },
      {
        y: 0,
        opacity: 1,
        duration: 0.5,
        stagger: 0.1,
        ease: 'power2.out',
        delay: 0.3
      }
    );
  }

  /* ----------------------------------------------------------
     5. SECTION REVEAL — "Content fades up"
  ---------------------------------------------------------- */
  function initSectionReveal() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      document.querySelectorAll('.reveal').forEach(function(el) {
        el.classList.add('visible');
      });
      return;
    }
    
    document.querySelectorAll('.reveal').forEach(function(el) {
      gsap.fromTo(el,
        { y: 30, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 0.8,
          ease: 'power2.out',
          scrollTrigger: {
            trigger: el,
            start: 'top 85%',
            toggleActions: 'play none none none'
          }
        }
      );
    });
  }

  /* ----------------------------------------------------------
     6. DOSSIER TABS — "Folder selected"
  ---------------------------------------------------------- */
  function initDossierTabs() {
    if (typeof gsap === 'undefined') return;
    
    var matrixPanels = document.querySelectorAll('.matrix-panel');
    var tabBtns = document.querySelectorAll('.dossier-tab');

    tabBtns.forEach(function(btn) {
      btn.addEventListener('click', function() {
        var target = btn.getAttribute('data-tab');

        // Update button states
        tabBtns.forEach(function(b) {
          b.classList.remove('active');
          b.setAttribute('aria-selected', 'false');
        });
        btn.classList.add('active');
        btn.setAttribute('aria-selected', 'true');

        // Animate panel switch with archival feel
        matrixPanels.forEach(function(panel) {
          if (panel.id === 'tab-' + target) {
            panel.hidden = false;
            panel.classList.add('active');
            gsap.fromTo(panel,
              { opacity: 0, y: 20 },
              { opacity: 1, y: 0, duration: 0.4, ease: 'power2.out' }
            );
          } else {
            panel.classList.remove('active');
            gsap.to(panel, {
              opacity: 0,
              y: -10,
              duration: 0.25,
              ease: 'power2.inOut',
              onComplete: function() { panel.hidden = true; }
            });
          }
        });
      });
    });

    // Initial panel animation
    var activePanel = document.querySelector('.matrix-panel.active');
    if (activePanel) {
      gsap.fromTo(activePanel,
        { opacity: 0, y: 20 },
        { opacity: 1, y: 0, duration: 0.5, ease: 'power2.out' }
      );
    }
  }

  /* ----------------------------------------------------------
     7. METHOD STREAMS — "Cards slide in sequentially"
  ---------------------------------------------------------- */
  function initMethodStreams() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.method-stream', { opacity: 1, y: 0, rotation: 0 });
      return;
    }
    
    var methodStreams = document.querySelectorAll('.method-stream');
    methodStreams.forEach(function(stream, i) {
      gsap.fromTo(stream,
        { opacity: 0, y: 50, rotation: -2 },
        {
          opacity: 1,
          y: 0,
          rotation: 0,
          duration: 0.7,
          delay: i * 0.15,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: '#methodology-reveal',
            start: 'top 25%',
            toggleActions: 'play none none none'
          }
        }
      );
    });

    // Method connectors
    gsap.fromTo('.method-connector',
      { scaleX: 0, opacity: 0 },
      {
        scaleX: 1,
        opacity: 1,
        duration: 0.5,
        stagger: 0.2,
        ease: 'power2.out',
        scrollTrigger: {
          trigger: '#methodology-reveal',
          start: 'top 25%',
          toggleActions: 'play none none none'
        }
      }
    );

    // Verification badge
    gsap.fromTo('.verification-badge',
      { opacity: 0, y: 20 },
      {
        opacity: 1,
        y: 0,
        duration: 0.6,
        ease: 'power2.out',
        scrollTrigger: {
          trigger: '.method-verification',
          start: 'top 85%'
        }
      }
    );
  }

  /* ----------------------------------------------------------
     8. CASE FRAGMENTS — "Documents revealed"
  ---------------------------------------------------------- */
  function initCaseFragments() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.case-fragment', { opacity: 1, y: 0, rotation: 0 });
      return;
    }
    
    var caseFragments = document.querySelectorAll('.case-fragment');
    caseFragments.forEach(function(card, i) {
      gsap.fromTo(card,
        { opacity: 0, y: 40, rotation: -2 },
        {
          opacity: 1,
          y: 0,
          rotation: 0,
          duration: 0.8,
          delay: i * 0.15,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: '#case-fragments',
            start: 'top 30%',
            toggleActions: 'play none none none'
          }
        }
      );
    });
  }

  /* ----------------------------------------------------------
     9. MAP HOTSPOT INTERACTIONS
  ---------------------------------------------------------- */
  function initMapInteractions() {
    if (typeof gsap === 'undefined') return;
    
    // Region button click
    document.querySelectorAll('.map-region-btn').forEach(function(btn) {
      btn.addEventListener('click', function() {
        var region = btn.getAttribute('data-region');
        document.querySelectorAll('.map-region-btn').forEach(function(b) { 
          b.classList.remove('active'); 
        });
        btn.classList.add('active');

        // Highlight corresponding hotspot
        document.querySelectorAll('.map-hotspot').forEach(function(h) {
          var active = h.getAttribute('data-country') === region;
          var circle = h.querySelector('circle:first-child');
          if (circle) {
            gsap.to(circle, {
              attr: { opacity: active ? 1 : 0.7 },
              duration: 0.3
            });
          }
        });

        // Animate panel update
        var panelCountry = document.querySelector('.map-panel-country');
        if (panelCountry) {
          gsap.fromTo(panelCountry,
            { opacity: 0, y: 10 },
            { opacity: 1, y: 0, duration: 0.4, ease: 'power2.out' }
          );
        }
      });
    });

    // Hotspot click
    document.querySelectorAll('.map-hotspot').forEach(function(hotspot) {
      hotspot.style.cursor = 'pointer';
      hotspot.addEventListener('click', function() {
        var country = hotspot.getAttribute('data-country');
        document.querySelectorAll('.map-region-btn').forEach(function(btn) {
          btn.classList.toggle('active', btn.getAttribute('data-region') === country);
        });
        
        // Trigger same update as region button
        var btn = document.querySelector('.map-region-btn[data-region="' + country + '"]');
        if (btn) btn.click();
      });
    });
  }

  /* ----------------------------------------------------------
     10. BRIEFING CTA — "Form slides in"
  ---------------------------------------------------------- */
  function initBriefingCTA() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.briefing-cta-content > div', { opacity: 1, x: 0 });
      return;
    }
    
    gsap.fromTo('.briefing-cta-left',
      { opacity: 0, x: -40 },
      {
        opacity: 1,
        x: 0,
        duration: 0.7,
        ease: 'power2.out',
        scrollTrigger: { trigger: '#briefing-cta', start: 'top 70%' }
      }
    );
    
    gsap.fromTo('.briefing-cta-right',
      { opacity: 0, x: 40 },
      {
        opacity: 1,
        x: 0,
        duration: 0.7,
        ease: 'power2.out',
        scrollTrigger: { trigger: '#briefing-cta', start: 'top 70%' }
      }
    );
  }

  /* ----------------------------------------------------------
     11. SCROLL TOP BUTTON
  ---------------------------------------------------------- */
  function initScrollTop() {
    var scrollBtn = document.getElementById('scroll-top');
    if (!scrollBtn) return;
    
    window.addEventListener('scroll', function() {
      if (window.scrollY > 400) {
        scrollBtn.classList.add('visible');
      } else {
        scrollBtn.classList.remove('visible');
      }
    });
    
    scrollBtn.addEventListener('click', function() {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ----------------------------------------------------------
     12. SCROLL PROGRESS BAR
  ---------------------------------------------------------- */
  function initScrollProgress() {
    var progressBar = document.getElementById('scroll-progress');
    if (!progressBar) return;
    
    window.addEventListener('scroll', function() {
      var scrollTop = window.scrollY;
      var docHeight = document.documentElement.scrollHeight - window.innerHeight;
      var progress = (scrollTop / docHeight) * 100;
      progressBar.style.width = progress + '%';
    });
  }

  /* ----------------------------------------------------------
     13. SIGNAL INTERCEPT SECTION — Warm archival version
  ---------------------------------------------------------- */
  function initSignalSection() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.signal-decoding-line', { opacity: 1 });
      gsap.set('#signal-intercept > div', { opacity: 1 });
      return;
    }
    
    var tl = gsap.timeline({
      scrollTrigger: {
        trigger: '#signal-intercept',
        start: 'top 60%',
        toggleActions: 'play none none none'
      }
    });

    tl.from('.signal-header', { opacity: 0, y: 30, duration: 0.7, ease: 'power2.out' })
      .from('.signal-terminal', { opacity: 0, y: 40, duration: 0.6, stagger: 0.12, ease: 'power2.out' }, '-=0.4')
      .from('.signal-anomaly-panel', { opacity: 0, scale: 0.95, duration: 0.5, ease: 'power2.out' }, '-=0.4')
      .from('.signal-dossier', { opacity: 0, x: -30, duration: 0.5, ease: 'power2.out' }, '-=0.3')
      .from('.signal-breach-panel', { opacity: 0, x: 30, duration: 0.5, ease: 'power2.out' }, '-=0.4')
      .from('.signal-cta', { opacity: 0, y: 20, duration: 0.5, ease: 'power2.out' }, '-=0.2');

    // Gold pulse on anomaly badge
    var anomalyBadge = document.querySelector('.signal-anomaly-badge');
    if (anomalyBadge) {
      gsap.to(anomalyBadge, {
        opacity: 0.6,
        duration: 2,
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut'
      });
    }

    // Breach panel subtle pulse
    var breachPanel = document.querySelector('.signal-breach-panel');
    if (breachPanel) {
      gsap.to(breachPanel, {
        borderColor: 'rgba(139,0,0,0.5)',
        duration: 1.5,
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut'
      });
    }

    // Live dot pulse
    var liveDot = document.querySelector('.signal-live-dot');
    if (liveDot) {
      gsap.to(liveDot, {
        scale: 1.3,
        duration: 1,
        repeat: -1,
        yoyo: true,
        ease: 'sine.inOut'
      });
    }
  }

  /* ----------------------------------------------------------
     14. HERO BRIEFING FILE ENTRANCE
  ---------------------------------------------------------- */
  function initBriefingHero() {
    if (typeof gsap === 'undefined') return;
    if (prefersReducedMotion()) {
      gsap.set('.briefing-file > *', { opacity: 1 });
      return;
    }
    
    var heroTl = gsap.timeline({ delay: 0.1 });
    
    heroTl
      .from('.briefing-file-header', { 
        opacity: 0, 
        y: -12, 
        duration: 0.5, 
        ease: 'power2.out' 
      })
      .from('.briefing-stamp-wrap', { 
        opacity: 0, 
        scale: 0.8, 
        rotation: -10, 
        duration: 0.6, 
        ease: 'back.out(1.4)' 
      }, '-=0.2')
      .from('.briefing-meta-row', { 
        opacity: 0, 
        y: 8, 
        duration: 0.4, 
        ease: 'power2.out' 
      }, '-=0.3')
      .from('.briefing-headline', { 
        opacity: 0, 
        y: 24, 
        duration: 0.7, 
        ease: 'power3.out' 
      }, '-=0.2')
      .from('.briefing-sub', { 
        opacity: 0, 
        y: 16, 
        duration: 0.5, 
        ease: 'power2.out' 
      }, '-=0.4')
      .from('.briefing-ctas', { 
        opacity: 0, 
        y: 16, 
        duration: 0.5, 
        ease: 'power2.out' 
      }, '-=0.3')
      .from('.briefing-file-footer', { 
        opacity: 0, 
        duration: 0.4, 
        ease: 'power2.out' 
      }, '-=0.2');

    // Stamp subtle pulse
    gsap.to('.briefing-stamp', {
      opacity: 0.65,
      duration: 2.5,
      repeat: -1,
      yoyo: true,
      ease: 'sine.inOut'
    });
  }

  /* ----------------------------------------------------------
     EXPORT — Initialize all animations
  ---------------------------------------------------------- */
  window.isslaAnimations = {
    initStampAnimation: initStampAnimation,
    initArchivalCards: initArchivalCards,
    initRedactionReveal: initRedactionReveal,
    initCredentialBar: initCredentialBar,
    initSectionReveal: initSectionReveal,
    initDossierTabs: initDossierTabs,
    initMethodStreams: initMethodStreams,
    initCaseFragments: initCaseFragments,
    initMapInteractions: initMapInteractions,
    initBriefingCTA: initBriefingCTA,
    initScrollTop: initScrollTop,
    initScrollProgress: initScrollProgress,
    initSignalSection: initSignalSection,
    initBriefingHero: initBriefingHero,
    
    initAll: function() {
      initBriefingHero();
      initCredentialBar();
      initSectionReveal();
      initStampAnimation();
      initArchivalCards();
      initRedactionReveal();
      initDossierTabs();
      initMethodStreams();
      initCaseFragments();
      initMapInteractions();
      initBriefingCTA();
      initScrollTop();
      initScrollProgress();
      initSignalSection();
    }
  };

})();
