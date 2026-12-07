/* 博客搜索：D1 API 版（/api/search），替代 search.xml 本地索引 */
(() => {
  const API = '/api/search?q=';
  let popupEl = null, input = null, container = null, debounceTimer = null, seq = 0;

  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const highlight = (text, kw) => {
    const safe = esc(text);
    if (!kw) return safe;
    try { return safe.replace(new RegExp(kw.replace(/[.*+?^${}()|[\]\\%_]/g, ''), 'gi'), (m) => '<mark class="search keyword">' + m + '</mark>'); }
    catch (e) { return safe; }
  };

  const render = (data, kw, mySeq) => {
    if (mySeq !== seq) return;
    const hits = data.results || [];
    if (hits.length === 0) {
      container.innerHTML = '<div class="search-result-icon"><i class="far fa-frown fa-5x"></i></div>';
      return;
    }
    const stats = (window.CONFIG && CONFIG.i18n && CONFIG.i18n.hits ? CONFIG.i18n.hits : '${hits} 条结果').replace('${hits}', hits.length);
    const items = hits.map((r) =>
      `<li class="search-result-item"><a href="${esc(r.url)}">
        <a class="search-result-title" href="${esc(r.url)}">${highlight(r.title, kw)}</a>
        <p class="search-result">${highlight((r.excerpt || '').slice(0, 140), kw)}</p>
      </a></li>`).join('');
    container.innerHTML = `<div class="search-stats">${stats}</div><hr><ul class="search-result-list">${items}</ul>`;
    if (typeof pjax === 'object') pjax.refresh(container);
  };

  const doSearch = () => {
    const kw = input.value.trim().toLowerCase();
    if (!kw) {
      container.innerHTML = '<div class="search-result-icon"><i class="fa fa-search fa-5x"></i></div>';
      return;
    }
    const mySeq = ++seq;
    fetch(API + encodeURIComponent(kw), { headers: { Accept: 'application/json' } })
      .then((r) => r.json())
      .then((d) => render(d, kw, mySeq))
      .catch(() => { if (mySeq === seq) container.innerHTML = '<div class="search-result-icon"><i class="fas fa-wifi fa-5x"></i></div>'; });
  };

  const openPopup = () => {
    if (!popupEl) {
      const tpl = document.querySelector('#search-popup-template');
      if (!tpl) return;
      popupEl = tpl.content.cloneNode(true);
      document.body.appendChild(popupEl);
      input = document.querySelector('.search-input');
      container = document.querySelector('.search-result-container');
      container.innerHTML = '<div class="search-result-icon"><i class="fa fa-search fa-5x"></i></div>';
      input.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(doSearch, 300);
      });
    }
    if (window.NexT && NexT.utils && NexT.utils.setGutter) NexT.utils.setGutter();
    document.body.classList.add('search-active');
    setTimeout(() => input && input.focus(), 500);
  };

  const closePopup = () => {
    if (window.NexT && NexT.utils && NexT.utils.setGutter) NexT.utils.setGutter('0');
    document.body.classList.remove('search-active');
  };

  const bind = () => {
    document.querySelectorAll('.popup-trigger').forEach((el) => {
      if (el.dataset.apisearch) return;
      el.dataset.apisearch = '1';
      el.addEventListener('click', openPopup);
    });
  };

  document.addEventListener('DOMContentLoaded', () => {
    bind();
    document.addEventListener('click', (e) => {
      if (e.target.classList && e.target.classList.contains('search-pop-overlay') && e.target === e.target) closePopup();
      if (e.target.closest && e.target.closest('.popup-btn-close')) closePopup();
    });
    window.addEventListener('keydown', (ev) => {
      if ((ev.ctrlKey || ev.metaKey) && ev.key === 'k') { ev.preventDefault(); openPopup(); }
      if (ev.key === 'Escape') closePopup();
    });
    if (typeof pjax === 'object') document.addEventListener('pjax:success', bind);
  });
})();
