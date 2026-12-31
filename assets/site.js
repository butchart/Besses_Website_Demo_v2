const menu=document.querySelector('#menu');menu?.addEventListener('click',()=>{const open=document.querySelector('#nav').classList.toggle('open');menu.setAttribute('aria-expanded',String(open))});document.querySelector('#filter')?.addEventListener('input',e=>{document.querySelectorAll('.filter-item').forEach(x=>x.hidden=!x.dataset.search.includes(e.target.value.toLowerCase().trim()))});document.querySelector('#facebook-load')?.addEventListener('click',e=>{const box=document.querySelector('#facebook-feed');const f=document.createElement('iframe');f.title='Facebook page timeline';f.width='340';f.height='450';f.src='https://www.facebook.com/plugins/page.php?href='+encodeURIComponent(box.dataset.page)+'&tabs=timeline&width=340&height=450&adapt_container_width=true';box.append(f);e.target.remove()});


/* The feed endpoint returns only public post metadata. Credentials stay server-side. */
(async function loadSocialFeeds(){
  const root = document.querySelector('#social-feeds');
  if (!root || !root.dataset.feedUrl) return;
  function httpsUrl(value, allowed){
    if (typeof value !== 'string') return null;
    try {
      const url = new URL(value);
      if (url.protocol !== 'https:' || url.username || url.password) return null;
      if (allowed && !allowed.some(host => url.hostname === host || url.hostname.endsWith('.'+host))) return null;
      return url.href;
    } catch { return null; }
  }
  function render(platform, posts){
    const target = document.getElementById(platform+'-posts');
    if (!target || !Array.isArray(posts)) return false;
    const hosts = platform === 'facebook' ? ['facebook.com','fb.watch'] : ['instagram.com'];
    const fragment = document.createDocumentFragment();
    let count = 0;
    for (const post of posts) {
      if (!post || typeof post !== 'object') continue;
      const href = httpsUrl(post.url, hosts);
      if (!href) continue;
      const article = document.createElement('article');
      article.className = 'social-post';
      const image = httpsUrl(post.image, ['fbcdn.net', 'cdninstagram.com', 'facebook.com', 'instagram.com']);
      if (image) {
        const img = document.createElement('img');
        img.src = image;
        img.alt = '';
        img.loading = 'lazy';
        img.referrerPolicy = 'no-referrer';
        img.addEventListener('error', () => img.remove(), {once:true});
        article.append(img);
      }
      const date = new Date(post.timestamp);
      if (post.timestamp && Number.isFinite(date.valueOf())) {
        const time = document.createElement('time');
        time.dateTime = date.toISOString();
        time.textContent = new Intl.DateTimeFormat('en-GB',{day:'numeric',month:'short',year:'numeric'}).format(date);
        article.append(time);
      }
      if (typeof post.caption === 'string' && post.caption.trim()) {
        const caption = document.createElement('p');
        caption.textContent = post.caption.length > 320 ? post.caption.slice(0,317)+'…' : post.caption;
        article.append(caption);
      }
      const anchor = document.createElement('a');
      anchor.href = href;
      anchor.textContent = 'View original post ↗';
      article.append(anchor);
      fragment.append(article);
      if (++count >= 4) break;
    }
    if (!count) return false;
    target.replaceChildren(fragment);
    return true;
  }
  const endpoint = httpsUrl(root.dataset.feedUrl);
  if (!endpoint) return;
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 8000);
  try {
    const response = await fetch(endpoint, {signal:controller.signal, credentials:'omit', referrerPolicy:'no-referrer'});
    if (!response.ok) return;
    const feed = await response.json();
    if (render('facebook', feed.facebook)) {
      document.getElementById('facebook-load')?.remove();
      document.getElementById('facebook-feed')?.remove();
    }
    render('instagram', feed.instagram);
  } catch {
    // Keep the direct profile links and optional Facebook widget available.
  } finally {
    clearTimeout(timeout);
  }
})();

/* Player profile dialogs keep the full biography off the roster. */
document.querySelectorAll('.member').forEach(card => {
  const button = card.querySelector('.member-open');
  const dialog = card.querySelector('.member-dialog');
  if (!button || !dialog) return;
  button.addEventListener('click', () => {
    if (!dialog.open) dialog.showModal();
  });
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  });
  dialog.addEventListener('close', () => button.focus());
});
