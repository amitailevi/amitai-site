'use strict';

(() => {
  const menuButton = document.querySelector('.menu-button');
  const mobileMenu = document.querySelector('.mobile-menu');
  const setMenu = open => {
    if (!menuButton || !mobileMenu) return;
    menuButton.setAttribute('aria-expanded', String(open));
    mobileMenu.hidden = !open;
  };
  menuButton?.addEventListener('click', () => setMenu(menuButton.getAttribute('aria-expanded') !== 'true'));
  mobileMenu?.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.site-header')) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      menuButton.focus();
    }
  });
  window.matchMedia('(min-width:981px)').addEventListener('change', event => {
    if (event.matches) setMenu(false);
  });

  // A setting stops every decorative animation and persists across all pages.
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const motionButton = document.querySelector('.motion-toggle');
  let savedPreference = null;
  try { savedPreference = localStorage.getItem('levi-motion'); } catch (_) { /* Storage is optional. */ }
  let paused = savedPreference === 'paused' || reducedMotion.matches;
  const updateMotion = () => {
    if (reducedMotion.matches) paused = true;
    document.documentElement.dataset.motion = paused ? 'paused' : 'running';
    if (!motionButton) return;
    motionButton.disabled = reducedMotion.matches;
    motionButton.setAttribute('aria-pressed', String(paused));
    motionButton.querySelector('.motion-label').textContent = reducedMotion.matches ? 'מצב תנועה מופחתת' : paused ? 'התנועה עצורה' : 'עצירת תנועה';
    motionButton.querySelector('.motion-icon').textContent = paused ? '▷' : 'Ⅱ';
    motionButton.setAttribute('aria-label', reducedMotion.matches ? 'התנועה מופחתת לפי הגדרות המכשיר' : paused ? 'התנועה עצורה. לחצו להפעלת התנועה' : 'עצירת תנועה באתר');
  };
  updateMotion();
  motionButton?.addEventListener('click', () => {
    paused = !paused;
    try { localStorage.setItem('levi-motion', paused ? 'paused' : 'running'); } catch (_) { /* No persistence is required. */ }
    updateMotion();
  });
  reducedMotion.addEventListener('change', event => {
    if (event.matches) paused = true;
    updateMotion();
  });

  // Visible content is never withheld while waiting for JavaScript.
  if ('IntersectionObserver' in window && !paused) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('reveal-once');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll('.section-heading, .offer-teaser, .proof-tile, .story-chapter').forEach(element => observer.observe(element));
  }

  // Original screenshots, rather than simulated video players.
  const imageDialog = document.querySelector('#image-dialog');
  const dialogImage = document.querySelector('#lightbox-image');
  const dialogTitle = document.querySelector('#lightbox-title');
  const dialogCaption = document.querySelector('#lightbox-caption');
  let lightboxTrigger = null;
  document.querySelectorAll('[data-lightbox]').forEach(anchor => {
    anchor.addEventListener('click', event => {
      if (!imageDialog?.showModal) return; // Without dialog support the original file remains a normal link.
      event.preventDefault();
      lightboxTrigger = anchor;
      dialogImage.src = anchor.href;
      dialogImage.alt = anchor.querySelector('img')?.alt || anchor.dataset.title;
      dialogTitle.textContent = anchor.dataset.title;
      if (dialogCaption) dialogCaption.textContent = anchor.dataset.caption || 'צילום מסך מתוך העבודה המקורית.';
      imageDialog.showModal();
      document.documentElement.style.overflow = 'hidden';
      imageDialog.querySelector('.lightbox-close').focus();
    });
  });
  imageDialog?.querySelector('.lightbox-close')?.addEventListener('click', () => imageDialog.close());
  imageDialog?.addEventListener('click', event => {
    if (event.target !== imageDialog) return;
    const box = imageDialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) imageDialog.close();
  });
  imageDialog?.addEventListener('close', () => {
    document.documentElement.style.overflow = '';
    lightboxTrigger?.focus();
  });

  const tabs = [...document.querySelectorAll('.idea-tabs [role="tab"]')];
  const selectTab = (index, focus = false) => {
    tabs.forEach((tab, current) => {
      const selected = current === index;
      tab.setAttribute('aria-selected', String(selected));
      tab.tabIndex = selected ? 0 : -1;
      document.getElementById(tab.getAttribute('aria-controls')).hidden = !selected;
    });
    if (focus) tabs[index].focus();
  };
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => selectTab(index));
    tab.addEventListener('keydown', event => {
      let next = index;
      if (event.key === 'ArrowLeft') next = (index + 1) % tabs.length;
      else if (event.key === 'ArrowRight') next = (index - 1 + tabs.length) % tabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectTab(next, true);
    });
  });
})();
