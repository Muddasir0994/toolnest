#!/usr/bin/env python3
import pathlib, json, html
ROOT=pathlib.Path(__file__).parent
DOMAIN="https://toolnest.onrender.com"
LOGO='<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="3" y="3" width="58" height="58" rx="15" fill="#241b63" stroke="#f59e0b" stroke-width="3"/><path d="M32 14 L50 24 L32 34 L14 24 Z" fill="#f59e0b"/><path d="M20 29 V42 C20 47 44 47 44 42 V29 L32 36 Z" fill="#fff"/><path d="M50 24 V38" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/><circle cx="50" cy="42" r="3.5" fill="#f59e0b"/></svg>'
ICONS={
"pdf":'<svg viewBox="0 0 64 64"><rect x="14" y="6" width="36" height="52" rx="5" fill="#fff"/><path d="M38 6l12 12H38z" fill="#fecaca"/><text x="32" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#dc2626" font-family="Arial">PDF</text></svg>',
"image":'<svg viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="44" rx="6" fill="#fff"/><circle cx="20" cy="22" r="5" fill="#f59e0b"/><path d="M6 48 L24 30 L36 42 L44 34 L58 48 L58 54 L6 54Z" fill="#10b981"/></svg>',
"text":'<svg viewBox="0 0 64 64"><rect x="10" y="6" width="44" height="52" rx="5" fill="#fff"/><path d="M18 20h28M18 30h28M18 40h18" stroke="#5b4bdb" stroke-width="4" stroke-linecap="round"/></svg>',
"code":'<svg viewBox="0 0 64 64"><path d="M22 18 L8 32 L22 46 M42 18 L56 32 L42 46" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 12 L28 52" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/></svg>',
"calc":'<svg viewBox="0 0 64 64"><rect x="14" y="6" width="36" height="52" rx="6" fill="#fff"/><rect x="20" y="12" width="24" height="10" rx="2" fill="#c7d2fe"/><g fill="#5b4bdb"><circle cx="23" cy="32" r="3"/><circle cx="32" cy="32" r="3"/><circle cx="41" cy="32" r="3"/><circle cx="23" cy="42" r="3"/><circle cx="32" cy="42" r="3"/><circle cx="41" cy="42" r="3" fill="#f59e0b"/></g></svg>',
"qr":'<svg viewBox="0 0 64 64"><rect x="8" y="8" width="48" height="48" rx="6" fill="#fff"/><g fill="#17182b"><rect x="14" y="14" width="12" height="12"/><rect x="38" y="14" width="12" height="12"/><rect x="14" y="38" width="12" height="12"/><rect x="34" y="34" width="6" height="6"/><rect x="44" y="40" width="6" height="6"/><rect x="36" y="46" width="6" height="6"/></g><g fill="#fff"><rect x="18" y="18" width="4" height="4"/><rect x="42" y="18" width="4" height="4"/><rect x="18" y="42" width="4" height="4"/></g></svg>',
"lock":'<svg viewBox="0 0 64 64"><rect x="12" y="28" width="40" height="30" rx="6" fill="#f59e0b"/><path d="M20 28v-8a12 12 0 0 1 24 0v8" stroke="#fff" stroke-width="6" fill="none"/><circle cx="32" cy="42" r="5" fill="#241b63"/></svg>',
"color":'<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fff"/><circle cx="24" cy="24" r="7" fill="#ef4444"/><circle cx="42" cy="26" r="7" fill="#f59e0b"/><circle cx="30" cy="42" r="7" fill="#10b981"/><circle cx="44" cy="42" r="5" fill="#5b4bdb"/></svg>'}
GRAD={"PDF Tools":"linear-gradient(135deg,#dc2626,#f97316)","Image Tools":"linear-gradient(135deg,#059669,#10b981)","Text Tools":"linear-gradient(135deg,#5b4bdb,#8b5cf6)","Developer Tools":"linear-gradient(135deg,#0f766e,#06b6d4)","Calculators":"linear-gradient(135deg,#b45309,#f59e0b)","Generators":"linear-gradient(135deg,#be185d,#ec4899)"}
# slug,title,cat,icon,desc,summary,takeaways,ui,js,faqs
TOOLS=[]
def T(*a): TOOLS.append(a)
T("pdf-merge","PDF Merge","PDF Tools","pdf","Combine multiple PDF files into one document in seconds.",
"Merge PDF files online for free: add two or more PDFs, arrange them in order, and download one combined document. Files are processed in your browser and never uploaded.",
["Free and unlimited, no sign-up","Files never leave your device","Keep the order you choose"],
'<div class="drop" id="drop"><b>Drop PDF files here or click to choose</b><small>Select 2 or more PDF files</small></div><input type="file" id="files" accept="application/pdf" multiple hidden><div class="result" id="list"></div><div class="row"><button class="btn" id="go">Merge PDFs</button></div>',
"""var chosen=[];var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};inp.onchange=function(){chosen=[].slice.call(inp.files);show()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');chosen=[].slice.call(e.dataTransfer.files).filter(function(f){return f.type==='application/pdf'});show()};
function show(){document.getElementById('list').innerHTML=chosen.length?chosen.map(function(f,i){return (i+1)+'. '+f.name+' ('+fmtBytes(f.size)+')'}).join('<br>'):'';}
document.getElementById('go').onclick=async function(){if(chosen.length<2){toast('Choose at least 2 PDF files');return;}
try{var out=await PDFLib.PDFDocument.create();for(var f of chosen){var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());var pages=await out.copyPages(doc,doc.getPageIndices());pages.forEach(function(p){out.addPage(p)});}
var bytes=await out.save();downloadBlob(new Blob([bytes],{type:'application/pdf'}),'merged.pdf');}catch(e){toast('Could not merge: '+e.message)}};""",
[("Is PDF Merge free?","Yes, completely free with no sign-up and no page limit."),("Are my files uploaded?","No. Merging happens in your browser, so your documents never leave your device."),("Can I change the order?","Files are merged in the order you select them. Re-select in a different order to change it.")])
T("pdf-split","PDF Split","PDF Tools","pdf","Extract a page range from a PDF into a new file.",
"Split a PDF online for free: choose a PDF, enter the pages you want (for example 1-3 or 2,5,7), and download them as a new PDF. Processing happens in your browser.",
["Extract any pages or ranges","No upload, fully private","Free with no limits"],
'<div class="drop" id="drop"><b>Drop a PDF here or click to choose</b><small>One PDF file</small></div><input type="file" id="files" accept="application/pdf" hidden><div class="result" id="info"></div><label class="f">Pages to extract (e.g. 1-3,5)</label><input type="text" id="pages" placeholder="1-3"><div class="row"><button class="btn" id="go">Extract Pages</button></div>',
"""var file=null,total=0;var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};inp.onchange=async function(){file=inp.files[0];if(!file)return;var d=await PDFLib.PDFDocument.load(await file.arrayBuffer());total=d.getPageCount();document.getElementById('info').textContent=file.name+' — '+total+' pages';};
function parsePages(s,max){var out=[];s.split(',').forEach(function(part){part=part.trim();if(!part)return;var m=part.match(/^(\\d+)-(\\d+)$/);if(m){for(var i=+m[1];i<=+m[2];i++)if(i>=1&&i<=max)out.push(i-1);}else if(/^\\d+$/.test(part)){var n=+part;if(n>=1&&n<=max)out.push(n-1);}});return out;}
document.getElementById('go').onclick=async function(){if(!file){toast('Choose a PDF first');return;}var idx=parsePages(document.getElementById('pages').value,total);if(!idx.length){toast('Enter valid pages, e.g. 1-3');return;}
var src=await PDFLib.PDFDocument.load(await file.arrayBuffer());var out=await PDFLib.PDFDocument.create();var pages=await out.copyPages(src,idx);pages.forEach(function(p){out.addPage(p)});downloadBlob(new Blob([await out.save()],{type:'application/pdf'}),'split.pdf');};""",
[("How do I write page ranges?","Use commas and dashes, for example 1-3,5,8-10."),("Is it private?","Yes, the PDF is processed in your browser and never uploaded.")])
T("pdf-to-images","PDF to Images","PDF Tools","pdf","Convert each PDF page into a PNG image.",
"Convert PDF pages to PNG images online for free. Each page becomes a downloadable image, rendered in your browser with no upload.",
["Every page as a PNG","High quality rendering","Private, no upload"],
'<div class="drop" id="drop"><b>Drop a PDF here or click to choose</b><small>Pages will appear below as images</small></div><input type="file" id="files" accept="application/pdf" hidden><div class="result" id="out"></div>',
"""var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};
inp.onchange=async function(){var f=inp.files[0];if(!f)return;var out=document.getElementById('out');out.innerHTML='Rendering...';
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
var pdf=await pdfjsLib.getDocument({data:await f.arrayBuffer()}).promise;out.innerHTML='';
for(var i=1;i<=pdf.numPages;i++){var page=await pdf.getPage(i);var vp=page.getViewport({scale:2});var c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;await page.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
var url=c.toDataURL('image/png');var d=document.createElement('div');d.innerHTML='<p><b>Page '+i+'</b></p><img src="'+url+'" style="max-width:100%;border-radius:10px"><div class="row"><a class="btn" download="page-'+i+'.png" href="'+url+'">Download PNG</a></div>';out.appendChild(d);}};""",
[("What image format do I get?","PNG images at twice the page size for sharp quality."),("Are files uploaded?","No, rendering happens in your browser.")])
T("image-compressor","Image Compressor","Image Tools","image","Shrink JPG and PNG images while keeping quality.",
"Compress images online for free: reduce JPG or PNG file size with a quality slider and download the smaller file. Images are processed in your browser and never uploaded.",
["Adjustable quality slider","See size saved instantly","Private, no upload"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>JPG, PNG or WebP</small></div><input type="file" id="files" accept="image/*" hidden><label class="f">Quality: <span id="qv">75</span>%</label><input type="range" id="q" min="10" max="100" value="75"><div class="result" id="out"></div><div class="row"><button class="btn" id="go">Compress Image</button></div>',
"""var file=null;var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};
inp.onchange=function(){file=inp.files[0];if(file)document.getElementById('out').textContent=file.name+' — '+fmtBytes(file.size);};
document.getElementById('q').oninput=function(){document.getElementById('qv').textContent=this.value};
document.getElementById('go').onclick=function(){if(!file){toast('Choose an image first');return;}var img=new Image();img.onload=function(){var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;c.getContext('2d').drawImage(img,0,0);
c.toBlob(function(b){document.getElementById('out').innerHTML='Original: '+fmtBytes(file.size)+'<br>Compressed: <b>'+fmtBytes(b.size)+'</b> ('+Math.max(0,Math.round((1-b.size/file.size)*100))+'% smaller)';downloadBlob(b,'compressed.jpg');},'image/jpeg',document.getElementById('q').value/100);};img.src=URL.createObjectURL(file);};""",
[("Will quality drop?","At 75% quality most photos look the same but are much smaller. Lower the slider for smaller files."),("Is my image uploaded?","No, compression happens in your browser.")])
T("image-resizer","Image Resizer","Image Tools","image","Resize an image to exact width and height in pixels.",
"Resize images online for free: set the exact width and height in pixels and download the resized image. Works in your browser with no upload.",
["Exact pixel dimensions","Keep or break aspect ratio","Private, no upload"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>JPG, PNG or WebP</small></div><input type="file" id="files" accept="image/*" hidden><div class="cols"><div><label class="f">Width (px)</label><input type="number" id="w"></div><div><label class="f">Height (px)</label><input type="number" id="h"></div></div><div class="checks"><label><input type="checkbox" id="lock" checked> Keep aspect ratio</label></div><div class="row"><button class="btn" id="go">Resize & Download</button></div><div class="result" id="out"></div>',
"""var file=null,ratio=1;var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};
inp.onchange=function(){file=inp.files[0];if(!file)return;var img=new Image();img.onload=function(){ratio=img.naturalWidth/img.naturalHeight;document.getElementById('w').value=img.naturalWidth;document.getElementById('h').value=img.naturalHeight;document.getElementById('out').textContent='Original: '+img.naturalWidth+' x '+img.naturalHeight+' px';};img.src=URL.createObjectURL(file);};
document.getElementById('w').oninput=function(){if(document.getElementById('lock').checked&&this.value)document.getElementById('h').value=Math.round(this.value/ratio)};
document.getElementById('h').oninput=function(){if(document.getElementById('lock').checked&&this.value)document.getElementById('w').value=Math.round(this.value*ratio)};
document.getElementById('go').onclick=function(){if(!file){toast('Choose an image first');return;}var w=+document.getElementById('w').value,h=+document.getElementById('h').value;if(!w||!h){toast('Enter width and height');return;}
var img=new Image();img.onload=function(){var c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(img,0,0,w,h);c.toBlob(function(b){downloadBlob(b,'resized.png')},'image/png');};img.src=URL.createObjectURL(file);};""",
[("What format is the output?","PNG, so quality stays sharp at the new size.")])
T("image-converter","JPG to PNG Converter","Image Tools","image","Convert images between JPG, PNG and WebP formats.",
"Convert JPG to PNG, PNG to JPG or WebP online for free. Pick an image, choose the output format, and download. Conversion happens in your browser.",
["JPG, PNG and WebP","Instant download","Private, no upload"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>Any common image format</small></div><input type="file" id="files" accept="image/*" hidden><label class="f">Convert to</label><select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select><div class="row"><button class="btn" id="go">Convert & Download</button></div>',
"""var file=null;var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};inp.onchange=function(){file=inp.files[0];if(file)toast(file.name+' selected')};
document.getElementById('go').onclick=function(){if(!file){toast('Choose an image first');return;}var fmt=document.getElementById('fmt').value;var ext=fmt.split('/')[1].replace('jpeg','jpg');
var img=new Image();img.onload=function(){var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;var x=c.getContext('2d');if(fmt==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);}x.drawImage(img,0,0);c.toBlob(function(b){downloadBlob(b,'converted.'+ext)},fmt,.92);};img.src=URL.createObjectURL(file);};""",
[("Can I convert PNG to JPG?","Yes, choose JPG as the output format. Transparent areas become white.")])
T("word-counter","Word Counter","Text Tools","text","Count words, characters, sentences and reading time.",
"Count words and characters online for free as you type, with sentence count and estimated reading time. Your text stays in your browser.",
["Live counting as you type","Reading time estimate","Private, nothing stored"],
'<label class="f">Your text</label><textarea id="t" placeholder="Type or paste your text here..."></textarea><div class="stats" id="s"></div>',
"""var t=document.getElementById('t');function upd(){var v=t.value;var words=(v.trim().match(/\\S+/g)||[]).length;var chars=v.length;var noSpace=v.replace(/\\s/g,'').length;var sent=(v.match(/[.!?]+/g)||[]).length;var mins=words/200;
document.getElementById('s').innerHTML=[['Words',words],['Characters',chars],['Without spaces',noSpace],['Sentences',sent],['Reading time',mins<1?Math.ceil(mins*60)+' sec':mins.toFixed(1)+' min']].map(function(x){return '<div class="stat"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>'}).join('');}
t.oninput=upd;upd();""",
[("How is reading time calculated?","At an average reading speed of 200 words per minute.")])
T("online-notepad","Online Notepad","Text Tools","text","A simple notepad that auto-saves in your browser.",
"Write notes online with automatic saving in your browser, word count, and one-click download as a text file. No account needed and nothing is uploaded.",
["Auto-saves as you type","Download as .txt","Works offline after load"],
'<label class="f">Title</label><input type="text" id="title" placeholder="My note"><label class="f">Note</label><textarea id="t" style="min-height:300px" placeholder="Start writing..."></textarea><div class="row"><button class="btn" id="dl">Download .txt</button><button class="btn ghost" id="copy">Copy</button><button class="btn ghost" id="clear">Clear</button></div><div class="result" id="out"></div>',
"""var t=document.getElementById('t'),title=document.getElementById('title');t.value=localStorage.getItem('tn-note')||'';title.value=localStorage.getItem('tn-note-title')||'';
function save(){localStorage.setItem('tn-note',t.value);localStorage.setItem('tn-note-title',title.value);var w=(t.value.trim().match(/\\S+/g)||[]).length;document.getElementById('out').textContent='Saved automatically • '+w+' words • '+t.value.length+' characters';}
t.oninput=save;title.oninput=save;save();
document.getElementById('dl').onclick=function(){downloadBlob(new Blob([t.value],{type:'text/plain'}),(title.value||'note')+'.txt')};
document.getElementById('copy').onclick=function(){copyText(t.value)};
document.getElementById('clear').onclick=function(){if(confirm('Clear this note?')){t.value='';save();}};""",
[("Where is my note saved?","In your browser storage on this device only. Clearing browser data removes it, so download important notes.")])
T("case-converter","Text Case Converter","Text Tools","text","Convert text to UPPERCASE, lowercase, Title Case and more.",
"Convert text case online for free: UPPERCASE, lowercase, Title Case, Sentence case, camelCase and snake_case with one click.",
["Six case styles","One-click copy","Instant results"],
'<label class="f">Your text</label><textarea id="t" placeholder="Type or paste text..."></textarea><div class="row" id="btns"></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="row"><button class="btn" id="copy">Copy Result</button></div>',
"""var modes={'UPPERCASE':function(s){return s.toUpperCase()},'lowercase':function(s){return s.toLowerCase()},
'Title Case':function(s){return s.toLowerCase().replace(/\\b\\w/g,function(c){return c.toUpperCase()})},
'Sentence case':function(s){return s.toLowerCase().replace(/(^\\s*\\w|[.!?]\\s*\\w)/g,function(c){return c.toUpperCase()})},
'camelCase':function(s){return s.toLowerCase().replace(/[^a-zA-Z0-9]+(.)/g,function(m,c){return c.toUpperCase()}).replace(/^[A-Z]/,function(c){return c.toLowerCase()})},
'snake_case':function(s){return s.trim().toLowerCase().replace(/[^a-z0-9]+/g,'_').replace(/^_+|_+$/g,'')}};
var box=document.getElementById('btns');Object.keys(modes).forEach(function(k){var b=document.createElement('button');b.className='btn ghost';b.textContent=k;b.onclick=function(){document.getElementById('o').value=modes[k](document.getElementById('t').value)};box.appendChild(b);});
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("What is Title Case?","Every Word Starts With A Capital Letter, common for headings.")])
T("remove-duplicate-lines","Remove Duplicate Lines","Text Tools","text","Clean a list by removing repeated lines instantly.",
"Remove duplicate lines from text or lists online for free, keeping the first copy of each line. Optional case-insensitive matching and sorting.",
["Keeps first occurrence","Case-insensitive option","Sort A to Z option"],
'<label class="f">Your list (one item per line)</label><textarea id="t" placeholder="apple&#10;banana&#10;apple"></textarea><div class="checks"><label><input type="checkbox" id="ci"> Ignore case</label><label><input type="checkbox" id="sort"> Sort A-Z</label></div><div class="row"><button class="btn" id="go">Remove Duplicates</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="result" id="out"></div>',
"""document.getElementById('go').onclick=function(){var lines=document.getElementById('t').value.split(/\\r?\\n/);var ci=document.getElementById('ci').checked;var seen={},out=[];
lines.forEach(function(l){var k=ci?l.trim().toLowerCase():l.trim();if(k&&!seen[k]){seen[k]=1;out.push(l.trim());}});
if(document.getElementById('sort').checked)out.sort(function(a,b){return a.localeCompare(b)});
document.getElementById('o').value=out.join('\\n');document.getElementById('out').textContent=lines.filter(function(l){return l.trim()}).length+' lines in, '+out.length+' unique lines out.';};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Are blank lines removed?","Yes, empty lines are skipped in the result.")])
T("lorem-ipsum-generator","Lorem Ipsum Generator","Generators","text","Generate placeholder paragraphs, sentences or words.",
"Generate Lorem Ipsum placeholder text online for free: choose paragraphs, sentences or words and copy instantly for your designs and mockups.",
["Paragraphs, sentences or words","One-click copy","Classic dummy text"],
'<div class="cols"><div><label class="f">Amount</label><input type="number" id="n" value="3" min="1" max="100"></div><div><label class="f">Type</label><select id="type"><option value="p">Paragraphs</option><option value="s">Sentences</option><option value="w">Words</option></select></div></div><div class="row"><button class="btn" id="go">Generate</button><button class="btn ghost" id="copy">Copy</button></div><label class="f">Result</label><textarea id="o" readonly style="min-height:220px"></textarea>',
"""var W='lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam quis nostrud exercitation ullamco laboris nisi aliquip ex ea commodo consequat duis aute irure in reprehenderit voluptate velit esse cillum fugiat nulla pariatur'.split(' ');
function rnd(n){return Math.floor(Math.random()*n)}function sent(){var n=6+rnd(10),a=[];for(var i=0;i<n;i++)a.push(W[rnd(W.length)]);a[0]=a[0][0].toUpperCase()+a[0].slice(1);return a.join(' ')+'.';}
function para(){var a=[];for(var i=0;i<4+rnd(4);i++)a.push(sent());return a.join(' ');}
document.getElementById('go').onclick=function(){var n=Math.max(1,Math.min(100,+document.getElementById('n').value||1)),ty=document.getElementById('type').value,out=[];
if(ty==='p'){for(var i=0;i<n;i++)out.push(para());document.getElementById('o').value=out.join('\\n\\n');}
else if(ty==='s'){for(var i=0;i<n;i++)out.push(sent());document.getElementById('o').value=out.join(' ');}
else{for(var i=0;i<n;i++)out.push(W[rnd(W.length)]);document.getElementById('o').value=out.join(' ');}};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};document.getElementById('go').click();""",
[("What is Lorem Ipsum used for?","Placeholder text in designs and layouts before real content is ready.")])
T("diff-checker","Diff Checker","Text Tools","code","Compare two texts and see what changed line by line.",
"Compare two texts online for free and highlight added and removed lines side by side. Useful for documents, code and lists. Your text never leaves your browser.",
["Line-by-line comparison","Added and removed highlighted","Private, no upload"],
'<div class="cols"><div><label class="f">Original text</label><textarea id="a"></textarea></div><div><label class="f">Changed text</label><textarea id="b"></textarea></div></div><div class="row"><button class="btn" id="go">Compare</button></div><div class="result" id="out" style="font-family:monospace;white-space:pre-wrap"></div>',
"""function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
document.getElementById('go').onclick=function(){var A=document.getElementById('a').value.split('\\n'),B=document.getElementById('b').value.split('\\n');
var m=A.length,n=B.length,dp=[];for(var i=0;i<=m;i++){dp.push(new Array(n+1).fill(0));}
for(i=m-1;i>=0;i--)for(var j=n-1;j>=0;j--)dp[i][j]=A[i]===B[j]?dp[i+1][j+1]+1:Math.max(dp[i+1][j],dp[i][j+1]);
var out=[],x=0,y=0,add=0,del=0;while(x<m&&y<n){if(A[x]===B[y]){out.push('  '+esc(A[x]));x++;y++;}else if(dp[x+1][y]>=dp[x][y+1]){out.push('<span style="background:#fee2e2;color:#991b1b">- '+esc(A[x])+'</span>');x++;del++;}else{out.push('<span style="background:#dcfce7;color:#166534">+ '+esc(B[y])+'</span>');y++;add++;}}
while(x<m){out.push('<span style="background:#fee2e2;color:#991b1b">- '+esc(A[x])+'</span>');x++;del++;}
while(y<n){out.push('<span style="background:#dcfce7;color:#166534">+ '+esc(B[y])+'</span>');y++;add++;}
document.getElementById('out').innerHTML='<b>'+add+' lines added, '+del+' lines removed</b>\\n\\n'+out.join('\\n');};""",
[("How are changes shown?","Green lines with + were added, red lines with - were removed.")])
T("json-formatter","JSON Formatter","Developer Tools","code","Format, validate and minify JSON instantly.",
"Format and validate JSON online for free: paste messy JSON and get clean, indented output, or minify it to one line. Errors are pinpointed for you.",
["Pretty-print with indentation","Clear error messages","Minify option"],
'<label class="f">JSON input</label><textarea id="t" placeholder="{&quot;name&quot;:&quot;ToolNest&quot;,&quot;free&quot;:true}"></textarea><div class="row"><button class="btn" id="fmt">Format JSON</button><button class="btn ghost" id="min">Minify</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="result" id="out"></div>',
"""function run(min){try{var v=JSON.parse(document.getElementById('t').value);document.getElementById('o').value=min?JSON.stringify(v):JSON.stringify(v,null,2);document.getElementById('out').innerHTML='<b style="color:#059669">Valid JSON</b>';}
catch(e){document.getElementById('o').value='';document.getElementById('out').innerHTML='<b style="color:#dc2626">Invalid JSON:</b> '+e.message;}}
document.getElementById('fmt').onclick=function(){run(false)};document.getElementById('min').onclick=function(){run(true)};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Does it validate JSON?","Yes, invalid JSON shows the exact error message from the parser.")])
T("base64-encode-decode","Base64 Encode / Decode","Developer Tools","code","Encode text to Base64 or decode Base64 back to text.",
"Encode and decode Base64 online for free, with full Unicode support for emojis and non-English text. Everything runs in your browser.",
["Unicode and emoji safe","Encode and decode","Instant, private"],
'<label class="f">Text</label><textarea id="t" placeholder="Type text or paste Base64..."></textarea><div class="row"><button class="btn" id="enc">Encode</button><button class="btn ghost" id="dec">Decode</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea>',
"""function enc(s){var b=new TextEncoder().encode(s);var bin='';b.forEach(function(x){bin+=String.fromCharCode(x)});return btoa(bin);}
function dec(s){var bin=atob(s.trim());var b=new Uint8Array(bin.length);for(var i=0;i<bin.length;i++)b[i]=bin.charCodeAt(i);return new TextDecoder().decode(b);}
document.getElementById('enc').onclick=function(){document.getElementById('o').value=enc(document.getElementById('t').value)};
document.getElementById('dec').onclick=function(){try{document.getElementById('o').value=dec(document.getElementById('t').value)}catch(e){toast('That is not valid Base64')}};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Is Base64 encryption?","No, Base64 is encoding, not encryption. Anyone can decode it.")])
T("url-encode-decode","URL Encode / Decode","Developer Tools","code","Encode or decode URL components safely.",
"Encode and decode URLs online for free: turn spaces and special characters into percent-encoding, or decode them back to readable text.",
["Percent-encoding done right","Encode and decode","Instant, private"],
'<label class="f">Text or URL</label><textarea id="t" placeholder="https://example.com/search?q=hello world"></textarea><div class="row"><button class="btn" id="enc">Encode</button><button class="btn ghost" id="dec">Decode</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea>',
"""document.getElementById('enc').onclick=function(){document.getElementById('o').value=encodeURIComponent(document.getElementById('t').value)};
document.getElementById('dec').onclick=function(){try{document.getElementById('o').value=decodeURIComponent(document.getElementById('t').value)}catch(e){toast('That is not valid URL encoding')}};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("When do I need URL encoding?","When putting text with spaces or symbols inside a link or query string.")])
T("markdown-to-html","Markdown to HTML","Developer Tools","code","Convert Markdown into clean HTML with live preview.",
"Convert Markdown to HTML online for free with a live preview. Paste Markdown, see how it renders, and copy the HTML code.",
["Live preview","Copy-ready HTML","Headings, lists, links, code"],
'<label class="f">Markdown</label><textarea id="t" placeholder="# Hello&#10;&#10;This is **bold** text."></textarea><div class="row"><button class="btn" id="copy">Copy HTML</button></div><label class="f">Preview</label><div class="result" id="prev"></div><label class="f">HTML code</label><textarea id="o" readonly></textarea>',
"""var t=document.getElementById('t');function upd(){var h=marked.parse(t.value||'');document.getElementById('prev').innerHTML=h;document.getElementById('o').value=h;}
t.oninput=upd;t.value='# Hello\\n\\nThis is **bold** and this is a [link](https://example.com).\\n\\n- One\\n- Two';upd();
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Which Markdown flavor?","Standard Markdown including headings, lists, links, images and code blocks.")])
T("qr-code-generator","QR Code Generator","Generators","qr","Create a QR code for any link or text and download it.",
"Generate QR codes online for free for links, Wi-Fi details or plain text, then download a crisp PNG. Codes are created in your browser and never expire.",
["Free, never expires","Download PNG","Links, text, anything"],
'<label class="f">Link or text</label><input type="text" id="t" placeholder="https://example.com"><div class="row"><button class="btn" id="go">Generate QR Code</button><button class="btn ghost" id="dl">Download PNG</button></div><div class="result" id="out" style="text-align:center"></div>',
"""var qr=null;function gen(){var v=document.getElementById('t').value.trim();if(!v){toast('Enter a link or text');return;}
var out=document.getElementById('out');out.innerHTML='';qr=new QRCode(out,{text:v,width:256,height:256,correctLevel:QRCode.CorrectLevel.M});}
document.getElementById('go').onclick=gen;document.getElementById('t').value='https://example.com';gen();
document.getElementById('dl').onclick=function(){var img=document.querySelector('#out img');var c=document.querySelector('#out canvas');
if(c){c.toBlob(function(b){downloadBlob(b,'qr-code.png')});}else if(img){fetch(img.src).then(function(r){return r.blob()}).then(function(b){downloadBlob(b,'qr-code.png')});}else toast('Generate a QR code first');};""",
[("Do these QR codes expire?","No. The data is inside the code itself, so it works forever."),("Can I use it commercially?","Yes, the QR codes you create are yours to use anywhere.")])
T("password-generator","Password Generator","Generators","lock","Create strong, random passwords with one click.",
"Generate strong random passwords online for free using your browser secure random generator. Choose length and character types. Passwords are never sent anywhere.",
["Cryptographically secure random","Length 8 to 64","Never leaves your device"],
'<label class="f">Length: <span id="lv">16</span></label><input type="range" id="len" min="8" max="64" value="16"><div class="checks"><label><input type="checkbox" id="up" checked> Uppercase</label><label><input type="checkbox" id="low" checked> Lowercase</label><label><input type="checkbox" id="num" checked> Numbers</label><label><input type="checkbox" id="sym" checked> Symbols</label></div><div class="result" id="out" style="font-family:monospace;font-size:20px;text-align:center"></div><div class="row"><button class="btn" id="go">Generate Password</button><button class="btn ghost" id="copy">Copy</button></div>',
"""function gen(){var sets='';if(document.getElementById('up').checked)sets+='ABCDEFGHIJKLMNOPQRSTUVWXYZ';if(document.getElementById('low').checked)sets+='abcdefghijklmnopqrstuvwxyz';
if(document.getElementById('num').checked)sets+='0123456789';if(document.getElementById('sym').checked)sets+='!@#$%^&*()-_=+[]{}<>?';
if(!sets){toast('Pick at least one character type');return;}var len=+document.getElementById('len').value;var arr=new Uint32Array(len);crypto.getRandomValues(arr);
var out='';for(var i=0;i<len;i++)out+=sets[arr[i]%sets.length];document.getElementById('out').textContent=out;}
document.getElementById('len').oninput=function(){document.getElementById('lv').textContent=this.value;gen();};
document.getElementById('go').onclick=gen;document.getElementById('copy').onclick=function(){copyText(document.getElementById('out').textContent)};gen();""",
[("Is it safe to generate passwords online?","This generator runs entirely in your browser using secure random numbers. Nothing is sent to a server.")])
T("age-calculator","Age Calculator","Calculators","calc","Find exact age in years, months and days from a birth date.",
"Calculate exact age online for free from any date of birth, in years, months and days, plus total days lived and days until the next birthday.",
["Years, months and days","Next birthday countdown","Instant result"],
'<label class="f">Date of birth</label><input type="date" id="dob"><div class="row"><button class="btn" id="go">Calculate Age</button></div><div class="result" id="out"></div>',
"""document.getElementById('go').onclick=function(){var v=document.getElementById('dob').value;if(!v){toast('Pick your date of birth');return;}
var dob=new Date(v+'T00:00:00'),now=new Date();if(dob>now){toast('Date is in the future');return;}
var y=now.getFullYear()-dob.getFullYear(),m=now.getMonth()-dob.getMonth(),d=now.getDate()-dob.getDate();
if(d<0){m--;d+=new Date(now.getFullYear(),now.getMonth(),0).getDate();}if(m<0){y--;m+=12;}
var totalDays=Math.floor((now-dob)/86400000);var next=new Date(now.getFullYear(),dob.getMonth(),dob.getDate());if(next<now)next=new Date(now.getFullYear()+1,dob.getMonth(),dob.getDate());
var toNext=Math.ceil((next-now)/86400000);
document.getElementById('out').innerHTML='<div class="big">'+y+' years, '+m+' months, '+d+' days</div>Total days lived: '+totalDays.toLocaleString()+'<br>Next birthday in '+toNext+' days';};""",
[("Does it handle leap years?","Yes, the calculation uses real calendar dates.")])
T("percentage-calculator","Percentage Calculator","Calculators","calc","Work out percentages, increases and discounts fast.",
"Calculate percentages online for free: what is X% of Y, X is what percent of Y, and percentage increase or decrease between two numbers.",
["Three modes in one","Discounts and markups","Instant answers"],
'<div class="cols"><div><label class="f">Value A</label><input type="number" id="a" placeholder="e.g. 20"></div><div><label class="f">Value B</label><input type="number" id="b" placeholder="e.g. 150"></div></div><div class="result" id="out"></div>',
"""function upd(){var a=parseFloat(document.getElementById('a').value),b=parseFloat(document.getElementById('b').value);var o=document.getElementById('out');
if(isNaN(a)||isNaN(b)){o.innerHTML='Enter both values to see results.';return;}
var lines=[a+'% of '+b+' = <b>'+(a/100*b).toFixed(2)+'</b>'];
if(b!==0)lines.push(a+' is <b>'+(a/b*100).toFixed(2)+'%</b> of '+b);
if(a!==0)lines.push('Change from '+a+' to '+b+': <b>'+((b-a)/Math.abs(a)*100).toFixed(2)+'%</b> '+(b>=a?'increase':'decrease'));
o.innerHTML=lines.join('<br>');}
document.getElementById('a').oninput=upd;document.getElementById('b').oninput=upd;upd();""",
[("How do I calculate a discount?","Enter the discount percent as A and the price as B. The first line is the amount you save.")])
T("bmi-calculator","BMI Calculator","Calculators","calc","Check body mass index from height and weight.",
"Calculate BMI online for free from your height and weight, with the standard category from underweight to obese and the healthy weight range for your height.",
["Metric and imperial","Healthy range shown","Instant category"],
'<div class="cols"><div><label class="f">Height (cm)</label><input type="number" id="h" placeholder="175"></div><div><label class="f">Weight (kg)</label><input type="number" id="w" placeholder="70"></div></div><div class="result" id="out"></div>',
"""function upd(){var h=parseFloat(document.getElementById('h').value)/100,w=parseFloat(document.getElementById('w').value);var o=document.getElementById('out');
if(!h||!w){o.innerHTML='Enter height and weight.';return;}var bmi=w/(h*h);var cat=bmi<18.5?'Underweight':bmi<25?'Healthy weight':bmi<30?'Overweight':'Obese';
o.innerHTML='<div class="big">BMI '+bmi.toFixed(1)+' — '+cat+'</div>Healthy weight for your height: '+(18.5*h*h).toFixed(1)+' to '+(24.9*h*h).toFixed(1)+' kg';}
document.getElementById('h').oninput=upd;document.getElementById('w').oninput=upd;upd();""",
[("What is a healthy BMI?","Between 18.5 and 24.9 for most adults. BMI is a guide, not a diagnosis.")])
T("unit-converter","Unit Converter","Calculators","calc","Convert length, weight, temperature and data units.",
"Convert units online for free: length, weight, temperature and digital storage, with instant results as you type.",
["Length, weight, temperature, data","Instant conversion","Accurate factors"],
'<label class="f">Category</label><select id="cat"><option value="length">Length</option><option value="weight">Weight</option><option value="temp">Temperature</option><option value="data">Data storage</option></select><div class="cols"><div><label class="f">Value</label><input type="number" id="v" value="1"></div><div><label class="f">From</label><select id="from"></select></div></div><label class="f">To</label><select id="to"></select><div class="result" id="out"></div>',
"""var U={length:{Meters:1,Kilometers:1000,Centimeters:.01,Millimeters:.001,Miles:1609.344,Yards:.9144,Feet:.3048,Inches:.0254},
weight:{Kilograms:1,Grams:.001,Milligrams:.000001,Pounds:.453592,Ounces:.0283495,Tonnes:1000},
data:{Bytes:1,Kilobytes:1024,Megabytes:1048576,Gigabytes:1073741824,Terabytes:1099511627776}};
var cat=document.getElementById('cat'),from=document.getElementById('from'),to=document.getElementById('to');
function fill(){var units=cat.value==='temp'?['Celsius','Fahrenheit','Kelvin']:Object.keys(U[cat.value]);
from.innerHTML=to.innerHTML=units.map(function(u){return '<option>'+u+'</option>'}).join('');to.selectedIndex=1;upd();}
function upd(){var v=parseFloat(document.getElementById('v').value);var o=document.getElementById('out');if(isNaN(v)){o.textContent='';return;}
var r;if(cat.value==='temp'){var c=from.value==='Celsius'?v:from.value==='Fahrenheit'?(v-32)*5/9:v-273.15;r=to.value==='Celsius'?c:to.value==='Fahrenheit'?c*9/5+32:c+273.15;}
else r=v*U[cat.value][from.value]/U[cat.value][to.value];
o.innerHTML='<div class="big">'+v+' '+from.value+' = '+parseFloat(r.toFixed(8))+' '+to.value+'</div>';}
cat.onchange=fill;from.onchange=upd;to.onchange=upd;document.getElementById('v').oninput=upd;fill();""",
[("Which units are included?","Meters, miles, feet, kilograms, pounds, Celsius, Fahrenheit, bytes to terabytes and more.")])
T("color-picker","Color Picker","Generators","color","Pick any color and get HEX, RGB and HSL codes.",
"Pick colors online for free and copy HEX, RGB and HSL codes instantly, with a shade palette generated from your color.",
["HEX, RGB and HSL","Shade palette","One-click copy"],
'<label class="f">Choose a color</label><input type="color" id="c" value="#5b4bdb" style="height:64px;padding:4px"><div class="result" id="out"></div><div class="row" id="shades"></div>',
"""function hexRgb(h){return [parseInt(h.slice(1,3),16),parseInt(h.slice(3,5),16),parseInt(h.slice(5,7),16)];}
function upd(){var h=document.getElementById('c').value;var rgb=hexRgb(h);var r=rgb[0]/255,g=rgb[1]/255,b=rgb[2]/255;var mx=Math.max(r,g,b),mn=Math.min(r,g,b),l=(mx+mn)/2;var d=mx-mn;var s=d===0?0:d/(1-Math.abs(2*l-1));var hue=0;
if(d!==0){if(mx===r)hue=60*(((g-b)/d)%6);else if(mx===g)hue=60*((b-r)/d+2);else hue=60*((r-g)/d+4);}if(hue<0)hue+=360;
document.getElementById('out').innerHTML='HEX: <b>'+h.toUpperCase()+'</b> <button class="btn ghost" onclick="copyText(\\''+h.toUpperCase()+'\\')">Copy</button><br>RGB: <b>rgb('+rgb.join(', ')+')</b><br>HSL: <b>hsl('+Math.round(hue)+', '+Math.round(s*100)+'%, '+Math.round(l*100)+'%)</b>';
var sh=document.getElementById('shades');sh.innerHTML='';[0.15,0.3,0.45,0.6,0.75,0.9].forEach(function(f){var d2=document.createElement('button');var col='hsl('+Math.round(hue)+','+Math.round(s*100)+'%,'+Math.round(f*100)+'%)';d2.style.cssText='width:56px;height:56px;border-radius:14px;border:2px solid #fff;box-shadow:0 6px 14px rgba(0,0,0,.25);background:'+col;d2.title=col;d2.onclick=function(){copyText(col)};sh.appendChild(d2);});}
document.getElementById('c').oninput=upd;upd();""",
[("How do I copy a shade?","Click any shade square and its HSL code is copied.")])
T("character-counter","Character Counter","Text Tools","text","Count characters with and without spaces, plus limits.",
"Count characters online for free with and without spaces, words, and remaining characters for common limits like posts and meta descriptions.",
["With and without spaces","Social post limits","Live counting"],
'<label class="f">Your text</label><textarea id="t" placeholder="Type or paste text..."></textarea><div class="stats" id="s"></div><div class="result" id="out"></div>',
"""var t=document.getElementById('t');function upd(){var v=t.value;var words=(v.trim().match(/\\S+/g)||[]).length;
document.getElementById('s').innerHTML=[['Characters',v.length],['Without spaces',v.replace(/\\s/g,'').length],['Words',words],['Lines',v?v.split('\\n').length:0]].map(function(x){return '<div class="stat"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>'}).join('');
document.getElementById('out').innerHTML='X / Twitter post (280): '+(280-v.length)+' left<br>Meta description (160): '+(160-v.length)+' left<br>SMS (160): '+(160-v.length)+' left';}
t.oninput=upd;upd();""",
[("Why count characters?","Posts, ads, SMS and meta descriptions all have character limits.")])
CDN={"pdf-merge":'<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"></script>',
"pdf-split":'<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js"></script>',
"pdf-to-images":'<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>',
"qr-code-generator":'<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>',
"markdown-to-html":'<script src="https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.2/marked.min.js"></script>'}
def head(title,desc,path):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{DOMAIN}{path}">
<link rel="icon" href="data:image/svg+xml,{html.escape(LOGO,quote=True)}">
<link rel="stylesheet" href="assets/style.css"></head><body>'''
def header():
    return f'''<header class="site"><div class="wrap nav"><a class="logo" href="index.html">{LOGO}<span>Tool<em>Nest</em></span></a>
<nav><a href="index.html">All Tools</a><a href="index.html#pdf-tools">PDF</a><a href="index.html#image-tools">Images</a><a href="index.html#text-tools">Text</a>
<button class="iconbtn" id="themeBtn">🌙 Dark</button></nav></div></header>'''
def footer():
    cats=sorted(set(t[2] for t in TOOLS))
    links="".join(f'<li><a href="{t[0]}.html">{t[1]}</a></li>' for t in TOOLS[:8])
    catlinks="".join(f'<li><a href="index.html#{c.lower().replace(" ","-")}">{c}</a></li>' for c in cats)
    return f'''<footer class="site"><div class="wrap"><div class="foot-grid">
<div><a class="logo" href="index.html">{LOGO}<span>Tool<em>Nest</em></span></a>
<p>Free online tools that run in your browser. Your files are never uploaded, so your documents and images stay private.</p></div>
<div><h4>Popular Tools</h4><ul>{links}</ul></div>
<div><h4>Categories</h4><ul>{catlinks}</ul></div></div>
<div class="copy">© 2026 ToolNest. All tools are free to use.</div></div></footer>
<script src="assets/app.js"></script></body></html>'''
def tool_page(t):
    slug,title,cat,icon,desc,summary,takes,ui,js,faqs=t
    faq_schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    app_schema={"@context":"https://schema.org","@type":"WebApplication","name":title,"url":f"{DOMAIN}/{slug}.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}
    related=[x for x in TOOLS if x[2]==cat and x[0]!=slug][:3] or [x for x in TOOLS if x[0]!=slug][:3]
    rel="".join(card(x) for x in related)
    takes_html="".join(f"<li>{x}</li>" for x in takes)
    faq_html="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)
    return head(f"{title} Online Free | ToolNest",desc,f"/{slug}.html")+header()+f'''
<main class="tool"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a> › {cat} › {title}</div>
<h1 class="page">{title}</h1>
<div class="summary"><b>Summary:</b> {summary}</div>
<div class="takeaways"><h2>Key Takeaways</h2><ul>{takes_html}</ul></div>
<div class="panel">{ui}</div>
<h2>How to use {title}</h2><p>{summary} Simply use the tool above: add your input, adjust any options, and download or copy the result. There is no sign-up, no watermark and no limit, and because everything runs locally in your browser, your files and text stay on your device.</p>
<h2>Frequently Asked Questions</h2><div class="faq">{faq_html}</div>
<h2>Related Tools</h2><div class="grid">{rel}</div>
</div></main>
<script type="application/ld+json">{json.dumps(faq_schema)}</script>
<script type="application/ld+json">{json.dumps(app_schema)}</script>
{CDN.get(slug,"")}<script>{js}</script>'''+footer()
def card(t):
    slug,title,cat,icon,desc=t[0],t[1],t[2],t[3],t[4]
    return f'''<article class="card" data-cat="{cat}" data-name="{title.lower()} {desc.lower()}">
<div class="media" style="background:{GRAD[cat]}"><span class="badge">{cat}</span>{ICONS[icon]}</div>
<div class="body"><h3>{title}</h3><p>{desc}</p><a class="btn" href="{slug}.html">Open Tool</a></div></article>'''
HERO_ART='''<svg class="hero-art" viewBox="0 0 520 380" role="img" aria-label="Toolbox illustration">
<defs><linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f59e0b"/><stop offset="1" stop-color="#f97316"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dbeafe"/></linearGradient></defs>
<circle cx="260" cy="185" r="150" fill="rgba(255,255,255,.12)"/><circle cx="260" cy="185" r="112" fill="rgba(255,255,255,.14)"/>
<rect x="130" y="205" width="260" height="118" rx="20" fill="url(#g1)"/>
<rect x="130" y="205" width="260" height="34" rx="17" fill="#b45309"/>
<path d="M205 205v-28a55 30 0 0 1 110 0v28" fill="none" stroke="#fff" stroke-width="16"/>
<rect x="232" y="248" width="56" height="40" rx="9" fill="#241b63"/><circle cx="260" cy="268" r="9" fill="#fbbf24"/>
<g font-family="Arial" font-weight="800"><rect x="92" y="92" width="86" height="62" rx="12" fill="url(#g2)" transform="rotate(-10 135 123)"/><text x="135" y="132" text-anchor="middle" font-size="20" fill="#dc2626" transform="rotate(-10 135 123)">PDF</text>
<rect x="345" y="80" width="86" height="62" rx="12" fill="url(#g2)" transform="rotate(9 388 111)"/><text x="388" y="120" text-anchor="middle" font-size="19" fill="#059669" transform="rotate(9 388 111)">IMG</text>
<rect x="360" y="205" width="78" height="56" rx="12" fill="url(#g2)" transform="rotate(7 399 233)"/><text x="399" y="242" text-anchor="middle" font-size="19" fill="#5b4bdb" transform="rotate(7 399 233)">QR</text>
<rect x="84" y="212" width="78" height="56" rx="12" fill="url(#g2)" transform="rotate(-8 123 240)"/><text x="123" y="249" text-anchor="middle" font-size="19" fill="#be185d" transform="rotate(-8 123 240)">TXT</text></g>
<g fill="#fbbf24"><path d="M260 38l6 14 14 2-10 10 3 14-13-7-13 7 3-14-10-10 14-2z"/><circle cx="118" cy="60" r="6"/><circle cx="420" cy="52" r="5"/><circle cx="462" cy="150" r="7"/></g></svg>'''
def hub():
    cats=["All Tools"]+sorted(set(t[2] for t in TOOLS))
    catbtns="".join(f'<button class="catbtn{" on" if i==0 else ""}" data-cat="{c}">{c}</button>' for i,c in enumerate(cats))
    cards="".join(card(t) for t in TOOLS)
    anchors="".join(f'<span id="{c.lower().replace(" ","-")}"></span>' for c in cats[1:])
    return head("ToolNest: Free Online Tools, PDF, Image, Text and More",
      "Free online tools: merge and split PDF, compress and resize images, QR code generator, word counter, password generator and more. No sign-up, files never uploaded.","/")+header()+f'''
<section class="hero"><div class="wrap hero-grid"><div>
<h1>Free online tools for everyday tasks</h1>
<p>Merge PDFs, compress images, generate QR codes, count words and more. Everything runs in your browser, so your files are never uploaded.</p>
<div class="searchbar"><input id="search" type="text" placeholder="Search {len(TOOLS)} tools, e.g. pdf merge"><button class="btn" id="searchBtn">Search</button></div>
<div class="pills"><span class="pill">{len(TOOLS)} free tools</span><span class="pill">No sign-up</span><span class="pill">Files never uploaded</span><span class="pill">Works on mobile</span></div>
</div>{HERO_ART}</div></section>
<main><div class="wrap">{anchors}
<div class="cats">{catbtns}</div>
<div class="grid" id="grid">{cards}</div>
<div class="result" id="none" style="display:none">No tools match your search. Try another word.</div>
<h2>Why ToolNest?</h2>
<div class="summary"><b>Summary:</b> ToolNest is a free toolbox of {len(TOOLS)} everyday utilities, from PDF and image tools to calculators and generators, that run entirely in your browser.</div>
<div class="takeaways"><h2>Key Takeaways</h2><ul><li>Private by design: files are processed on your device, never uploaded</li><li>Free with no sign-up, watermarks or limits</li><li>Fast on phone and computer, with dark mode</li></ul></div>
</div></main>
<script>
var cards=[].slice.call(document.querySelectorAll('.card'));var activeCat='All Tools';
function apply(){{var q=document.getElementById('search').value.toLowerCase().trim();var shown=0;
cards.forEach(function(c){{var ok=(activeCat==='All Tools'||c.dataset.cat===activeCat)&&(!q||c.dataset.name.indexOf(q)>-1);c.style.display=ok?'':'none';if(ok)shown++;}});
document.getElementById('none').style.display=shown?'none':'block';}}
document.getElementById('search').oninput=apply;document.getElementById('searchBtn').onclick=apply;
document.querySelectorAll('.catbtn').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.catbtn').forEach(function(x){{x.classList.remove('on')}});b.classList.add('on');activeCat=b.dataset.cat;apply();}}}});
</script>'''+footer()
(ROOT/"index.html").write_text(hub())
for t in TOOLS:(ROOT/f"{t[0]}.html").write_text(tool_page(t))
urls=[DOMAIN+"/"]+[f"{DOMAIN}/{t[0]}.html" for t in TOOLS]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in urls)+"</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
(ROOT/"render.yaml").write_text("services:\n  - type: web\n    name: toolnest\n    runtime: static\n    buildCommand: \"\"\n    staticPublishPath: .\n")
(ROOT/"logo.svg").write_text(LOGO)
print("built",len(TOOLS),"tools")
