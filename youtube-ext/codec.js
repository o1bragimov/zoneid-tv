// Ovoz: og'ir IAMF/AC-3 o'rniga AAC yoki Opus.
// Intel CherryView faqat H.264 ni yaxshi dekodlaydi: VP8/VP9/AV1/HEVC va 30 FPS dan yuqorisi rad etiladi.
(() => {
  // Video GPU'da dekodlanmaguncha 720p dan oshirilmaydi (1080p da kadrlar yo'qoladi).
  const MAX_WIDTH = 1280;
  const blocked = (type) => {
    const t = String(type || '').toLowerCase();
    if (/vp0?[89]|av01|av1|hev1|hvc1|iamf|ac-3|ec-3/.test(t)) return true;
    const w = /width=["']?(\d+)/.exec(t);
    if (w && Number(w[1]) > MAX_WIDTH) return true;
    const fps = /framerate=["']?(\d+)/.exec(t);
    return !!fps && Number(fps[1]) > 30;
  };
  if (window.MediaSource) {
    const orig = MediaSource.isTypeSupported.bind(MediaSource);
    MediaSource.isTypeSupported = (type) => !blocked(type) && orig(type);
  }
  const canPlay = HTMLMediaElement.prototype.canPlayType;
  HTMLMediaElement.prototype.canPlayType = function (type) {
    return blocked(type) ? '' : canPlay.call(this, type);
  };
  if (navigator.mediaCapabilities) {
    const info = navigator.mediaCapabilities.decodingInfo.bind(navigator.mediaCapabilities);
    navigator.mediaCapabilities.decodingInfo = async (cfg) => {
      const r = await info(cfg);
      const v = cfg && cfg.video;
      return v && (blocked(v.contentType) || Number(v.framerate) > 31)
        ? { ...r, supported: false, smooth: false, powerEfficient: false } : r;
    };
  }
})();
