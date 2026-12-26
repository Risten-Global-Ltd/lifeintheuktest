/* Your UK Life Test — appearance control. Light | Dark | System, stored locally
   (key yukhd.theme.v1), no account, no cookie. The inline snippet in <head> sets
   data-theme before first paint; this file only wires the switch and keeps
   "System" in step with the operating system. */
(function(){
  var KEY='yukhd.theme.v1', root=document.documentElement, mq=window.matchMedia('(prefers-color-scheme: dark)');
  function pref(){ try{ var p=localStorage.getItem(KEY); return (p==='light'||p==='dark')?p:'system'; }catch(e){ return 'system'; } }
  function resolve(p){ return p==='dark'||(p==='system'&&mq.matches)?'dark':'light'; }
  function apply(p){
    var t=resolve(p); root.setAttribute('data-theme',t); root.setAttribute('data-theme-pref',p); root.style.colorScheme=t;
    var m=document.querySelector('meta[name="theme-color"]'); if(m) m.setAttribute('content', t==='dark'?'#0B1830':'#F8F6F0');
    document.querySelectorAll('[data-theme-set]').forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-theme-set')===p)); });
  }
  window.setTheme=function(p){ try{ if(p==='system') localStorage.removeItem(KEY); else localStorage.setItem(KEY,p); }catch(e){} apply(p); };
  document.addEventListener('click',function(e){ var b=e.target.closest&&e.target.closest('[data-theme-set]'); if(b) window.setTheme(b.getAttribute('data-theme-set')); });
  var onChange=function(){ if(pref()==='system') apply('system'); };
  if(mq.addEventListener) mq.addEventListener('change',onChange); else if(mq.addListener) mq.addListener(onChange);
  apply(pref());
})();
