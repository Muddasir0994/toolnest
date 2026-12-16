(function(){var t=localStorage.getItem('tn-theme');if(t)document.documentElement.dataset.theme=t;
document.addEventListener('DOMContentLoaded',function(){var b=document.getElementById('themeBtn');if(b)b.onclick=function(){var d=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=d;localStorage.setItem('tn-theme',d);b.textContent=d==='dark'?'☀ Light':'🌙 Dark';};if(b&&document.documentElement.dataset.theme==='dark')b.textContent='☀ Light';});})();
function toast(m){var e=document.querySelector('.toast');if(!e){e=document.createElement('div');e.className='toast';document.body.appendChild(e);}e.textContent=m;e.classList.add('show');setTimeout(function(){e.classList.remove('show')},2200);}
function copyText(t){navigator.clipboard.writeText(t).then(function(){toast('Copied to clipboard')});}
function downloadBlob(blob,name){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;a.click();setTimeout(function(){URL.revokeObjectURL(a.href)},4000);toast('Download started');}
function fmtBytes(n){if(n<1024)return n+' B';if(n<1048576)return (n/1024).toFixed(1)+' KB';return (n/1048576).toFixed(2)+' MB';}
