(function(){var t=localStorage.getItem('tn-theme');if(t)document.documentElement.dataset.theme=t;
function favs(){try{return JSON.parse(localStorage.getItem('tn-favs')||'[]')}catch(e){return[]}}
function setFavs(f){localStorage.setItem('tn-favs',JSON.stringify(f))}
window.tnFavs=favs;
document.addEventListener('DOMContentLoaded',function(){
var b=document.getElementById('themeBtn');
function label(){if(b)b.textContent=document.documentElement.dataset.theme==='dark'?'☀ Light':'🌙 Dark';}
if(b)b.onclick=function(){var d=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=d;localStorage.setItem('tn-theme',d);label();};
label();
/* favorite stars on cards + tool banner */
document.querySelectorAll('.favbtn').forEach(function(btn){
function paint(){var on=favs().indexOf(btn.dataset.slug)>-1;btn.classList.toggle('on',on);btn.textContent=btn.closest('.tb-actions')?(on?'★ Saved':'☆ Favorite'):(on?'★':'☆');btn.title=on?'Remove from favorites':'Save to favorites';}
btn.onclick=function(e){e.preventDefault();e.stopPropagation();var f=favs();var i=f.indexOf(btn.dataset.slug);
if(i>-1){f.splice(i,1);toast('Removed from favorites');}else{f.push(btn.dataset.slug);toast('Saved to favorites ★');}
setFavs(f);paint();if(window.tnRefreshHome)window.tnRefreshHome();};
paint();});
/* recently used */
var tool=document.body.dataset.tool;
if(tool){var r=[];try{r=JSON.parse(localStorage.getItem('tn-recent')||'[]')}catch(e){}
r=r.filter(function(x){return x!==tool});r.unshift(tool);localStorage.setItem('tn-recent',JSON.stringify(r.slice(0,8)));}
/* share / copy link */
document.querySelectorAll('.sharebtn').forEach(function(btn){btn.onclick=function(){
if(navigator.share){navigator.share({title:document.title,url:location.href}).catch(function(){});}
else copyText(location.href);};});
/* keyboard: / or Ctrl+K focuses search, Esc clears */
document.addEventListener('keydown',function(e){
var s=document.getElementById('search');
if(s&&(e.key==='/'&&!/input|textarea|select/i.test(document.activeElement.tagName)||(e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k')){e.preventDefault();s.focus();s.select();}
if(e.key==='Escape'&&s&&document.activeElement===s){s.value='';s.dispatchEvent(new Event('input'));s.blur();}});
/* reveal on scroll */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}})},{threshold:.06});
document.querySelectorAll('.card,.panel,.summary,.takeaways,.step,.why-card,.stat').forEach(function(el){el.classList.add('reveal');io.observe(el);});}
/* back to top */
var top=document.createElement('button');top.className='totop';top.textContent='↑';top.title='Back to top';
top.onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};document.body.appendChild(top);
window.addEventListener('scroll',function(){top.classList.toggle('show',window.scrollY>600)},{passive:true});
/* prevent browser opening dropped files outside drop zones */
['dragover','drop'].forEach(function(ev){window.addEventListener(ev,function(e){if(!e.target.closest||!e.target.closest('.drop'))e.preventDefault();});});
});})();
function toast(m){var e=document.querySelector('.toast');if(!e){e=document.createElement('div');e.className='toast';document.body.appendChild(e);}e.textContent=m;e.classList.add('show');clearTimeout(e._t);e._t=setTimeout(function(){e.classList.remove('show')},2400);}
function copyText(t){if(!t){toast('Nothing to copy yet');return;}
function done(){toast('Copied to clipboard ✓');}
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done).catch(function(){fallback();});}
else fallback();
function fallback(){var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done();}catch(e){toast('Copy failed, select and copy manually');}ta.remove();}}
function downloadBlob(blob,name){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(a.href)},4000);toast('Download started: '+name);}
function fmtBytes(n){if(n<1024)return n+' B';if(n<1048576)return (n/1024).toFixed(1)+' KB';return (n/1048576).toFixed(2)+' MB';}
function tnProgress(el,pct,label){if(!el)return;el.innerHTML='<div class="progress"><i style="width:'+Math.round(pct)+'%"></i></div><small>'+(label||Math.round(pct)+'%')+'</small>';}

/* navbar: drawer, categories dropdown, search, scroll shadow */
(function(){document.addEventListener('DOMContentLoaded',function(){
var header=document.querySelector('header.site');
function onScroll(){if(header)header.classList.toggle('scrolled',window.scrollY>4);}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
var burger=document.getElementById('burger'),drawer=document.getElementById('drawer');
if(burger&&drawer){burger.onclick=function(){var open=drawer.hidden;drawer.hidden=!open;
burger.setAttribute('aria-expanded',open?'true':'false');burger.textContent=open?'✕':'☰';
burger.setAttribute('aria-label',open?'Close menu':'Open menu');};
drawer.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){
drawer.hidden=true;burger.setAttribute('aria-expanded','false');burger.textContent='☰';});});}
var catBtn=document.getElementById('catBtn');
if(catBtn){var drop=catBtn.closest('.navdrop');
catBtn.addEventListener('click',function(e){e.stopPropagation();
var open=drop.classList.toggle('open');catBtn.setAttribute('aria-expanded',open?'true':'false');});
document.addEventListener('click',function(e){if(!drop.contains(e.target)){
drop.classList.remove('open');catBtn.setAttribute('aria-expanded','false');}});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){
drop.classList.remove('open');catBtn.setAttribute('aria-expanded','false');
if(drawer&&!drawer.hidden){drawer.hidden=true;if(burger){burger.textContent='☰';
burger.setAttribute('aria-expanded','false');}}}});}
var ns=document.getElementById('navSearch');
if(ns)ns.onclick=function(){var s=document.getElementById('search');
if(s){s.scrollIntoView({behavior:'smooth',block:'center'});
setTimeout(function(){s.focus();s.select();},380);}
else location.href='index.html#search';};
});})();
