// Mobile menu
(function () {
  var btn = document.querySelector('.nav-toggle');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
})();

// Click-to-enlarge for gallery photos, publication figures and project images
(function () {
  var box = document.querySelector('.lightbox');
  if (!box) return;
  var big = box.querySelector('img');
  var cap = box.querySelector('.cap');
  function close() { box.classList.remove('open'); big.removeAttribute('src'); }
  document.addEventListener('click', function (e) {
    var img = e.target.closest('.gallery img, .pub-thumb img, .project .thumb img, .media-item .thumb img');
    if (img) {
      big.src = img.getAttribute('data-full') || img.currentSrc || img.src;
      big.alt = img.alt;
      cap.textContent = img.getAttribute('data-caption') || img.alt || '';
      box.classList.add('open');
    } else if (e.target === box || e.target.closest('.lightbox button')) {
      close();
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
})();

// Copy buttons in the "Cite" boxes
document.addEventListener('click', function (e) {
  var btn = e.target.closest('.copy-btn');
  if (!btn) return;
  var pre = btn.parentElement.nextElementSibling;
  var text = pre ? pre.textContent : '';
  function done(ok) { btn.textContent = ok ? 'Copied!' : 'Select & copy'; setTimeout(function () { btn.textContent = 'Copy'; }, 1800); }
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
  } else {
    var r = document.createRange(); r.selectNodeContents(pre); var sel = getSelection(); sel.removeAllRanges(); sel.addRange(r);
    try { done(document.execCommand('copy')); } catch (err) { done(false); }
  }
});
