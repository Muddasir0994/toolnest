/* ToolNest Layers: tiers, locking, limits, usage.
   Architecture: assets/config.js (generated from tools.config.json at build)
   + localStorage override written by admin.html. Swap loadConfig()/userTier()
   with backend calls (Supabase/Firebase auth + entitlement check) later;
   tool pages need no changes. NOTE: on static hosting this is a UX layer,
   not security. Real paid locking must be enforced by a backend. */
(function(){
function deepMerge(base,over){if(!over)return base;var out=JSON.parse(JSON.stringify(base));
Object.keys(over).forEach(function(k){if(over[k]&&typeof over[k]==='object'&&!Array.isArray(over[k])&&out[k]&&typeof out[k]==='object')out[k]=deepMerge(out[k],over[k]);else out[k]=over[k];});return out;}
function loadConfig(){var cfg=window.TN_CONFIG||{tools:{},tiers:{}};
try{var o=JSON.parse(localStorage.getItem('tn-config-override')||'null');if(o)cfg=deepMerge(cfg,o);}catch(e){}
return cfg;}
var CFG=loadConfig();window.TN_LAYERS={config:CFG,reload:function(){CFG=loadConfig();window.TN_LAYERS.config=CFG;apply();}};
function userTier(){return localStorage.getItem('tn-user-tier')||'guest';}
window.TN_LAYERS.userTier=userTier;
function toolCfg(slug){return (CFG.tools&&CFG.tools[slug])||{tier:'free',enabled:true};}
function canUse(slug){var c=toolCfg(slug);if(c.enabled===false)return{ok:false,reason:'disabled'};
if(c.tier==='locked')return{ok:false,reason:'locked'};
if(c.tier==='pro'&&userTier()!=='pro')return{ok:false,reason:'pro'};
return{ok:true};}
window.TN_LAYERS.canUse=canUse;
function today(){return new Date().toISOString().slice(0,10);}
function usage(){try{var u=JSON.parse(localStorage.getItem('tn-usage')||'{}');if(u.date!==today())u={date:today(),counts:{}};return u;}catch(e){return{date:today(),counts:{}}}}
function bump(slug){var u=usage();u.counts[slug]=(u.counts[slug]||0)+1;localStorage.setItem('tn-usage',JSON.stringify(u));return u.counts[slug];}
window.TN_LAYERS.usage=usage;
function limitsFor(slug){var c=toolCfg(slug);var t=(CFG.tiers&&CFG.tiers[userTier()])||{};
return{maxFileMB:(c.limits&&c.limits.maxFileMB)||t.maxFileMB||100,
dailyUses:(c.limits&&c.limits.dailyUses)||t.dailyUses||null};}
function lockOverlay(reason,slug){var panel=document.querySelector('.panel');if(!panel||panel.querySelector('.lock-overlay'))return;
panel.style.position='relative';
var titles={pro:'This is a Pro tool',locked:'This tool is locked',disabled:'This tool is unavailable',limit:'Daily limit reached'};
var msgs={pro:'Upgrade to ToolNest Pro to unlock this tool and remove limits.',locked:'This tool is not available right now.',disabled:'The admin has temporarily disabled this tool.',limit:'You have used this tool the maximum times today on your plan. Upgrade to Pro for unlimited use.'};
var d=document.createElement('div');d.className='lock-overlay';
d.innerHTML='<div class="lock-box"><div class="lock-icon">'+(reason==='disabled'?'⛔':'🔒')+'</div><h2>'+titles[reason]+'</h2><p>'+msgs[reason]+'</p>'+
(reason==='pro'||reason==='limit'?'<button class="btn" id="tnUpgrade">Upgrade to Pro</button> ':'')+
'<a class="btn ghost" href="index.html">Browse Free Tools</a></div>';
panel.appendChild(d);
panel.querySelectorAll('input,textarea,select,button').forEach(function(el){if(!d.contains(el))el.disabled=true;});
var up=d.querySelector('#tnUpgrade');if(up)up.onclick=showUpgrade;}
function showUpgrade(){var m=document.createElement('div');m.className='modal-back';
var price=(CFG.site&&CFG.site.proPrice)||'$4.99/month';
m.innerHTML='<div class="modal"><button class="modal-x" aria-label="Close">×</button><h2>ToolNest Pro</h2>'+
'<p class="price">'+price+'</p><ul class="pro-list"><li>All Pro tools unlocked</li><li>Unlimited daily uses</li><li>Larger file limits</li><li>Priority new tools</li></ul>'+
'<p class="muted">Payments are coming soon. Every current tool stays free meanwhile.</p>'+
'<div class="row"><button class="btn" id="tnProSoon">Notify Me at Launch</button><button class="btn ghost" id="tnProPreview">Preview Pro (testing)</button></div></div>';
document.body.appendChild(m);
function close(){m.remove();}
m.querySelector('.modal-x').onclick=close;m.onclick=function(e){if(e.target===m)close();};
m.querySelector('#tnProSoon').onclick=function(){toast('Thanks! Pro launch updates coming soon.');close();};
m.querySelector('#tnProPreview').onclick=function(){localStorage.setItem('tn-user-tier','pro');toast('Pro preview on (testing only)');location.reload();};}
window.TN_LAYERS.showUpgrade=showUpgrade;
function planChip(){var nav=document.querySelector('.nav-actions');if(!nav||document.getElementById('tnPlan'))return;
var t=userTier();var b=document.createElement('button');b.id='tnPlan';b.className='iconbtn plan-'+t;
b.textContent=t==='pro'?'★ Pro':t==='free'?'Free Account':'Guest';
b.title='Your plan. Click for Pro details.';
b.onclick=function(){if(userTier()==='pro'){if(confirm('Pro preview is on. Turn it off and return to Guest?')){localStorage.setItem('tn-user-tier','guest');location.reload();}}else showUpgrade();};
var tb=document.getElementById('themeBtn');nav.insertBefore(b,tb||nav.firstChild);}
function badgeCards(){document.querySelectorAll('#allTools .card').forEach(function(card){
var slug=card.dataset.slug,c=toolCfg(slug);var media=card.querySelector('.media');
card.querySelectorAll('.tier-badge,.feat-badge').forEach(function(x){x.remove();});
card.classList.toggle('is-disabled',c.enabled===false);
if(c.enabled===false)media.insertAdjacentHTML('beforeend','<span class="tier-badge tb-disabled">Disabled</span>');
else if(c.tier==='pro')media.insertAdjacentHTML('beforeend','<span class="tier-badge tb-pro">★ Pro</span>');
else if(c.tier==='locked')media.insertAdjacentHTML('beforeend','<span class="tier-badge tb-locked">🔒 Locked</span>');
if(c.featured)media.insertAdjacentHTML('beforeend','<span class="feat-badge">Featured</span>');});
/* order */
document.querySelectorAll('.tool-grid').forEach(function(grid){
[].slice.call(grid.children).sort(function(a,b){return (toolCfg(a.dataset.slug).order||999)-(toolCfg(b.dataset.slug).order||999);}).forEach(function(c){grid.appendChild(c);});});
/* featured row */
var fsec=document.getElementById('featuredSection'),fgrid=document.getElementById('featuredGrid');
if(fsec&&fgrid){fgrid.innerHTML='';var n=0;
Object.keys(CFG.tools||{}).filter(function(s){return CFG.tools[s].featured&&CFG.tools[s].enabled!==false;})
.sort(function(a,b){return (CFG.tools[a].order||999)-(CFG.tools[b].order||999);})
.forEach(function(slug){var c=document.querySelector('#allTools .card[data-slug="'+slug+'"]');if(c){var cl=c.cloneNode(true);cl.classList.add('in');fgrid.appendChild(cl);n++;}});
fsec.classList.toggle('show',n>0);}}
function apply(){planChip();badgeCards();
var slug=document.body.dataset.tool;
if(slug){var chk=canUse(slug);
if(!chk.ok){lockOverlay(chk.reason,slug);return;}
var lim=limitsFor(slug);var used=bump(slug);
if(lim.dailyUses&&used>lim.dailyUses){lockOverlay('limit',slug);return;}
/* file size guard */
document.querySelectorAll('input[type=file]').forEach(function(inp){
inp.addEventListener('change',function(){var max=limitsFor(slug).maxFileMB*1048576;
for(var i=0;i<inp.files.length;i++){if(inp.files[i].size>max){toast('File too large for your plan (max '+limitsFor(slug).maxFileMB+' MB). Pro raises this limit.');inp.value='';return;}}});});}}
document.addEventListener('DOMContentLoaded',apply);
})();
