// Sichqoncha 3 soniya harakatsiz bo'lsa kursor yashiriladi (havo sichqonchasi qo'zg'alsa qaytadi).
(() => {
  const root = document.documentElement;
  let timer;
  const hide = () => root.classList.add('kebato-idle');
  const show = () => { root.classList.remove('kebato-idle'); clearTimeout(timer); timer = setTimeout(hide, 3000); };
  addEventListener('mousemove', show, { passive: true });
  addEventListener('keydown', hide, { passive: true });
  timer = setTimeout(hide, 3000);
})();

// Yozuv maydoniga fokus bo'lsa oyna sarlavhasiga ⌨ qo'yiladi: tv-keyboard-watch klaviaturani ochadi.
(() => {
  const MARK = '⌨ ';
  const NON_TEXT = /^(button|checkbox|radio|submit|range|color|file|image|reset|hidden)$/i;
  const isText = (el) => !!el && (el.isContentEditable || el.tagName === 'TEXTAREA' ||
    (el.tagName === 'INPUT' && !NON_TEXT.test(el.type)));
  const mark = (on) => {
    const t = document.title.replace(MARK, '');
    document.title = on ? MARK + t : t;
  };
  addEventListener('focusin', (e) => { if (isText(e.target)) mark(true); }, true);
  addEventListener('focusout', (e) => { if (isText(e.target)) mark(false); }, true);
})();
