(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');
  var theme = document.getElementById('theme-mode');
  var mode = 'auto';
  try { var saved = localStorage.getItem('digitalvault-theme'); if (['auto','light','dark'].indexOf(saved) >= 0) mode = saved; } catch(e) {}
  function applyTheme() {
    if (mode === 'auto') root.removeAttribute('data-theme'); else root.setAttribute('data-theme', mode);
    if (theme) {
      theme.textContent = 'Theme: ' + mode.charAt(0).toUpperCase() + mode.slice(1);
      theme.setAttribute('aria-label', 'Change color theme. Current: ' + mode);
    }
  }
  if (theme) theme.addEventListener('click',function(){mode=mode==='auto'?'light':mode==='light'?'dark':'auto';applyTheme();try{localStorage.setItem('digitalvault-theme',mode);}catch(e){};});
  applyTheme();
  var menu = document.getElementById('menu-button');
  var links = document.getElementById('nav-links');
  if(menu && links) {
    menu.addEventListener('click',function(){
      var open = links.classList.toggle('open');
      menu.setAttribute('aria-expanded',String(open)); menu.textContent = open?'Close menu':'Menu';
    });
    document.addEventListener('keydown',function(e){if(e.key==='Escape' && links.classList.contains('open')){links.classList.remove('open');menu.setAttribute('aria-expanded','false'); menu.textContent='Menu';menu.focus();}});
    links.addEventListener('click',function(e){if(e.target.closest('a')){links.classList.remove('open');menu.setAttribute('aria-expanded','false');menu.textContent='Menu';}});
  }
  var search = document.getElementById('product-search');
  var cards = Array.from(document.querySelectorAll('[data-product-card]'));
  var filters = Array.from(document.querySelectorAll('[data-filter]'));
  var count = document.getElementById('result-count');
  var empty = document.getElementById('empty-results');
  var active = 'All';
  if (search && cards.length) {
    function update(){
      var q = search.value.trim().toLowerCase();
      var shown = 0;
      cards.forEach(function(card){
        var match=(active==='All'||card.dataset.category===active)&&(card.dataset.search||'').toLowerCase().indexOf(q)!==-1;
        card.hidden=!match; if(match)shown++;
      });
      filters.forEach(function(f){f.setAttribute('aria-pressed',String(f.dataset.filter===active));});
      count.textContent=shown+' product'+(shown===1?'':'s')+' found';
      empty.hidden=shown!==0;
    }
    filters.forEach(function(f){f.addEventListener('click',function(){active=f.dataset.filter;update();});});
    search.addEventListener('input',update);
    var reset=document.getElementById('reset-filters');
    if(reset)reset.addEventListener('click',function(){active='All';search.value='';update();search.focus();});
    update();
  }
}());
