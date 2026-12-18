#!/usr/bin/env python3
import pathlib, json, html, re
ROOT=pathlib.Path(__file__).parent
DOMAIN="https://muddasir0994.github.io/toolnest"
def logo():
    _uid[0]+=1; u=str(_uid[0])
    return LOGO.replace('lg1','lg1'+u).replace('lg2','lg2'+u)
LOGO='<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b1d8f"/><stop offset="1" stop-color="#7c3aed"/></linearGradient><linearGradient id="lg2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fcd34d"/><stop offset="1" stop-color="#f59e0b"/></linearGradient></defs><rect x="3" y="3" width="58" height="58" rx="16" fill="url(#lg1)" stroke="#f59e0b" stroke-width="2.5"/><ellipse cx="32" cy="27" rx="10.5" ry="13" fill="url(#lg2)"/><path d="M25 22c2-3 5-4.5 8-4" stroke="#fff7e0" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M13 38c5 8 12 12 19 12s14-4 19-12" stroke="#fbbf24" stroke-width="4.5" fill="none" stroke-linecap="round"/><path d="M17 44c4.5 5 9.5 7.5 15 7.5S42.5 49 47 44" stroke="#d97706" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M44 15c4-3.5 8-4 11-3-1 3.5-3.5 7-8 8.5z" fill="#34d399"/></svg>'
ICONS={
"pdf":'<svg viewBox="0 0 64 64"><rect x="14" y="6" width="36" height="52" rx="5" fill="#fff"/><path d="M38 6l12 12H38z" fill="#fecaca"/><text x="32" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#dc2626" font-family="Arial">PDF</text></svg>',
"image":'<svg viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="44" rx="6" fill="#fff"/><circle cx="20" cy="22" r="5" fill="#f59e0b"/><path d="M6 48 L24 30 L36 42 L44 34 L58 48 L58 54 L6 54Z" fill="#10b981"/></svg>',
"text":'<svg viewBox="0 0 64 64"><rect x="10" y="6" width="44" height="52" rx="5" fill="#fff"/><path d="M18 20h28M18 30h28M18 40h18" stroke="#5b4bdb" stroke-width="4" stroke-linecap="round"/></svg>',
"code":'<svg viewBox="0 0 64 64"><path d="M22 18 L8 32 L22 46 M42 18 L56 32 L42 46" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 12 L28 52" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/></svg>',
"calc":'<svg viewBox="0 0 64 64"><rect x="14" y="6" width="36" height="52" rx="6" fill="#fff"/><rect x="20" y="12" width="24" height="10" rx="2" fill="#c7d2fe"/><g fill="#5b4bdb"><circle cx="23" cy="32" r="3"/><circle cx="32" cy="32" r="3"/><circle cx="41" cy="32" r="3"/><circle cx="23" cy="42" r="3"/><circle cx="32" cy="42" r="3"/><circle cx="41" cy="42" r="3" fill="#f59e0b"/></g></svg>',
"qr":'<svg viewBox="0 0 64 64"><rect x="8" y="8" width="48" height="48" rx="6" fill="#fff"/><g fill="#17182b"><rect x="14" y="14" width="12" height="12"/><rect x="38" y="14" width="12" height="12"/><rect x="14" y="38" width="12" height="12"/><rect x="34" y="34" width="6" height="6"/><rect x="44" y="40" width="6" height="6"/><rect x="36" y="46" width="6" height="6"/></g><g fill="#fff"><rect x="18" y="18" width="4" height="4"/><rect x="42" y="18" width="4" height="4"/><rect x="18" y="42" width="4" height="4"/></g></svg>',
"lock":'<svg viewBox="0 0 64 64"><rect x="12" y="28" width="40" height="30" rx="6" fill="#f59e0b"/><path d="M20 28v-8a12 12 0 0 1 24 0v8" stroke="#fff" stroke-width="6" fill="none"/><circle cx="32" cy="42" r="5" fill="#241b63"/></svg>',
"mail":'<svg viewBox="0 0 64 64"><rect x="6" y="14" width="52" height="38" rx="7" fill="#fff"/><path d="M8 18l24 19 24-19" stroke="#be185d" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="50" cy="14" r="9" fill="#f59e0b"/><text x="50" y="19" text-anchor="middle" font-size="12" font-weight="900" fill="#fff" font-family="Arial">1</text></svg>',
"color":'<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24" fill="#fff"/><circle cx="24" cy="24" r="7" fill="#ef4444"/><circle cx="42" cy="26" r="7" fill="#f59e0b"/><circle cx="30" cy="42" r="7" fill="#10b981"/><circle cx="44" cy="42" r="5" fill="#5b4bdb"/></svg>',
"utility":'<svg viewBox="0 0 64 64"><path d="M42 8a13 13 0 0 0-12 18L12 44a7 7 0 1 0 10 10l18-18a13 13 0 0 0 18-12l-10 10-9-3-3-9z" fill="#fff"/><circle cx="17" cy="49" r="3.4" fill="#0f766e"/></svg>'}
GRAD={"PDF Tools":"linear-gradient(135deg,#dc2626,#f97316)","Image Tools":"linear-gradient(135deg,#059669,#10b981)","Text Tools":"linear-gradient(135deg,#5b4bdb,#8b5cf6)","Developer Tools":"linear-gradient(135deg,#0f766e,#06b6d4)","Calculators":"linear-gradient(135deg,#b45309,#f59e0b)","Generators":"linear-gradient(135deg,#4338ca,#7c3aed)","Utility Tools":"linear-gradient(135deg,#0f766e,#14b8a6)"}

_uid=[0]
def _art(gid,c1,c2,inner):
    _uid[0]+=1; gid=gid+str(_uid[0])
    return (f'<svg class="cat-art" viewBox="0 0 320 160" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
    f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
    f'<rect width="320" height="160" fill="url(#{gid})"/>'
    '<circle cx="292" cy="8" r="64" fill="rgba(255,255,255,.14)"/><circle cx="18" cy="152" r="52" fill="rgba(255,255,255,.12)"/>'
    '<g fill="rgba(255,255,255,.35)"><circle cx="38" cy="30" r="3"/><circle cx="66" cy="18" r="2.2"/><circle cx="272" cy="132" r="3"/><circle cx="300" cy="104" r="2.2"/></g>'
    + inner + '</svg>')
def _cat_art():
    return {
"PDF Tools":_art("ga-pdf","#b91c1c","#f97316",
 '<g transform="rotate(-9 118 82)"><rect x="76" y="26" width="84" height="112" rx="9" fill="rgba(255,255,255,.55)"/></g>'
 '<g transform="rotate(7 196 82)"><rect x="154" y="26" width="84" height="112" rx="9" fill="rgba(255,255,255,.75)"/></g>'
 '<rect x="118" y="20" width="86" height="116" rx="9" fill="#fff"/><path d="M182 20l22 22h-22z" fill="#fecaca"/>'
 '<text x="161" y="82" text-anchor="middle" font-family="Arial" font-weight="900" font-size="25" fill="#dc2626">PDF</text>'
 '<path d="M134 98h54M134 110h40" stroke="#fca5a5" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="238" cy="118" r="21" fill="#059669" stroke="#fff" stroke-width="4"/><path d="M228 118l7 7 13-14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
"Image Tools":_art("ga-img","#047857","#10b981",
 '<rect x="58" y="24" width="168" height="112" rx="12" fill="#fff"/>'
 '<rect x="68" y="34" width="148" height="92" rx="8" fill="#bae6fd"/>'
 '<circle cx="100" cy="60" r="13" fill="#fbbf24"/>'
 '<path d="M68 126 L118 76 L152 106 L176 84 L216 126Z" fill="#059669"/><path d="M68 126 L104 92 L134 126Z" fill="#047857"/>'
 '<g stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M246 44h44M246 78h44M246 112h44"/></g>'
 '<g fill="#fff"><circle cx="262" cy="44" r="8"/><circle cx="280" cy="78" r="8"/><circle cx="256" cy="112" r="8"/></g>'
 '<g fill="#047857"><circle cx="262" cy="44" r="3.5"/><circle cx="280" cy="78" r="3.5"/><circle cx="256" cy="112" r="3.5"/></g>'),
"Text Tools":_art("ga-txt","#5b21b6","#8b5cf6",
 '<rect x="84" y="16" width="128" height="128" rx="10" fill="#fff"/>'
 '<text x="112" y="66" font-family="Georgia,serif" font-weight="700" font-size="42" fill="#5b21b6">Aa</text>'
 '<path d="M102 88h92M102 104h92M102 120h58" stroke="#c4b5fd" stroke-width="6" stroke-linecap="round"/>'
 '<g transform="rotate(38 244 104)"><rect x="234" y="52" width="17" height="72" rx="4" fill="#f59e0b"/><path d="M234 124h17l-8.5 20z" fill="#fde68a"/><path d="M239 137h7l-3.5 7z" fill="#1b1533"/><rect x="234" y="52" width="17" height="12" fill="#fb7185"/></g>'
 '<path d="M52 44v52M42 44h20M42 96h20" stroke="rgba(255,255,255,.85)" stroke-width="5" stroke-linecap="round"/>'),
"Developer Tools":_art("ga-dev","#0f766e","#0891b2",
 '<rect x="56" y="22" width="208" height="116" rx="13" fill="#0b2530"/>'
 '<path d="M56 35a13 13 0 0 1 13-13h182a13 13 0 0 1 13 13v13H56z" fill="rgba(255,255,255,.14)"/>'
 '<g><circle cx="76" cy="35" r="5.5" fill="#f87171"/><circle cx="94" cy="35" r="5.5" fill="#fbbf24"/><circle cx="112" cy="35" r="5.5" fill="#34d399"/></g>'
 '<path d="M96 66 L76 84 L96 102 M224 66 L244 84 L224 102" stroke="#67e8f9" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M122 70h52M122 86h76M122 102h38" stroke="#a5f3fc" stroke-width="6" stroke-linecap="round" opacity=".85"/>'
 '<path d="M188 62l-14 48" stroke="#f59e0b" stroke-width="6" stroke-linecap="round"/>'),
"Calculators":_art("ga-cal","#b45309","#f59e0b",
 '<rect x="104" y="14" width="104" height="132" rx="13" fill="#fff"/>'
 '<rect x="118" y="28" width="76" height="30" rx="7" fill="#fef3c7"/>'
 '<text x="186" y="51" text-anchor="end" font-family="Arial" font-weight="900" font-size="19" fill="#b45309">42%</text>'
 '<g fill="#fde68a"><circle cx="130" cy="78" r="9"/><circle cx="156" cy="78" r="9"/><circle cx="182" cy="78" r="9"/>'
 '<circle cx="130" cy="104" r="9"/><circle cx="156" cy="104" r="9"/></g>'
 '<circle cx="182" cy="104" r="9" fill="#f59e0b"/><rect x="121" y="122" width="70" height="14" rx="7" fill="#b45309"/>'
 '<circle cx="248" cy="52" r="27" fill="rgba(255,255,255,.92)"/><path d="M248 52 L248 25 A27 27 0 0 1 272 66Z" fill="#f97316"/>'
 '<text x="66" y="122" font-family="Arial" font-weight="900" font-size="34" fill="rgba(255,255,255,.9)">%</text>'),
"Generators":_art("ga-gen","#3730a3","#7c3aed",
 '<rect x="66" y="28" width="104" height="104" rx="13" fill="#fff"/>'
 '<g fill="#312e81"><rect x="80" y="42" width="30" height="30" rx="5"/><rect x="126" y="42" width="30" height="30" rx="5"/><rect x="80" y="88" width="30" height="30" rx="5"/>'
 '<rect x="122" y="84" width="13" height="13"/><rect x="143" y="97" width="13" height="13"/><rect x="124" y="109" width="11" height="11"/></g>'
 '<g fill="#fff"><rect x="89" y="51" width="12" height="12"/><rect x="135" y="51" width="12" height="12"/><rect x="89" y="97" width="12" height="12"/></g>'
 '<circle cx="228" cy="66" r="24" fill="none" stroke="#fde68a" stroke-width="11"/><path d="M244 84l34 34M264 104l14-14M276 116l12-12" stroke="#fde68a" stroke-width="11" stroke-linecap="round"/>'
 '<g fill="#fde68a"><path d="M216 22l3.5 9 9 3.5-9 3.5-3.5 9-3.5-9-9-3.5 9-3.5z"/><path d="M282 132l2.6 6.6 6.6 2.6-6.6 2.6-2.6 6.6-2.6-6.6-6.6-2.6 6.6-2.6z"/><circle cx="46" cy="40" r="4"/></g>'),
"Utility Tools":_art("ga-util","#0f766e","#14b8a6",
 '<rect x="56" y="34" width="150" height="92" rx="13" fill="#fff"/>'
 '<path d="M62 46l69 52 69-52" stroke="#0f766e" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<circle cx="232" cy="52" r="25" fill="#f59e0b" stroke="#fff" stroke-width="5"/>'
 '<text x="232" y="62" text-anchor="middle" font-family="Arial" font-weight="900" font-size="26" fill="#fff">1</text>'
 '<rect x="216" y="92" width="52" height="52" rx="13" fill="rgba(255,255,255,.92)"/>'
 '<circle cx="232" cy="108" r="8" fill="#ef4444"/><circle cx="252" cy="108" r="8" fill="#f59e0b"/><circle cx="242" cy="128" r="8" fill="#5b4bdb"/>'),
    }
# slug,title,cat,icon,desc,summary,takeaways,ui,js,faqs
TOOLS=[]
def T(*a): TOOLS.append(a)
T("pdf-merge","PDF Merge","PDF Tools","pdf","Combine multiple PDF files into one document in seconds.",
"Merge PDF files online for free: add two or more PDFs, arrange them in order, and download one combined document. Files are processed in your browser and never uploaded.",
["Free and unlimited, no sign-up","Files never leave your device","Keep the order you choose"],
'<div class="drop" id="drop"><b>Drop PDF files here or click to choose</b><small>Select 2 or more PDF files</small></div><input type="file" id="files" accept="application/pdf" multiple hidden><div class="result" id="list"></div><div class="row"><button class="btn" id="go">Merge PDFs</button></div>',
"""var chosen=[];var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};inp.onchange=function(){chosen=chosen.concat([].slice.call(inp.files));show()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');chosen=chosen.concat([].slice.call(e.dataTransfer.files).filter(function(f){return f.type==='application/pdf'}));show()};
function show(){var total=chosen.reduce(function(a,f){return a+f.size},0);
document.getElementById('list').innerHTML=chosen.length?'<b>'+chosen.length+' files, '+fmtBytes(total)+' total</b>'+chosen.map(function(f,i){return '<div class="filechip"><span><b>'+(i+1)+'. '+f.name+'</b><small>'+fmtBytes(f.size)+'</small></span><button class="movebtn" data-m="-1" data-i="'+i+'">↑</button><button class="movebtn" data-m="1" data-i="'+i+'">↓</button><button class="chipbtn" data-i="'+i+'">Remove</button></div>'}).join(''):'';
document.querySelectorAll('#list .chipbtn').forEach(function(b){b.onclick=function(){chosen.splice(+b.dataset.i,1);show();}});
document.querySelectorAll('#list .movebtn').forEach(function(b){b.onclick=function(){var i=+b.dataset.i,j=i+ +b.dataset.m;if(j<0||j>=chosen.length)return;var t=chosen[i];chosen[i]=chosen[j];chosen[j]=t;show();}});}
document.getElementById('go').onclick=async function(){if(chosen.length<2){toast('Choose at least 2 PDF files');return;}
try{var out=await PDFLib.PDFDocument.create();var done=0;for(var f of chosen){tnProgress(document.getElementById('list'),done/chosen.length*100,'Merging '+f.name+'...');var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());var pages=await out.copyPages(doc,doc.getPageIndices());pages.forEach(function(p){out.addPage(p)});done++;}
var bytes=await out.save();downloadBlob(new Blob([bytes],{type:'application/pdf'}),'merged.pdf');}catch(e){toast('Could not merge: '+e.message)}};""",
[("Is PDF Merge free?","Yes, completely free with no sign-up and no page limit."),("Are my files uploaded?","No. Merging happens in your browser, so your documents never leave your device."),("Can I change the order?","Files are merged in the order you select them. Re-select in a different order to change it.")])
T("pdf-split","PDF Split","PDF Tools","pdf","Extract a page range from a PDF into a new file.",
"Split a PDF online for free: choose a PDF, enter the pages you want (for example 1-3 or 2,5,7), and download them as a new PDF. Processing happens in your browser.",
["Extract any pages or ranges","No upload, fully private","Free with no limits"],
'<div class="drop" id="drop"><b>Drop a PDF here or click to choose</b><small>One PDF file</small></div><input type="file" id="files" accept="application/pdf" hidden><div class="result" id="info"></div><label class="f">Pages to extract (e.g. 1-3,5)</label><input type="text" id="pages" placeholder="1-3"><div class="row"><button class="btn" id="go">Extract Pages</button></div>',
"""var file=null,total=0;var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};inp.onchange=async function(){file=inp.files[0];if(!file)return;var d=await PDFLib.PDFDocument.load(await file.arrayBuffer());total=d.getPageCount();document.getElementById('info').textContent=file.name+': '+total+' pages';};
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
var url=c.toDataURL('image/png');var d=document.createElement('div');d.innerHTML='<p><b>Page '+i+'</b></p><img src="'+url+'" style="max-width:100%;border-radius:10px" alt="PDF page preview"><div class="row"><a class="btn" download="page-'+i+'.png" href="'+url+'">Download PNG</a></div>';out.appendChild(d);}};""",
[("What image format do I get?","PNG images at twice the page size for sharp quality."),("Are files uploaded?","No, rendering happens in your browser.")])
T("image-compressor","Image Compressor","Image Tools","image","Shrink JPG and PNG images while keeping quality.",
"Compress images online for free: reduce JPG or PNG file size with a quality slider and download the smaller file. Images are processed in your browser and never uploaded.",
["Adjustable quality slider","See size saved instantly","Private, no upload"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>JPG, PNG or WebP</small></div><input type="file" id="files" accept="image/*" hidden><label class="f">Quality: <span id="qv">75</span>%</label><input type="range" id="q" min="10" max="100" value="75"><div class="result" id="out"></div><div class="row"><button class="btn" id="go">Compress Image</button></div>',
"""var file=null;var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};
inp.onchange=function(){file=inp.files[0];if(file)document.getElementById('out').innerHTML='<b>'+file.name+'</b>: '+fmtBytes(file.size)+'<br><img class="preview-img" src="'+URL.createObjectURL(file)+'" alt="Original image preview">';};
document.getElementById('q').oninput=function(){document.getElementById('qv').textContent=this.value};
document.getElementById('go').onclick=function(){if(!file){toast('Choose an image first');return;}var img=new Image();img.onload=function(){var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;c.getContext('2d').drawImage(img,0,0);
c.toBlob(function(b){document.getElementById('out').innerHTML='Original: '+fmtBytes(file.size)+'<br>Compressed: <b>'+fmtBytes(b.size)+'</b> ('+Math.max(0,Math.round((1-b.size/file.size)*100))+'% smaller)<br><img class="preview-img" src="'+URL.createObjectURL(b)+'" alt="Compressed image preview">';downloadBlob(b,'compressed.jpg');},'image/jpeg',document.getElementById('q').value/100);};img.src=URL.createObjectURL(file);};""",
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
'<label class="f">Your text</label><textarea id="t" placeholder="Type or paste your text here..."></textarea><div class="row"><button class="btn ghost" id="sample">Try Sample</button><button class="btn ghost" id="clear">Clear</button><button class="btn ghost" id="copy">Copy Text</button></div><div class="stats" id="s"></div>',
"""var t=document.getElementById('t');function upd(){var v=t.value;var words=(v.trim().match(/\\S+/g)||[]).length;var chars=v.length;var noSpace=v.replace(/\\s/g,'').length;var sent=(v.match(/[.!?]+/g)||[]).length;var mins=words/200;
document.getElementById('s').innerHTML=[['Words',words],['Characters',chars],['Without spaces',noSpace],['Sentences',sent],['Reading time',mins<1?Math.ceil(mins*60)+' sec':mins.toFixed(1)+' min']].map(function(x){return '<div class="stat"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>'}).join('');}
t.oninput=upd;upd();
document.getElementById('sample').onclick=function(){t.value='ToolNest gives you free online tools that run in your browser. Your files are never uploaded, so your documents stay private.';upd();};
document.getElementById('clear').onclick=function(){t.value='';upd();t.focus();};
document.getElementById('copy').onclick=function(){copyText(t.value)};""",
[("How is reading time calculated?","At an average reading speed of 200 words per minute.")])
T("online-notepad","Online Notepad","Utility Tools","text","A simple notepad that auto-saves in your browser.",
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
T("markdown-to-html","Markdown to HTML","Text Tools","code","Convert Markdown into clean HTML with live preview.",
"Convert Markdown to HTML online for free with a live preview. Paste Markdown, see how it renders, and copy the HTML code.",
["Live preview","Copy-ready HTML","Headings, lists, links, code"],
'<label class="f">Markdown</label><textarea id="t" placeholder="# Hello&#10;&#10;This is **bold** text."></textarea><div class="row"><button class="btn" id="copy">Copy HTML</button></div><label class="f">Preview</label><div class="result" id="prev"></div><label class="f">HTML code</label><textarea id="o" readonly></textarea>',
"""var t=document.getElementById('t');function upd(){var h=marked.parse(t.value||'');document.getElementById('prev').innerHTML=h;document.getElementById('o').value=h;}
t.oninput=upd;t.value='# Hello\\n\\nThis is **bold** and this is a [link](https://example.com).\\n\\n- One\\n- Two';upd();
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Which Markdown flavor?","Standard Markdown including headings, lists, links, images and code blocks.")])
T("qr-code-generator","QR Code Generator","Generators","qr","Create a QR code for a link, Wi-Fi, WhatsApp, email or text and download it crisp.",
"Generate QR codes online for free for links, Wi-Fi, WhatsApp chats, email, SMS and contact cards. Download a crisp high-resolution PNG up to 2048 px or a vector SVG. Codes are created in your browser and never expire.",
["URL, Wi-Fi, WhatsApp, email, SMS, vCard","Crisp PNG up to 2048 px and vector SVG","Logo, frame text and quiet-zone margin"],
'''<label class="f">QR type</label><select id="qtype"><option value="url">Link / URL</option><option value="text">Plain text</option><option value="wifi">Wi-Fi network</option><option value="whatsapp">WhatsApp chat</option><option value="email">Email</option><option value="sms">SMS</option><option value="vcard">Contact card (vCard)</option><option value="geo">Location</option></select>
<div id="qfields"></div>
<div class="cols"><div><label class="f">Code color</label><input type="color" id="fg" value="#17182b" style="height:50px"></div>
<div><label class="f">Background</label><input type="color" id="bg" value="#ffffff" style="height:50px"></div>
<div><label class="f">PNG size</label><select id="sz"><option value="256">256 px</option><option value="512" selected>512 px</option><option value="1024">1024 px</option><option value="2048">2048 px print</option></select></div>
<div><label class="f">Error correction</label><select id="ec"><option value="L">L low, smallest code</option><option value="M" selected>M medium</option><option value="Q">Q high</option><option value="H">H highest, best with logo</option></select></div>
<div><label class="f">Quiet-zone margin (modules)</label><input type="number" id="margin" value="4" min="0" max="12"></div>
<div><label class="f">Frame text below (optional)</label><input type="text" id="frame" placeholder="Scan me"></div></div>
<label class="f">Center logo (optional, PNG/JPG)</label><input type="file" id="logo" accept="image/*">
<div class="result qr-warn" id="warn" aria-live="polite"></div>
<div class="row"><button class="btn" id="go">Generate QR Code</button><button class="btn ghost" id="dl">Download PNG</button><button class="btn ghost" id="dlsvg">Download SVG</button><button class="btn ghost" id="copyimg">Copy Image</button></div>
<div class="result" id="out" style="text-align:center"></div>''',
"""var FIELDS={
url:[['url','Link','https://example.com']],
text:[['text','Text','Hello from ToolNest']],
wifi:[['ssid','Wi-Fi name (SSID)','MyNetwork'],['pass','Password',''],['enc','Security: WPA, WEP or nopass','WPA']],
whatsapp:[['phone','WhatsApp number with country code','923001234567'],['msg','Prefilled message','Assalam o Alaikum']],
email:[['to','Email address','hello@example.com'],['subject','Subject',''],['body','Message','']],
sms:[['phone','Phone number','+923001234567'],['msg','Message','']],
vcard:[['name','Full name',''],['phone','Phone',''],['email','Email',''],['org','Organization',''],['url','Website','']],
geo:[['lat','Latitude','31.5204'],['lng','Longitude','74.3587']]};
var logoImg=null,lastQR=null,lastPayload='';
function renderFields(){var type=document.getElementById('qtype').value;
document.getElementById('qfields').innerHTML=FIELDS[type].map(function(f){
return '<label class="f">'+f[1]+'</label><input type="text" id="qf-'+f[0]+'" placeholder="'+f[2]+'">';}).join('');
document.querySelectorAll('#qfields input').forEach(function(n){n.oninput=gen;});}
function fv(id){var n=document.getElementById('qf-'+id);return n?n.value.trim():'';}
function escQR(s){return s.replace(/([\\;,:"])/g,'\\$1');}
function payload(){var type=document.getElementById('qtype').value;
if(type==='url'){var u=fv('url');return u&&!/^https?:\\/\\//i.test(u)&&u.indexOf('.')>-1?'https://'+u:u;}
if(type==='text')return fv('text');
if(type==='wifi')return 'WIFI:T:'+(fv('enc')||'WPA')+';S:'+escQR(fv('ssid'))+';P:'+escQR(fv('pass'))+';;';
if(type==='whatsapp'){var p=fv('phone').replace(/[^0-9]/g,'');
return 'https://wa.me/'+p+(fv('msg')?'?text='+encodeURIComponent(fv('msg')):'');}
if(type==='email')return 'mailto:'+fv('to')+'?subject='+encodeURIComponent(fv('subject'))+'&body='+encodeURIComponent(fv('body'));
if(type==='sms')return 'SMSTO:'+fv('phone')+':'+fv('msg');
if(type==='geo')return 'geo:'+fv('lat')+','+fv('lng');
if(type==='vcard')return 'BEGIN:VCARD\\nVERSION:3.0\\nFN:'+fv('name')+'\\nTEL:'+fv('phone')+'\\nEMAIL:'+fv('email')+'\\nORG:'+fv('org')+'\\nURL:'+fv('url')+'\\nEND:VCARD';
return '';}
function lum(hex){var c=[1,3,5].map(function(i){var v=parseInt(hex.slice(i,i+2),16)/255;
return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);});
return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2];}
function contrast(a,b){var x=lum(a),y=lum(b);
return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05);}
function gen(){var out=document.getElementById('out'),warn=document.getElementById('warn');
var text=payload();lastPayload=text;
if(!text){out.innerHTML='<p class="muted">Fill the fields above to generate your QR code.</p>';warn.innerHTML='';lastQR=null;return;}
var fg=document.getElementById('fg').value,bg=document.getElementById('bg').value;
var ec=document.getElementById('ec').value,notes=[];
var ratio=contrast(fg,bg);
if(ratio<3)notes.push('⚠ Low contrast ('+ratio.toFixed(1)+':1). Many scanners will fail. Use a dark code on a light background.');
else if(lum(fg)>lum(bg))notes.push('⚠ Code is lighter than the background. Some scanners cannot read inverted QR codes.');
if(logoImg&&ec!=='H'){ec='H';notes.push('Error correction raised to H automatically because a logo covers the center.');}
var margin=Math.max(0,Math.min(12,+document.getElementById('margin').value||0));
if(margin<2)notes.push('⚠ Margin under 2 modules can make scanning unreliable. 4 is standard.');
warn.innerHTML=notes.length?'<div class="issue">'+notes.join('<br>')+'</div>':'';
try{
if(typeof qrcode==='undefined')throw new Error('QR library still loading. Wait a moment and press Generate.');
if(qrcode.stringToBytesFuncs&&qrcode.stringToBytesFuncs['UTF-8'])
qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];
var qr=qrcode(0,ec);qr.addData(text,'Byte');qr.make();lastQR=qr;
var count=qr.getModuleCount(),size=+document.getElementById('sz').value;
var scale=Math.max(1,Math.floor(size/(count+margin*2)));
var dim=scale*(count+margin*2);
var frame=document.getElementById('frame').value.trim();
var frameH=frame?Math.round(dim*0.16):0;
var c=document.createElement('canvas');c.width=dim;c.height=dim+frameH;c.className='qr-crisp';
var ctx=c.getContext('2d');ctx.fillStyle=bg;ctx.fillRect(0,0,c.width,c.height);
ctx.fillStyle=fg;
for(var r=0;r<count;r++)for(var col=0;col<count;col++)
if(qr.isDark(r,col))ctx.fillRect((col+margin)*scale,(r+margin)*scale,scale,scale);
if(logoImg){var ls=dim*0.22,x=(dim-ls)/2,y=(dim-ls)/2,pad=ls*0.12;
ctx.fillStyle=bg;ctx.beginPath();
if(ctx.roundRect)ctx.roundRect(x-pad,y-pad,ls+pad*2,ls+pad*2,ls*0.18);else ctx.rect(x-pad,y-pad,ls+pad*2,ls+pad*2);
ctx.fill();ctx.drawImage(logoImg,x,y,ls,ls);}
if(frame){ctx.fillStyle=fg;ctx.font='700 '+Math.round(frameH*0.52)+'px Arial';
ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(frame,dim/2,dim+frameH/2);}
out.innerHTML='';out.appendChild(c);
out.insertAdjacentHTML('beforeend','<p class="muted">'+count+'×'+count+' modules · PNG '+dim+'×'+(dim+frameH)+' px · error correction '+ec+' · contrast '+ratio.toFixed(1)+':1</p>');
}catch(e){
lastQR=null;
var bytes=new Blob([text]).size;
out.innerHTML='<div class="errbox">Could not create this QR code: '+((e&&e.message)||e)+
'. Your content is '+bytes+' bytes. Shorten the text, or lower error correction to L for more capacity.</div>';}}
document.getElementById('qtype').onchange=function(){renderFields();gen();};
['fg','bg','sz','ec','margin','frame'].forEach(function(id){
document.getElementById(id).oninput=gen;document.getElementById(id).onchange=gen;});
document.getElementById('logo').onchange=function(){var f=this.files[0];
if(!f){logoImg=null;gen();return;}
var img=new Image();img.onload=function(){logoImg=img;gen();};
img.onerror=function(){toast('Could not read that logo image');};
img.src=URL.createObjectURL(f);};
document.getElementById('go').onclick=gen;
document.getElementById('dl').onclick=function(){var c=document.querySelector('#out canvas');
if(!c){toast('Generate a QR code first');return;}
c.toBlob(function(b){downloadBlob(b,'qr-code.png');},'image/png');};
document.getElementById('copyimg').onclick=async function(){var c=document.querySelector('#out canvas');
if(!c){toast('Generate a QR code first');return;}
try{var blob=await new Promise(function(r){c.toBlob(r,'image/png');});
await navigator.clipboard.write([new ClipboardItem({'image/png':blob})]);
toast('QR image copied ✓');}catch(e){toast('Copy image not supported here, use Download PNG');}};
document.getElementById('dlsvg').onclick=function(){
if(!lastQR){toast('Generate a QR code first');return;}
var fg=document.getElementById('fg').value,bg=document.getElementById('bg').value;
var margin=Math.max(0,Math.min(12,+document.getElementById('margin').value||0));
var count=lastQR.getModuleCount(),dim=count+margin*2;
var frame=document.getElementById('frame').value.trim();
var frameH=frame?Math.round(dim*0.16):0;
var path='';
for(var r=0;r<count;r++)for(var col=0;col<count;col++)
if(lastQR.isDark(r,col))path+='M'+(col+margin)+' '+(r+margin)+'h1v1h-1z';
var svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+dim+' '+(dim+frameH)+'">'+
'<rect width="'+dim+'" height="'+(dim+frameH)+'" fill="'+bg+'"/>'+
'<path d="'+path+'" fill="'+fg+'"/>'+
(frame?'<text x="'+(dim/2)+'" y="'+(dim+frameH*0.68)+'" font-family="Arial" font-weight="700" font-size="'+(frameH*0.52)+'" fill="'+fg+'" text-anchor="middle">'+frame.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</text>':'')+
'</svg>';
downloadBlob(new Blob([svg],{type:'image/svg+xml'}),'qr-code.svg');};
renderFields();
var first=document.getElementById('qf-url');if(first)first.value='https://example.com';
gen();""",
[("Do these QR codes expire?","No. The data is inside the code itself, so it works forever."),("Can I use it commercially?","Yes, the QR codes you create are yours to use anywhere."),("Why will my QR code not scan?","Use a dark code on a light background, keep the 4-module quiet-zone margin, and avoid very long text which makes modules tiny. This tool warns you about low contrast."),("PNG or SVG?","PNG up to 2048 px suits print. SVG is vector and stays perfectly sharp at any size.")])
T("password-generator","Password Generator","Generators","lock","Create strong, random passwords with one click.",
"Generate strong random passwords online for free using your browser secure random generator. Choose length and character types. Passwords are never sent anywhere.",
["Cryptographically secure random","Length 8 to 64","Never leaves your device"],
'<label class="f">Length: <span id="lv">16</span></label><input type="range" id="len" min="8" max="64" value="16"><div class="checks"><label><input type="checkbox" id="up" checked> Uppercase</label><label><input type="checkbox" id="low" checked> Lowercase</label><label><input type="checkbox" id="num" checked> Numbers</label><label><input type="checkbox" id="sym" checked> Symbols</label></div><div class="result" id="out" style="font-family:monospace;font-size:20px;text-align:center;word-break:break-all"></div><div class="strength"><i id="meter"></i></div><div class="result" id="strength"></div><div class="row"><button class="btn" id="go">Generate Password</button><button class="btn ghost" id="copy">Copy</button></div>',
"""function gen(){var sets='';if(document.getElementById('up').checked)sets+='ABCDEFGHIJKLMNOPQRSTUVWXYZ';if(document.getElementById('low').checked)sets+='abcdefghijklmnopqrstuvwxyz';
if(document.getElementById('num').checked)sets+='0123456789';if(document.getElementById('sym').checked)sets+='!@#$%^&*()-_=+[]{}<>?';
if(!sets){toast('Pick at least one character type');return;}var len=+document.getElementById('len').value;var arr=new Uint32Array(len);crypto.getRandomValues(arr);
var out='';for(var i=0;i<len;i++)out+=sets[arr[i]%sets.length];document.getElementById('out').textContent=out;
var bits=Math.round(len*Math.log2(sets.length));var pct=Math.min(100,bits/1.28);
var label=bits<50?'Weak':bits<80?'Fair':bits<110?'Strong':'Excellent';
var color=bits<50?'#dc2626':bits<80?'#f59e0b':bits<110?'#10b981':'#059669';
var meter=document.getElementById('meter');meter.style.width=pct+'%';meter.style.background=color;
document.getElementById('strength').innerHTML='Strength: <b style="color:'+color+'">'+label+'</b>: about '+bits+' bits of entropy';}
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
o.innerHTML='<div class="big">BMI '+bmi.toFixed(1)+': '+cat+'</div>Healthy weight for your height: '+(18.5*h*h).toFixed(1)+' to '+(24.9*h*h).toFixed(1)+' kg';}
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
T("color-picker","Color Picker","Utility Tools","color","Pick any color and get HEX, RGB and HSL codes.",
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
# ---- v2 additions ----
T("pdf-rotate","PDF Rotate","PDF Tools","pdf","Rotate PDF pages 90, 180 or 270 degrees and download.",
"Rotate PDF pages online for free: turn all pages or only selected pages by 90, 180 or 270 degrees and download the fixed PDF. Processing happens in your browser.",
["Rotate all or selected pages","90, 180 and 270 degrees","Private, no upload"],
'<div class="drop" id="drop"><b>Drop a PDF here or click to choose</b><small>One PDF file</small></div><input type="file" id="files" accept="application/pdf" hidden><div class="result" id="info"></div><div class="cols"><div><label class="f">Rotate by</label><select id="deg"><option value="90">90 degrees clockwise</option><option value="180">180 degrees</option><option value="270">270 degrees clockwise</option></select></div><div><label class="f">Pages (blank = all, e.g. 1,3-5)</label><input type="text" id="pages" placeholder="All pages"></div></div><div class="row"><button class="btn" id="go">Rotate &amp; Download</button></div>',
"""var file=null,total=0;var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
async function pick(f){file=f;if(!file)return;var d=await PDFLib.PDFDocument.load(await file.arrayBuffer());total=d.getPageCount();document.getElementById('info').innerHTML='<b>'+file.name+'</b>: '+total+' pages, '+fmtBytes(file.size);}
inp.onchange=function(){pick(inp.files[0])};drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');pick(e.dataTransfer.files[0]);};
function parsePages(s,max){if(!s.trim())return Array.from({length:max},function(_,i){return i});var out=[];s.split(',').forEach(function(part){part=part.trim();var m=part.match(/^(\\d+)-(\\d+)$/);if(m){for(var i=+m[1];i<=+m[2];i++)if(i>=1&&i<=max)out.push(i-1);}else if(/^\\d+$/.test(part)){var n=+part;if(n>=1&&n<=max)out.push(n-1);}});return out;}
document.getElementById('go').onclick=async function(){if(!file){toast('Choose a PDF first');return;}try{var doc=await PDFLib.PDFDocument.load(await file.arrayBuffer());var deg=+document.getElementById('deg').value;var idx=parsePages(document.getElementById('pages').value,total);if(!idx.length){toast('Enter valid pages');return;}
idx.forEach(function(i){var p=doc.getPage(i);p.setRotation(PDFLib.degrees(((p.getRotation().angle+deg)%360+360)%360));});
downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'rotated.pdf');}catch(e){toast('Could not rotate: '+e.message)}};""",
[("Can I rotate only some pages?","Yes, enter page numbers like 1,3-5. Leave blank to rotate every page."),("Is my PDF uploaded?","No, rotation happens in your browser.")])
T("image-to-pdf","Image to PDF","PDF Tools","image","Turn JPG and PNG images into one PDF document.",
"Convert images to PDF online for free: add JPG or PNG images, arrange the order, choose page size, and download one PDF. Images never leave your device.",
["Multiple images, one PDF","A4 or fit-to-image pages","Private, no upload"],
'<div class="drop" id="drop"><b>Drop images here or click to choose</b><small>JPG or PNG, multiple allowed</small></div><input type="file" id="files" accept="image/jpeg,image/png" multiple hidden><div class="result" id="list"></div><label class="f">Page size</label><select id="size"><option value="fit">Fit to image</option><option value="a4">A4 page</option></select><div class="row"><button class="btn" id="go">Create PDF</button></div>',
"""var chosen=[];var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click()};drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
function add(fs){chosen=chosen.concat([].slice.call(fs).filter(function(f){return /image\\/(jpeg|png)/.test(f.type)}));show();}
inp.onchange=function(){add(inp.files)};drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');add(e.dataTransfer.files);};
function show(){document.getElementById('list').innerHTML=chosen.length?chosen.map(function(f,i){return '<div class="filechip"><img src="'+URL.createObjectURL(f)+'" alt=""><span><b>'+f.name+'</b><small>'+fmtBytes(f.size)+'</small></span><button class="chipbtn" data-i="'+i+'">Remove</button></div>'}).join(''):'';
document.querySelectorAll('.chipbtn').forEach(function(b){b.onclick=function(){chosen.splice(+b.dataset.i,1);show();}});}
document.getElementById('go').onclick=async function(){if(!chosen.length){toast('Choose at least one image');return;}try{var doc=await PDFLib.PDFDocument.create();
for(var f of chosen){var bytes=await f.arrayBuffer();var img=f.type==='image/png'?await doc.embedPng(bytes):await doc.embedJpg(bytes);
if(document.getElementById('size').value==='a4'){var page=doc.addPage([595,842]);var s=Math.min(555/img.width,802/img.height);page.drawImage(img,{x:(595-img.width*s)/2,y:(842-img.height*s)/2,width:img.width*s,height:img.height*s});}
else{var p2=doc.addPage([img.width,img.height]);p2.drawImage(img,{x:0,y:0,width:img.width,height:img.height});}}
downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'images.pdf');}catch(e){toast('Could not create PDF: '+e.message)}};""",
[("Which image formats work?","JPG and PNG. Convert other formats first with our image converter.")])
T("favicon-generator","Favicon Generator","Image Tools","image","Make website favicons in all common sizes from one image.",
"Generate favicons online for free: upload a square image or logo and download ready sizes for browsers, Apple touch icons and Android, plus the HTML code to add them.",
["16, 32, 180 and 512 px sizes","Copy-ready HTML code","Private, no upload"],
'<div class="drop" id="drop"><b>Drop a square image here or click to choose</b><small>PNG or JPG, square works best</small></div><input type="file" id="files" accept="image/*" hidden><div class="result" id="out"></div><label class="f">HTML to paste in your page head</label><textarea id="code" readonly></textarea><div class="row"><button class="btn ghost" id="copy">Copy HTML Code</button></div>',
"""var drop=document.getElementById('drop'),inp=document.getElementById('files');drop.onclick=function(){inp.click()};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over')};drop.ondragleave=function(){drop.classList.remove('over')};
function make(f){if(!f)return;var img=new Image();img.onload=function(){var sizes=[16,32,48,180,192,512];var out=document.getElementById('out');out.innerHTML='<div class="thumbgrid"></div>';var grid=out.firstChild;
sizes.forEach(function(s){var c=document.createElement('canvas');c.width=s;c.height=s;var x=c.getContext('2d');var side=Math.min(img.naturalWidth,img.naturalHeight);x.drawImage(img,(img.naturalWidth-side)/2,(img.naturalHeight-side)/2,side,side,0,0,s,s);
var url=c.toDataURL('image/png');var d=document.createElement('div');d.className='thumb';d.innerHTML='<img src="'+url+'" width="'+Math.min(s,72)+'" height="'+Math.min(s,72)+'" alt=""><b>'+s+'x'+s+'</b><a class="btn ghost" download="favicon-'+s+'.png" href="'+url+'">Download</a>';grid.appendChild(d);});
document.getElementById('code').value='<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">\\n<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">\\n<link rel="apple-touch-icon" sizes="180x180" href="/favicon-180.png">';};
img.src=URL.createObjectURL(f);}
inp.onchange=function(){make(inp.files[0])};drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');make(e.dataTransfer.files[0]);};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('code').value)};""",
[("Which sizes do I need?","16 and 32 for browser tabs, 180 for Apple devices, 192 and 512 for Android and app icons.")])
T("hash-generator","Hash Generator","Developer Tools","code","Create SHA-1, SHA-256, SHA-384 and SHA-512 hashes.",
"Generate SHA hashes online for free: type or paste text and get SHA-1, SHA-256, SHA-384 and SHA-512 digests instantly, computed in your browser.",
["Four SHA variants at once","Instant, private","One-click copy each"],
'<label class="f">Text to hash</label><textarea id="t" placeholder="Type or paste text..."></textarea><div class="row"><button class="btn" id="go">Generate Hashes</button><button class="btn ghost" id="sample">Try Sample</button></div><div class="result" id="out"></div>',
"""async function hash(algo,text){var buf=await crypto.subtle.digest(algo,new TextEncoder().encode(text));return [].slice.call(new Uint8Array(buf)).map(function(b){return b.toString(16).padStart(2,'0')}).join('');}
document.getElementById('go').onclick=async function(){var v=document.getElementById('t').value;var algos=['SHA-1','SHA-256','SHA-384','SHA-512'];var html='';
for(var a of algos){var h=await hash(a,v);html+='<div class="hashrow"><b>'+a+'</b><code>'+h+'</code><button class="btn ghost" onclick="copyText(\\''+h+'\\')">Copy</button></div>';}
document.getElementById('out').innerHTML=html;};
document.getElementById('sample').onclick=function(){document.getElementById('t').value='ToolNest';document.getElementById('go').click();};""",
[("Can a hash be reversed?","No. Hashes are one-way; the same input always gives the same hash, but you cannot get the input back.")])
T("uuid-generator","UUID Generator","Developer Tools","code","Generate random UUID v4 identifiers in bulk.",
"Generate UUID version 4 identifiers online for free, one or hundreds at a time, using your browser secure random generator. Copy or download the list.",
["Bulk generation up to 500","Secure random","Copy or download"],
'<div class="cols"><div><label class="f">How many</label><input type="number" id="n" value="5" min="1" max="500"></div><div><label class="f">Format</label><select id="fmt"><option value="lower">Lowercase</option><option value="upper">Uppercase</option><option value="nodash">Without dashes</option></select></div></div><div class="row"><button class="btn" id="go">Generate UUIDs</button><button class="btn ghost" id="copy">Copy All</button><button class="btn ghost" id="dl">Download .txt</button></div><label class="f">Result</label><textarea id="o" readonly style="font-family:monospace"></textarea>',
"""function uuid(){var b=new Uint8Array(16);crypto.getRandomValues(b);b[6]=(b[6]&15)|64;b[8]=(b[8]&63)|128;var h=[].slice.call(b).map(function(x){return x.toString(16).padStart(2,'0')}).join('');
return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20);}
document.getElementById('go').onclick=function(){var n=Math.max(1,Math.min(500,+document.getElementById('n').value||1));var fmt=document.getElementById('fmt').value;var out=[];
for(var i=0;i<n;i++){var u=uuid();if(fmt==='upper')u=u.toUpperCase();if(fmt==='nodash')u=u.replace(/-/g,'');out.push(u);}
document.getElementById('o').value=out.join('\\n');};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('dl').onclick=function(){downloadBlob(new Blob([document.getElementById('o').value],{type:'text/plain'}),'uuids.txt')};
document.getElementById('go').click();""",
[("Are these UUIDs unique?","Version 4 UUIDs are random; collisions are practically impossible.")])
T("timestamp-converter","Timestamp Converter","Developer Tools","code","Convert Unix timestamps to dates and dates to timestamps.",
"Convert Unix timestamps online for free: turn seconds or milliseconds into a readable date in your timezone and UTC, or pick a date to get its timestamp. Current time included.",
["Seconds and milliseconds","Local time and UTC","Live current timestamp"],
'<div class="result" id="now"></div><label class="f">Unix timestamp</label><input type="number" id="ts" placeholder="e.g. 1766000000"><div class="row"><button class="btn" id="go">Convert to Date</button><button class="btn ghost" id="useNow">Use Current Time</button></div><div class="result" id="out"></div><label class="f">Or pick a date and time</label><input type="datetime-local" id="dt"><div class="row"><button class="btn" id="go2">Convert to Timestamp</button></div><div class="result" id="out2"></div>',
"""function tick(){var s=Math.floor(Date.now()/1000);document.getElementById('now').innerHTML='Current Unix time: <b>'+s+'</b> seconds';}
tick();setInterval(tick,1000);
document.getElementById('useNow').onclick=function(){document.getElementById('ts').value=Math.floor(Date.now()/1000);document.getElementById('go').click();};
document.getElementById('go').onclick=function(){var v=+document.getElementById('ts').value;if(!v&&v!==0){toast('Enter a timestamp');return;}
var ms=Math.abs(v)>1e12?v:v*1000;var d=new Date(ms);
document.getElementById('out').innerHTML='<div class="big">'+d.toLocaleString()+'</div>UTC: '+d.toUTCString()+'<br>ISO: '+d.toISOString()+'<br>Milliseconds: '+ms;};
document.getElementById('go2').onclick=function(){var v=document.getElementById('dt').value;if(!v){toast('Pick a date first');return;}var d=new Date(v);
document.getElementById('out2').innerHTML='<div class="big">'+Math.floor(d.getTime()/1000)+'</div>Seconds since 1 Jan 1970 UTC. Milliseconds: '+d.getTime();};""",
[("Seconds or milliseconds?","Both work. Values longer than 12 digits are treated as milliseconds.")])
T("json-to-csv","JSON to CSV Converter","Developer Tools","code","Convert JSON arrays to CSV and CSV back to JSON.",
"Convert JSON to CSV online for free: paste a JSON array of objects and download a spreadsheet-ready CSV, or convert CSV rows back to JSON.",
["JSON to CSV and back","Download spreadsheet file","Handles nested keys as text"],
'<label class="f">Input (JSON array or CSV)</label><textarea id="t" placeholder="[{&quot;name&quot;:&quot;Ali&quot;,&quot;age&quot;:25},{&quot;name&quot;:&quot;Sara&quot;,&quot;age&quot;:30}]"></textarea><div class="row"><button class="btn" id="j2c">JSON to CSV</button><button class="btn ghost" id="c2j">CSV to JSON</button><button class="btn ghost" id="sample">Try Sample</button><button class="btn ghost" id="copy">Copy Result</button><button class="btn ghost" id="dl">Download</button></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="result" id="out"></div>',
"""function esc(v){v=v===null||v===undefined?'':String(typeof v==='object'?JSON.stringify(v):v);return /[\",\\n]/.test(v)?'\"'+v.replace(/\"/g,'\"\"')+'\"':v;}
function jsonToCsv(data){if(!Array.isArray(data))throw new Error('JSON must be an array of objects');var keys=[];data.forEach(function(r){Object.keys(r).forEach(function(k){if(keys.indexOf(k)<0)keys.push(k)})});
return [keys.map(esc).join(',')].concat(data.map(function(r){return keys.map(function(k){return esc(r[k])}).join(',')})).join('\\n');}
function parseCsv(text){var rows=[],row=[],cur='',q=false;for(var i=0;i<text.length;i++){var c=text[i];
if(q){if(c==='\"'){if(text[i+1]==='\"'){cur+='\"';i++;}else q=false;}else cur+=c;}
else if(c==='\"')q=true;else if(c===','){row.push(cur);cur='';}else if(c==='\\n'){row.push(cur);rows.push(row);row=[];cur='';}else if(c!=='\\r')cur+=c;}
row.push(cur);rows.push(row);return rows.filter(function(r){return r.length>1||r[0].trim()});}
function csvToJson(text){var rows=parseCsv(text);var head=rows[0];return rows.slice(1).map(function(r){var o={};head.forEach(function(h,i){o[h]=r[i]!==undefined?r[i]:''});return o;});}
document.getElementById('j2c').onclick=function(){try{var csv=jsonToCsv(JSON.parse(document.getElementById('t').value));document.getElementById('o').value=csv;document.getElementById('out').textContent='Converted. Download saves as data.csv.';}catch(e){toast(e.message)}};
document.getElementById('c2j').onclick=function(){try{document.getElementById('o').value=JSON.stringify(csvToJson(document.getElementById('t').value),null,2);}catch(e){toast(e.message)}};
document.getElementById('sample').onclick=function(){document.getElementById('t').value='[{\\"name\\":\\"Ali\\",\\"age\\":25},{\\"name\\":\\"Sara\\",\\"age\\":30}]';document.getElementById('j2c').click();};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('dl').onclick=function(){var v=document.getElementById('o').value;var isJson=v.trim().charAt(0)==='[';downloadBlob(new Blob([v],{type:'text/plain'}),isJson?'data.json':'data.csv');};""",
[("What JSON shape works?","An array of objects, like a list of records. Keys become CSV columns.")])
T("regex-tester","Regex Tester","Developer Tools","code","Test regular expressions with live match highlighting.",
"Test regular expressions online for free: write a pattern, see matches highlighted live with groups, and use flags for global, case-insensitive and multiline matching.",
["Live highlighting","Capture groups shown","Common pattern presets"],
'<label class="f">Pattern</label><input type="text" id="pat" placeholder="e.g. \\\\b\\\\w+@\\\\w+\\\\.\\\\w+\\\\b" style="font-family:monospace"><div class="checks"><label><input type="checkbox" id="fg" checked> Global (g)</label><label><input type="checkbox" id="fi"> Ignore case (i)</label><label><input type="checkbox" id="fm"> Multiline (m)</label></div><div class="row" id="presets"></div><label class="f">Test text</label><textarea id="t" placeholder="Paste text to test against..."></textarea><div class="result" id="out"></div>',
"""var presets={'Email':'[\\\\w.+-]+@[\\\\w-]+\\\\.[\\\\w.]+','URL':'https?://[^\\\\s]+','Phone':'\\\\+?\\\\d[\\\\d\\\\s-]{7,}\\\\d','Number':'-?\\\\d+(\\\\.\\\\d+)?','Hashtag':'#\\\\w+'};
var box=document.getElementById('presets');Object.keys(presets).forEach(function(k){var b=document.createElement('button');b.className='btn ghost';b.textContent=k;b.onclick=function(){document.getElementById('pat').value=presets[k];run();};box.appendChild(b);});
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function run(){var pat=document.getElementById('pat').value,text=document.getElementById('t').value,out=document.getElementById('out');
if(!pat||!text){out.innerHTML='Enter a pattern and test text.';return;}
var flags=(document.getElementById('fg').checked?'g':'')+(document.getElementById('fi').checked?'i':'')+(document.getElementById('fm').checked?'m':'');
try{var re=new RegExp(pat,flags.indexOf('g')<0?flags+'g':flags);var matches=[].slice.call(text.matchAll(re));
var html='',last=0;matches.forEach(function(m){html+=esc(text.slice(last,m.index))+'<mark>'+esc(m[0])+'</mark>';last=m.index+m[0].length;});html+=esc(text.slice(last));
var groups=matches.slice(0,10).map(function(m,i){return (i+1)+'. <code>'+esc(m[0])+'</code>'+(m.length>1?' groups: '+m.slice(1).map(function(g){return '<code>'+esc(String(g))+'</code>'}).join(', '):'')}).join('<br>');
out.innerHTML='<b>'+matches.length+' match'+(matches.length===1?'':'es')+'</b><div class="highlight">'+html.replace(/\\n/g,'<br>')+'</div>'+(groups?'<br>'+groups:'');}
catch(e){out.innerHTML='<b style="color:#dc2626">Invalid pattern:</b> '+esc(e.message);}}
['pat','t'].forEach(function(id){document.getElementById(id).oninput=run});['fg','fi','fm'].forEach(function(id){document.getElementById(id).onchange=run});
document.getElementById('pat').value=presets.Email;document.getElementById('t').value='Contact ali@example.com or sara@test.org for details.';run();""",
[("Which regex flavor?","JavaScript regular expressions, the same as in web browsers and Node.")])
T("gradient-generator","CSS Gradient Generator","Generators","color","Design linear and radial gradients and copy the CSS.",
"Create CSS gradients online for free: pick two or three colors, set the angle, preview live and copy production-ready CSS for your website or app.",
["Two or three color stops","Angle control","Copy-ready CSS"],
'<div class="cols"><div><label class="f">Color 1</label><input type="color" id="c1" value="#5b4bdb" style="height:56px"></div><div><label class="f">Color 2</label><input type="color" id="c2" value="#ec4899" style="height:56px"></div></div><div class="cols"><div><label class="f">Color 3 (optional)</label><input type="color" id="c3" value="#f59e0b" style="height:56px"></div><div><label class="f">Angle: <span id="av">135</span> degrees</label><input type="range" id="ang" min="0" max="360" value="135"></div></div><div class="checks"><label><input type="checkbox" id="use3"> Use third color</label><label><input type="checkbox" id="radial"> Radial</label></div><div id="prev" style="height:180px;border-radius:16px;margin-top:16px;box-shadow:var(--shadow)"></div><label class="f">CSS</label><textarea id="o" readonly style="min-height:80px;font-family:monospace"></textarea><div class="row"><button class="btn" id="copy">Copy CSS</button><button class="btn ghost" id="rand">Random Gradient</button></div>',
"""function upd(){var c1=document.getElementById('c1').value,c2=document.getElementById('c2').value,c3=document.getElementById('c3').value;
var stops=c1+', '+(document.getElementById('use3').checked?c3+', ':'')+c2;
var g=document.getElementById('radial').checked?'radial-gradient(circle, '+stops+')':'linear-gradient('+document.getElementById('ang').value+'deg, '+stops+')';
document.getElementById('av').textContent=document.getElementById('ang').value;
document.getElementById('prev').style.background=g;document.getElementById('o').value='background: '+g+';';}
['c1','c2','c3','ang'].forEach(function(id){document.getElementById(id).oninput=upd});['use3','radial'].forEach(function(id){document.getElementById(id).onchange=upd});
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('rand').onclick=function(){function rc(){return '#'+Math.floor(Math.random()*16777215).toString(16).padStart(6,'0')}
document.getElementById('c1').value=rc();document.getElementById('c2').value=rc();document.getElementById('ang').value=Math.floor(Math.random()*360);upd();};
upd();""",
[("Where do I paste the CSS?","In any element style, for example a hero section or button background.")])
T("box-shadow-generator","Box Shadow Generator","Generators","color","Design CSS box shadows with sliders and live preview.",
"Generate CSS box-shadow online for free: adjust offset, blur, spread, color and opacity with sliders, preview on a card, and copy the CSS.",
["All shadow controls","Live card preview","Copy-ready CSS"],
'<div class="cols"><div><label class="f">Horizontal: <span id="xv">0</span>px</label><input type="range" id="x" min="-50" max="50" value="0"><label class="f">Vertical: <span id="yv">18</span>px</label><input type="range" id="y" min="-50" max="50" value="18"><label class="f">Blur: <span id="bv">36</span>px</label><input type="range" id="blur" min="0" max="100" value="36"></div><div><label class="f">Spread: <span id="sv">-12</span>px</label><input type="range" id="spread" min="-50" max="50" value="-12"><label class="f">Opacity: <span id="ov">35</span>%</label><input type="range" id="op" min="0" max="100" value="35"><label class="f">Shadow color</label><input type="color" id="col" value="#3c2da0" style="height:48px"></div></div><div class="checks"><label><input type="checkbox" id="inset"> Inset shadow</label></div><div style="padding:44px 20px;text-align:center"><div id="prev" style="display:inline-block;background:var(--surface);border-radius:18px;padding:34px 54px;font-weight:800">Preview Card</div></div><label class="f">CSS</label><textarea id="o" readonly style="min-height:80px;font-family:monospace"></textarea><div class="row"><button class="btn" id="copy">Copy CSS</button></div>',
"""function upd(){var x=document.getElementById('x').value,y=document.getElementById('y').value,b=document.getElementById('blur').value,s=document.getElementById('spread').value,op=document.getElementById('op').value;
document.getElementById('xv').textContent=x;document.getElementById('yv').textContent=y;document.getElementById('bv').textContent=b;document.getElementById('sv').textContent=s;document.getElementById('ov').textContent=op;
var hex=document.getElementById('col').value;var r=parseInt(hex.slice(1,3),16),g=parseInt(hex.slice(3,5),16),bl=parseInt(hex.slice(5,7),16);
var css=(document.getElementById('inset').checked?'inset ':'')+x+'px '+y+'px '+b+'px '+s+'px rgba('+r+', '+g+', '+bl+', '+(op/100)+')';
document.getElementById('prev').style.boxShadow=css;document.getElementById('o').value='box-shadow: '+css+';';}
['x','y','blur','spread','op','col'].forEach(function(id){document.getElementById(id).oninput=upd});document.getElementById('inset').onchange=upd;
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};upd();""",
[("What makes a shadow look natural?","A large blur, slight negative spread and low opacity, like the default here.")])
T("meta-tag-generator","Meta Tag Generator","Developer Tools","code","Create SEO and social meta tags for any web page.",
"Generate meta tags online for free: title, description, Open Graph and Twitter card tags with character counters, ready to paste into your page head.",
["SEO, Open Graph and Twitter","Character counters","Copy-ready HTML"],
'<label class="f">Page title</label><input type="text" id="title" placeholder="My Awesome Page"><label class="f">Description</label><textarea id="desc" style="min-height:90px" placeholder="A short summary of the page, about 160 characters."></textarea><div class="cols"><div><label class="f">Page URL</label><input type="text" id="url" placeholder="https://example.com/page"></div><div><label class="f">Image URL</label><input type="text" id="img" placeholder="https://example.com/cover.jpg"></div></div><div class="cols"><div><label class="f">Site name</label><input type="text" id="site" placeholder="My Site"></div><div><label class="f">Author</label><input type="text" id="author" placeholder="Your name"></div></div><div class="result" id="counts"></div><label class="f">Meta tags</label><textarea id="o" readonly style="font-family:monospace;min-height:220px"></textarea><div class="row"><button class="btn" id="copy">Copy Meta Tags</button></div>',
"""function esc(s){return s.replace(/&/g,'&amp;').replace(/\"/g,'&quot;').replace(/</g,'&lt;')}
function upd(){var t=document.getElementById('title').value,d=document.getElementById('desc').value,u=document.getElementById('url').value,img=document.getElementById('img').value,site=document.getElementById('site').value,au=document.getElementById('author').value;
document.getElementById('counts').innerHTML='Title: '+t.length+' / 60 characters &nbsp;•&nbsp; Description: '+d.length+' / 160 characters';
var lines=['<title>'+esc(t)+'</title>','<meta name=\"description\" content=\"'+esc(d)+'\">'];
if(au)lines.push('<meta name=\"author\" content=\"'+esc(au)+'\">');
if(u)lines.push('<link rel=\"canonical\" href=\"'+esc(u)+'\">');
lines.push('<meta property=\"og:type\" content=\"website\">','<meta property=\"og:title\" content=\"'+esc(t)+'\">','<meta property=\"og:description\" content=\"'+esc(d)+'\">');
if(u)lines.push('<meta property=\"og:url\" content=\"'+esc(u)+'\">');
if(site)lines.push('<meta property=\"og:site_name\" content=\"'+esc(site)+'\">');
if(img)lines.push('<meta property=\"og:image\" content=\"'+esc(img)+'\">');
lines.push('<meta name=\"twitter:card\" content=\"summary_large_image\">','<meta name=\"twitter:title\" content=\"'+esc(t)+'\">','<meta name=\"twitter:description\" content=\"'+esc(d)+'\">');
if(img)lines.push('<meta name=\"twitter:image\" content=\"'+esc(img)+'\">');
document.getElementById('o').value=lines.join('\\n');}
['title','desc','url','img','site','author'].forEach(function(id){document.getElementById(id).oninput=upd});upd();
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Why do meta tags matter?","They control how your page appears in Google results and when shared on social media.")])
T("slug-generator","URL Slug Generator","Text Tools","text","Turn titles into clean, SEO-friendly URL slugs.",
"Generate URL slugs online for free: turn any title into a lowercase, hyphenated, SEO-friendly slug, one per line for bulk lists.",
["Bulk, one title per line","Removes accents and symbols","SEO-friendly output"],
'<label class="f">Titles (one per line)</label><textarea id="t" placeholder="How to Bake Bread at Home!&#10;10 Tips for Better Sleep"></textarea><div class="row"><button class="btn" id="go">Generate Slugs</button><button class="btn ghost" id="copy">Copy Slugs</button></div><label class="f">Slugs</label><textarea id="o" readonly style="font-family:monospace"></textarea>',
"""function slugify(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').replace(/-{2,}/g,'-');}
document.getElementById('go').onclick=function(){document.getElementById('o').value=document.getElementById('t').value.split('\\n').map(function(l){return l.trim()?slugify(l):''}).join('\\n');};
document.getElementById('t').oninput=function(){document.getElementById('go').click()};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("What makes a good slug?","Short, lowercase words separated by hyphens, with the main keyword included.")])
T("word-frequency","Word Frequency Counter","Text Tools","text","Find the most repeated words in any text.",
"Count word frequency online for free: paste text and see the most common words ranked with counts and percentages. Useful for SEO and writing analysis.",
["Ranked top words","Percentages shown","Stop-word filter option"],
'<label class="f">Your text</label><textarea id="t" placeholder="Paste an article or essay..."></textarea><div class="checks"><label><input type="checkbox" id="stop" checked> Ignore common words (the, and, of...)</label></div><div class="row"><button class="btn" id="go">Count Words</button><button class="btn ghost" id="sample">Try Sample</button></div><div class="result" id="out"></div>',
"""var STOP='the and of to in is you that it he was for on are as with his they i at be this have from or one had by word but not what all were we when your can said there use an each which she do how their if will up other about out many then them these so some her would make like him into time has look two more write go see number no way could people my than first water been call who oil its now find long down day did get come made may part a an'.split(' ');
document.getElementById('go').onclick=function(){var words=document.getElementById('t').value.toLowerCase().match(/[a-z0-9']+/g)||[];
var useStop=document.getElementById('stop').checked;var counts={},total=0;
words.forEach(function(w){if(useStop&&STOP.indexOf(w)>-1)return;counts[w]=(counts[w]||0)+1;total++;});
var rows=Object.keys(counts).map(function(w){return [w,counts[w]]}).sort(function(a,b){return b[1]-a[1]}).slice(0,30);
if(!rows.length){document.getElementById('out').textContent='Paste some text first.';return;}
document.getElementById('out').innerHTML='<b>'+total+' words counted, '+Object.keys(counts).length+' unique</b><div class="freq">'+rows.map(function(r){var pct=(r[1]/total*100).toFixed(1);return '<div class="freqrow"><span>'+r[0]+'</span><div class="bar"><i style="width:'+Math.max(3,r[1]/rows[0][1]*100)+'%"></i></div><b>'+r[1]+' ('+pct+'%)</b></div>'}).join('')+'</div>';};
document.getElementById('sample').onclick=function(){document.getElementById('t').value='Free tools save time. Good tools are fast tools, and free online tools help everyone work faster every day.';document.getElementById('go').click();};""",
[("Why check word frequency?","To spot overused words and check keyword density for SEO.")])
T("find-and-replace","Find and Replace","Text Tools","text","Replace words or patterns in bulk, with regex support.",
"Find and replace text online for free: swap words everywhere at once, with match-case and regular expression options and a replacement count.",
["Bulk replacement","Regex support","Match count shown"],
'<label class="f">Your text</label><textarea id="t" placeholder="Paste text..."></textarea><div class="cols"><div><label class="f">Find</label><input type="text" id="find"></div><div><label class="f">Replace with</label><input type="text" id="rep"></div></div><div class="checks"><label><input type="checkbox" id="case"> Match case</label><label><input type="checkbox" id="regex"> Regular expression</label></div><div class="row"><button class="btn" id="go">Replace All</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="result" id="out"></div>',
"""document.getElementById('go').onclick=function(){var text=document.getElementById('t').value,find=document.getElementById('find').value,rep=document.getElementById('rep').value;
if(!find){toast('Enter text to find');return;}
try{var pattern=document.getElementById('regex').checked?find:find.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&');
var re=new RegExp(pattern,'g'+(document.getElementById('case').checked?'':'i'));
var count=(text.match(re)||[]).length;document.getElementById('o').value=text.replace(re,rep);
document.getElementById('out').innerHTML='<b>'+count+' replacement'+(count===1?'':'s')+' made</b>';}
catch(e){toast('Invalid pattern: '+e.message)}};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};""",
[("Can I use regex groups?","Yes, enable Regular expression and use $1, $2 in the replacement.")])
T("sort-lines","Sort Lines &amp; Clean Text","Text Tools","text","Sort, reverse, shuffle lines and remove extra spaces.",
"Sort lines online for free: alphabetical, reverse, by length or shuffled, plus remove extra spaces and blank lines to clean any list or text.",
["Sort A-Z, Z-A, length, shuffle","Remove blank lines","Trim extra spaces"],
'<label class="f">Your lines</label><textarea id="t" placeholder="banana&#10;Apple&#10;cherry"></textarea><div class="row" id="btns"></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="row"><button class="btn ghost" id="copy">Copy Result</button><button class="btn ghost" id="use">Use Result as Input</button></div>',
"""function lines(){return document.getElementById('t').value.split('\\n');}
function set(a){document.getElementById('o').value=a.join('\\n');}
var ops={'Sort A-Z':function(){set(lines().filter(function(l){return l.trim()}).sort(function(a,b){return a.trim().localeCompare(b.trim(),undefined,{numeric:true})}))},
'Sort Z-A':function(){set(lines().filter(function(l){return l.trim()}).sort(function(a,b){return b.trim().localeCompare(a.trim(),undefined,{numeric:true})}))},
'Sort by Length':function(){set(lines().filter(function(l){return l.trim()}).sort(function(a,b){return a.length-b.length}))},
'Reverse Order':function(){set(lines().reverse())},
'Shuffle':function(){var a=lines();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}set(a);},
'Remove Blank Lines':function(){set(lines().filter(function(l){return l.trim()}))},
'Trim Extra Spaces':function(){set(lines().map(function(l){return l.replace(/\\s+/g,' ').trim()}))}};
var box=document.getElementById('btns');Object.keys(ops).forEach(function(k){var b=document.createElement('button');b.className='btn ghost';b.textContent=k;b.onclick=ops[k];box.appendChild(b);});
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('use').onclick=function(){document.getElementById('t').value=document.getElementById('o').value;toast('Result moved to input');};""",
[("Does sorting handle numbers?","Yes, natural sorting puts item2 before item10.")])

T("text-reverser","Text Reverser","Text Tools","text","Reverse text, words or lines instantly.",
"Reverse text online for free: flip characters, word order, line order, or reverse each word. Works live as you type, right in your browser.",
["Four reverse modes","Live result as you type","One-click copy"],
'<label class="f">Your text</label><textarea id="t" placeholder="Type something to reverse...">Hello World</textarea><div class="row" id="btns"></div><label class="f">Result</label><textarea id="o" readonly></textarea><div class="row"><button class="btn" id="copy">Copy Result</button><button class="btn ghost" id="swap">Use Result as Input</button></div>',
"""var modes={'Reverse Text':function(s){return Array.from(s).reverse().join('')},
'Reverse Words':function(s){return s.split(/\\s+/).reverse().join(' ')},
'Reverse Lines':function(s){return s.split(/\\r?\\n/).reverse().join('\\n')},
'Reverse Each Word':function(s){return s.replace(/\\S+/g,function(w){return Array.from(w).reverse().join('')})}};
var cur='Reverse Text';var box=document.getElementById('btns');
function run(){document.getElementById('o').value=modes[cur](document.getElementById('t').value);}
Object.keys(modes).forEach(function(k){var b=document.createElement('button');b.className='btn ghost';b.textContent=k;
b.onclick=function(){cur=k;run();};box.appendChild(b);});
document.getElementById('t').oninput=run;run();
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('swap').onclick=function(){document.getElementById('t').value=document.getElementById('o').value;run();};""",
[("Does it handle emojis?","Yes, characters are reversed as whole symbols, so emojis stay intact.")])
T("fancy-text-generator","Fancy Text Generator","Text Tools","text","Turn plain text into stylish Unicode fonts for bios and posts.",
"Generate fancy text online for free: bold, italic, script, fraktur, circled, upside-down and more stylish Unicode styles. Copy any style for Instagram, WhatsApp, TikTok or game names.",
["15+ stylish fonts","Copy each style in one tap","Works in bios and chats"],
'<label class="f">Your text</label><input type="text" id="t" value="ToolNest" placeholder="Type your name or text"><div id="out"></div>',
"""function rangeMap(upper,lower,digit,exc){exc=exc||{};return function(s){return Array.from(s).map(function(ch){
if(exc[ch])return exc[ch];var c=ch.charCodeAt(0);
if(c>=65&&c<=90&&upper)return String.fromCodePoint(upper+c-65);
if(c>=97&&c<=122&&lower)return String.fromCodePoint(lower+c-97);
if(c>=48&&c<=57&&digit!==null&&digit!==undefined)return String.fromCodePoint(digit+c-48);
return ch;}).join('');};}
var scriptExc={B:'\\u212C',E:'\\u2130',F:'\\u2131',H:'\\u210B',I:'\\u2110',L:'\\u2112',M:'\\u2133',R:'\\u211B',e:'\\u212F',g:'\\u210A',o:'\\u2134'};
var frakExc={C:'\\u212D',H:'\\u210C',I:'\\u2111',R:'\\u211C',Z:'\\u2128'};
var dblExc={C:'\\u2102',H:'\\u210D',N:'\\u2115',P:'\\u2119',Q:'\\u211A',R:'\\u211D',Z:'\\u2124'};
var flipMap={a:'\\u0250',b:'q',c:'\\u0254',d:'p',e:'\\u01DD',f:'\\u025F',g:'\\u0183',h:'\\u0265',i:'\\u0131',j:'\\u027E',k:'\\u029E',l:'l',m:'\\u026F',n:'u',o:'o',p:'d',q:'b',r:'\\u0279',s:'s',t:'\\u0287',u:'n',v:'\\u028C',w:'\\u028D',x:'x',y:'\\u028E',z:'z',A:'\\u2200',B:'B',C:'\\u0186',D:'D',E:'\\u018E',F:'\\u2132',G:'\\u2141',H:'H',I:'I',J:'\\u017F',K:'K',L:'\\u2142',M:'W',N:'N',O:'O',P:'\\u0500',Q:'Q',R:'R',S:'S',T:'\\u22A5',U:'\\u2229',V:'\\u039B',W:'M',X:'X',Y:'\\u2144',Z:'Z','1':'\\u21C2','2':'\\u1105','3':'\\u0190','4':'\\u3123','5':'\\u03DB','6':'9','7':'L','8':'8','9':'6','0':'0','?':'\\u00BF','!':'\\u00A1','.':'\\u02D9',',':"'",\"'\":',','\"':',,','(' :')',')':'(','[':']',']':'[','{':'}','}':'{'};
var smallMap={a:'\\u1D00',b:'\\u0299',c:'\\u1D04',d:'\\u1D05',e:'\\u1D07',f:'\\uA730',g:'\\u0262',h:'\\u029C',i:'\\u026A',j:'\\u1D0A',k:'\\u1D0B',l:'\\u029F',m:'\\u1D0D',n:'\\u0274',o:'\\u1D0F',p:'\\u1D18',q:'\\u01EB',r:'\\u0280',s:'\\uA731',t:'\\u1D1B',u:'\\u1D1C',v:'\\u1D20',w:'\\u1D21',x:'x',y:'\\u028F',z:'\\u1D22'};
var styles=[
['Bold',rangeMap(0x1D400,0x1D41A,0x1D7CE)],
['Italic',rangeMap(0x1D434,0x1D44E,null,{h:'\\u210E'})],
['Bold Italic',rangeMap(0x1D468,0x1D482,null)],
['Script',rangeMap(0x1D49C,0x1D4B6,null,scriptExc)],
['Bold Script',rangeMap(0x1D4D0,0x1D4EA,null)],
['Fraktur',rangeMap(0x1D504,0x1D51E,null,frakExc)],
['Double Struck',rangeMap(0x1D538,0x1D552,0x1D7D8,dblExc)],
['Monospace',rangeMap(0x1D670,0x1D68A,0x1D7F6)],
['Sans Serif',rangeMap(0x1D5A0,0x1D5BA,0x1D7E2)],
['Sans Bold',rangeMap(0x1D5D4,0x1D5EE,0x1D7EC)],
['Circled',function(s){return Array.from(s).map(function(ch){var c=ch.charCodeAt(0);
if(c>=65&&c<=90)return String.fromCodePoint(0x24B6+c-65);
if(c>=97&&c<=122)return String.fromCodePoint(0x24D0+c-97);
if(c>=49&&c<=57)return String.fromCodePoint(0x2460+c-49);
if(ch==='0')return '\\u24EA';return ch;}).join('');}],
['Small Caps',function(s){return Array.from(s.toLowerCase()).map(function(ch){return smallMap[ch]||ch;}).join('');}],
['Upside Down',function(s){return Array.from(s).reverse().map(function(ch){return flipMap[ch]||ch;}).join('');}],
['Strikethrough',function(s){return Array.from(s).map(function(ch){return ch===' '?ch:ch+'\\u0336';}).join('');}],
['Underline',function(s){return Array.from(s).map(function(ch){return ch===' '?ch:ch+'\\u0332';}).join('');}],
['Spaced Out',function(s){return Array.from(s).join(' ');} ]];
function render(){var v=document.getElementById('t').value||'ToolNest';var out=document.getElementById('out');out.innerHTML='';
styles.forEach(function(st){var txt=st[1](v);var d=document.createElement('div');d.className='fancyrow';
var left=document.createElement('div');left.className='fx';var sm=document.createElement('small');sm.textContent=st[0];
var span=document.createElement('span');span.textContent=txt;left.appendChild(sm);left.appendChild(span);
var b=document.createElement('button');b.className='btn ghost';b.textContent='Copy';
b.onclick=function(){copyText(txt);};d.appendChild(left);d.appendChild(b);out.appendChild(d);});}
document.getElementById('t').oninput=render;render();""",
[("Where can I use fancy text?","In Instagram and TikTok bios, WhatsApp names and messages, game usernames and anywhere Unicode text is accepted."),("Is it a real font?","No, these are special Unicode characters that look like fonts, so they paste anywhere without installing anything.")])
T("basic-grammar-checker","Basic Grammar Checker","Text Tools","text","Fix capitalization, spacing and repeated words in your text.",
"Check basic grammar online for free: capitalization, double spaces, repeated words, punctuation spacing and a/an mistakes, with a corrected version you can copy. Simple rule checks in your browser, no AI claims.",
["Instant issue list","Corrected text to copy","Private, nothing uploaded"],
'<label class="f">Your text</label><textarea id="t" placeholder="Paste your text here...">i went to the the market yesterday.  it was a amazing day ,and we bought alot of things</textarea><div class="row"><button class="btn" id="go">Check Grammar</button><button class="btn ghost" id="copy">Copy Corrected</button></div><div id="issues"></div><label class="f">Corrected text</label><textarea id="o" readonly></textarea>',
"""function checkGrammar(s){var issues=[];var out=s;
function fix(re,label,fn){var found=out.match(re);if(found){issues.push(label+' ('+found.length+'x)');out=out.replace(re,fn);}}
fix(/\\b(\\w+)\\s+\\1\\b/gi,'Repeated word removed',function(m,w){return w;});
fix(/ {2,}/g,'Double spaces fixed',function(){return ' ';});
fix(/\\s+([,.!?;:])/g,'Space before punctuation removed',function(m,p){return p;});
fix(/([,.!?;:])([A-Za-z])/g,'Missing space after punctuation added',function(m,p,c){return p+' '+c;});
fix(/\\ba\\s+([aeiouAEIOU])/g,'"a" changed to "an" before a vowel sound',function(m,v){return 'an '+v;});
fix(/\\ban\\s+([^aeiouAEIOU\\s])/g,'"an" changed to "a"',function(m,c){return 'a '+c;});
fix(/\\bi\\b/g,'"i" capitalized to "I"',function(){return 'I';});
fix(/\\balot\\b/gi,'"alot" corrected to "a lot"',function(){return 'a lot';});
fix(/(^|[.!?]\\s+)([a-z])/g,'Sentence start capitalized',function(m,pre,c){return pre+c.toUpperCase();});
fix(/([.!?]){2,}/g,'Repeated punctuation cleaned',function(m){return m[0];});
out=out.trim();
if(out&&!/[.!?]$/.test(out)){issues.push('Missing full stop at the end, added');out+='.';}
return {issues:issues,text:out};}
document.getElementById('go').onclick=function(){var r=checkGrammar(document.getElementById('t').value);
document.getElementById('o').value=r.text;
document.getElementById('issues').innerHTML=r.issues.length?r.issues.map(function(i){return '<div class=\"issue\">⚠ '+i+'</div>';}).join(''):'<div class=\"okbox\">✓ No basic issues found. Nice writing!</div>';};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('go').click();""",
[("What does it check?","Capitalization, repeated words, double spaces, punctuation spacing, a/an usage and missing full stops. It is a simple rule checker, not a full AI grammar service."),("Is my text uploaded?","No, checking happens in your browser.")])
T("image-cropper","Image Cropper","Image Tools","image","Crop images with a drag box and aspect-ratio presets.",
"Crop images online for free: drag the crop box, resize it, lock aspect ratios like 1:1 or 16:9, and download the cropped image. Everything happens in your browser.",
["Drag and resize crop box","1:1, 4:3, 16:9 presets","Private, no upload"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>JPG, PNG or WebP</small></div><input type="file" id="files" accept="image/*" hidden><label class="f">Aspect ratio</label><select id="ratio"><option value="0">Free</option><option value="1">1:1 Square</option><option value="1.333">4:3</option><option value="1.778">16:9</option><option value="1.5">3:2</option><option value="0.563">9:16 Story</option><option value="0.8">4:5 Portrait</option></select><div class="stage" id="stage" style="display:none"><img id="img" alt="Image to crop"><div class="cropbox" id="box"><div class="handle" id="handle"></div></div></div><div class="result" id="info"></div><div class="row"><button class="btn" id="go">Crop & Download</button></div>',
"""var imgEl=document.getElementById('img'),stage=document.getElementById('stage'),box=document.getElementById('box');
var nat={w:0,h:0};var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click();};
function loadFile(f){if(!f)return;imgEl.onload=function(){nat.w=imgEl.naturalWidth;nat.h=imgEl.naturalHeight;
stage.style.display='block';requestAnimationFrame(resetBox);};imgEl.src=URL.createObjectURL(f);}
inp.onchange=function(){loadFile(inp.files[0]);};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over');};
drop.ondragleave=function(){drop.classList.remove('over');};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');loadFile(e.dataTransfer.files[0]);};
function ratio(){return parseFloat(document.getElementById('ratio').value);}
function resetBox(){var W=stage.clientWidth,H=imgEl.clientHeight;var w=W*0.7,h=H*0.7;var r=ratio();
if(r){if(w/h>r)w=h*r;else h=w/r;}
setBox((W-w)/2,(H-h)/2,w,h);}
function setBox(x,y,w,h){var W=stage.clientWidth,H=imgEl.clientHeight;var r=ratio();
w=Math.max(30,Math.min(w,W));h=Math.max(30,Math.min(h,H));
if(r){h=w/r;if(h>H){h=H;w=h*r;}}
x=Math.max(0,Math.min(x,W-w));y=Math.max(0,Math.min(y,H-h));
box.style.left=x+'px';box.style.top=y+'px';box.style.width=w+'px';box.style.height=h+'px';
var sx=nat.w/W,sy=nat.h/H;
document.getElementById('info').textContent='Crop size: '+Math.round(w*sx)+' x '+Math.round(h*sy)+' px (original '+nat.w+' x '+nat.h+')';}
document.getElementById('ratio').onchange=resetBox;
function drag(e,mode){e.preventDefault();var startX=(e.touches?e.touches[0]:e).clientX,startY=(e.touches?e.touches[0]:e).clientY;
var b={x:box.offsetLeft,y:box.offsetTop,w:box.offsetWidth,h:box.offsetHeight};
function move(ev){var p=ev.touches?ev.touches[0]:ev;var dx=p.clientX-startX,dy=p.clientY-startY;
if(mode==='move')setBox(b.x+dx,b.y+dy,b.w,b.h);else setBox(b.x,b.y,b.w+dx,ratio()?b.h:b.h+dy);}
function up(){window.removeEventListener('mousemove',move);window.removeEventListener('mouseup',up);
window.removeEventListener('touchmove',move);window.removeEventListener('touchend',up);}
window.addEventListener('mousemove',move);window.addEventListener('mouseup',up);
window.addEventListener('touchmove',move,{passive:false});window.addEventListener('touchend',up);}
box.addEventListener('mousedown',function(e){if(e.target.id!=='handle')drag(e,'move');});
box.addEventListener('touchstart',function(e){if(e.target.id!=='handle')drag(e,'move');},{passive:false});
document.getElementById('handle').addEventListener('mousedown',function(e){drag(e,'size');});
document.getElementById('handle').addEventListener('touchstart',function(e){drag(e,'size');},{passive:false});
document.getElementById('go').onclick=function(){if(!nat.w){toast('Choose an image first');return;}
var W=stage.clientWidth,H=imgEl.clientHeight;var sx=nat.w/W,sy=nat.h/H;
var c=document.createElement('canvas');c.width=Math.round(box.offsetWidth*sx);c.height=Math.round(box.offsetHeight*sy);
c.getContext('2d').drawImage(imgEl,box.offsetLeft*sx,box.offsetTop*sy,c.width,c.height,0,0,c.width,c.height);
c.toBlob(function(b){downloadBlob(b,'cropped.png');},'image/png');};""",
[("Can I crop a square profile photo?","Yes, choose the 1:1 aspect ratio, drag the box over the face and download."),("Is my image uploaded?","No, cropping happens in your browser.")])
T("passport-photo-maker","Passport Photo Maker","Image Tools","image","Make passport and ID photos at home with printable sheets.",
"Make passport photos online for free: Pakistan, US, UK, EU and India size presets, drag and zoom to frame your face, then download a single photo or a printable 4x6 sheet with multiple copies.",
["Pakistan, US, UK, EU sizes","Printable 4x6 sheet","Private, no upload"],
'<div class="drop" id="drop"><b>Drop your photo here or click to choose</b><small>Use a clear front-facing photo</small></div><input type="file" id="files" accept="image/*" hidden><div class="cols"><div><label class="f">Photo size</label><select id="preset"><option value="35,45">Pakistan / UK / EU Passport 35 x 45 mm</option><option value="51,51">USA Passport & Visa 2 x 2 inch</option><option value="35,45">India Passport 35 x 45 mm</option><option value="33,48">China Visa 33 x 48 mm</option><option value="40,60">CNIC / ID Card 40 x 60 mm</option></select></div><div><label class="f">Background</label><select id="bg"><option value="#ffffff">White</option><option value="#dbeafe">Light Blue</option><option value="#e5e7eb">Light Grey</option><option value="#dc2626">Red</option></select></div></div><label class="f">Zoom</label><input type="range" id="zoom" min="50" max="300" value="100"><div class="passframe" id="frame" style="display:none"><img id="img" alt="Passport photo preview"></div><div class="result" id="info">Drag the photo to position your face in the frame. Busy background? <a href="background-remover.html">Remove it with the AI Background Remover</a> first.</div><div class="row"><button class="btn" id="single">Download Single Photo</button><button class="btn ghost" id="sheet">Download 4x6 Print Sheet</button></div>',
"""var imgEl=document.getElementById('img'),frame=document.getElementById('frame');
var nat={w:0,h:0},off={x:0,y:0};var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click();};
function preset(){var p=document.getElementById('preset').value.split(',');return {w:+p[0],h:+p[1]};}
function layout(){var pr=preset();var fw=Math.min(320,window.innerWidth-70);var fh=fw*pr.h/pr.w;
frame.style.width=fw+'px';frame.style.height=fh+'px';frame.style.background=document.getElementById('bg').value;
if(!nat.w)return;var z=document.getElementById('zoom').value/100;
var scale=Math.max(fw/nat.w,fh/nat.h)*z;
imgEl.style.width=(nat.w*scale)+'px';imgEl.style.height=(nat.h*scale)+'px';
off.x=Math.min(0,Math.max(fw-nat.w*scale,off.x));off.y=Math.min(0,Math.max(fh-nat.h*scale,off.y));
if(nat.w*scale<fw)off.x=(fw-nat.w*scale)/2;if(nat.h*scale<fh)off.y=(fh-nat.h*scale)/2;
imgEl.style.left=off.x+'px';imgEl.style.top=off.y+'px';
document.getElementById('info').textContent='Size: '+pr.w+' x '+pr.h+' mm at 300 DPI ('+Math.round(pr.w/25.4*300)+' x '+Math.round(pr.h/25.4*300)+' px). Drag to position, zoom to frame the face.';}
function loadFile(f){if(!f)return;imgEl.onload=function(){nat.w=imgEl.naturalWidth;nat.h=imgEl.naturalHeight;
frame.style.display='block';off={x:-9999,y:-9999};layout();off.x=(frame.clientWidth-imgEl.clientWidth)/2;off.y=0;layout();};
imgEl.src=URL.createObjectURL(f);}
inp.onchange=function(){loadFile(inp.files[0]);};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over');};
drop.ondragleave=function(){drop.classList.remove('over');};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');loadFile(e.dataTransfer.files[0]);};
document.getElementById('preset').onchange=layout;document.getElementById('bg').onchange=layout;
document.getElementById('zoom').oninput=layout;
function dragStart(e){e.preventDefault();var p0=e.touches?e.touches[0]:e;var sx=p0.clientX,sy=p0.clientY,ox=off.x,oy=off.y;
function move(ev){var p=ev.touches?ev.touches[0]:ev;off.x=ox+(p.clientX-sx);off.y=oy+(p.clientY-sy);layout();}
function up(){window.removeEventListener('mousemove',move);window.removeEventListener('mouseup',up);
window.removeEventListener('touchmove',move);window.removeEventListener('touchend',up);}
window.addEventListener('mousemove',move);window.addEventListener('mouseup',up);
window.addEventListener('touchmove',move,{passive:false});window.addEventListener('touchend',up);}
frame.addEventListener('mousedown',dragStart);frame.addEventListener('touchstart',dragStart,{passive:false});
function renderPhoto(){var pr=preset();var W=Math.round(pr.w/25.4*300),H=Math.round(pr.h/25.4*300);
var c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d');
x.fillStyle=document.getElementById('bg').value;x.fillRect(0,0,W,H);
var fw=frame.clientWidth,fh=frame.clientHeight;var k=W/fw;
x.drawImage(imgEl,off.x*k,off.y*k,imgEl.clientWidth*k,imgEl.clientHeight*k);return c;}
document.getElementById('single').onclick=function(){if(!nat.w){toast('Choose a photo first');return;}
renderPhoto().toBlob(function(b){downloadBlob(b,'passport-photo.jpg');},'image/jpeg',0.95);};
document.getElementById('sheet').onclick=function(){if(!nat.w){toast('Choose a photo first');return;}
var photo=renderPhoto();var c=document.createElement('canvas');c.width=1800;c.height=1200;
var x=c.getContext('2d');x.fillStyle='#ffffff';x.fillRect(0,0,1800,1200);
var gap=24,cols=Math.floor((1800+gap)/(photo.width+gap)),rows=Math.floor((1200+gap)/(photo.height+gap));
var mx=(1800-(cols*photo.width+(cols-1)*gap))/2,my=(1200-(rows*photo.height+(rows-1)*gap))/2;
for(var r=0;r<rows;r++)for(var col=0;col<cols;col++)
x.drawImage(photo,mx+col*(photo.width+gap),my+r*(photo.height+gap));
c.toBlob(function(b){downloadBlob(b,'passport-photo-sheet-4x6.jpg');toast(cols*rows+' copies on the sheet');},'image/jpeg',0.95);};
layout();""",
[("Which size for a Pakistani passport?","35 x 45 mm. The same size is used for UK and EU passports."),("How do I print it?","Download the 4x6 print sheet and print it as a standard 4x6 inch photo, then cut along the copies."),("Does it change my background?","It fills empty areas with the chosen colour. To remove an existing background first, use our free AI Background Remover tool, download the clean photo, then bring it here.")])
T("image-watermark","Image Watermark Tool","Image Tools","image","Add text or logo watermarks to protect your images.",
"Add a watermark to images online for free: text or your logo, any position, opacity and rotation, with an optional tiled pattern. Download the protected image at full quality.",
["Text or logo watermark","Tiled pattern option","Full-resolution download"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>The image you want to protect</small></div><input type="file" id="files" accept="image/*" hidden><div class="cols"><div><label class="f">Watermark text</label><input type="text" id="txt" value="© Your Name"></div><div><label class="f">Or logo image</label><input type="file" id="logo" accept="image/*"></div></div><div class="cols"><div><label class="f">Position</label><select id="pos"><option value="br">Bottom Right</option><option value="bl">Bottom Left</option><option value="tr">Top Right</option><option value="tl">Top Left</option><option value="c">Center</option></select></div><div><label class="f">Text color</label><input type="color" id="color" value="#ffffff"></div></div><div class="cols"><div><label class="f">Opacity: <span id="ov">60</span>%</label><input type="range" id="opacity" min="5" max="100" value="60"></div><div><label class="f">Size: <span id="sv">5</span>%</label><input type="range" id="size" min="2" max="20" value="5"></div></div><div class="checks"><label><input type="checkbox" id="tile"> Tile across whole image</label></div><canvas class="preview-canvas" id="cv" style="display:none"></canvas><div class="row"><button class="btn" id="go">Download Watermarked Image</button></div>',
"""var base=null,logoImg=null;var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click();};
function loadBase(f){if(!f)return;var i=new Image();i.onload=function(){base=i;draw();};i.src=URL.createObjectURL(f);}
inp.onchange=function(){loadBase(inp.files[0]);};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over');};
drop.ondragleave=function(){drop.classList.remove('over');};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');loadBase(e.dataTransfer.files[0]);};
document.getElementById('logo').onchange=function(){var f=this.files[0];if(!f){logoImg=null;draw();return;}
var i=new Image();i.onload=function(){logoImg=i;draw();};i.src=URL.createObjectURL(f);};
['txt','pos','color','opacity','size','tile'].forEach(function(id){
document.getElementById(id).addEventListener('input',function(){
document.getElementById('ov').textContent=document.getElementById('opacity').value;
document.getElementById('sv').textContent=document.getElementById('size').value;draw();});});
function drawTo(c){var x=c.getContext('2d');c.width=base.naturalWidth;c.height=base.naturalHeight;
x.drawImage(base,0,0);var op=document.getElementById('opacity').value/100;
var sizePct=document.getElementById('size').value/100;var tile=document.getElementById('tile').checked;
x.globalAlpha=op;
function stamp(cx,cy){if(logoImg){var w=c.width*sizePct*3,h=w*logoImg.naturalHeight/logoImg.naturalWidth;
x.drawImage(logoImg,cx-w/2,cy-h/2,w,h);}
else{var fs=Math.max(14,c.width*sizePct);x.font='700 '+fs+'px Arial';x.textAlign='center';x.textBaseline='middle';
x.fillStyle=document.getElementById('color').value;
x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=fs/8;
x.fillText(document.getElementById('txt').value||'© Watermark',cx,cy);x.shadowBlur=0;}}
if(tile){x.save();x.translate(c.width/2,c.height/2);x.rotate(-0.42);x.translate(-c.width/2,-c.height/2);
var stepX=c.width/3,stepY=c.height/3;
for(var ty=-c.height;ty<c.height*2;ty+=stepY)for(var tx=-c.width;tx<c.width*2;tx+=stepX)stamp(tx,ty);
x.restore();}
else{var pos=document.getElementById('pos').value;var m=c.width*0.06;
var pts={br:[c.width-m*2.2,c.height-m*0.8],bl:[m*2.2,c.height-m*0.8],tr:[c.width-m*2.2,m*0.8],tl:[m*2.2,m*0.8],c:[c.width/2,c.height/2]};
stamp(pts[pos][0],pts[pos][1]);}
x.globalAlpha=1;}
function draw(){if(!base)return;var c=document.getElementById('cv');c.style.display='block';drawTo(c);}
document.getElementById('go').onclick=function(){if(!base){toast('Choose an image first');return;}
var c=document.createElement('canvas');drawTo(c);
c.toBlob(function(b){downloadBlob(b,'watermarked.jpg');},'image/jpeg',0.95);};""",
[("Can I use my logo instead of text?","Yes, upload a logo image (PNG with transparency works best) and it replaces the text."),("What is tiling?","The watermark repeats diagonally across the whole image, which makes it much harder to crop out.")])
T("pdf-compressor","PDF Compressor","PDF Tools","pdf","Reduce PDF file size with quality modes, right in your browser.",
"Compress PDF files online for free: choose Balanced, Small or Tiny quality, or a lossless repack that keeps text selectable. See the size before and after, and download. Files never leave your device.",
["Before and after sizes","Lossless mode keeps text","Private, no upload"],
'<div class="drop" id="drop"><b>Drop a PDF here or click to choose</b><small>Best for scanned or image-heavy PDFs</small></div><input type="file" id="files" accept="application/pdf" hidden><label class="f">Compression mode</label><select id="mode"><option value="lossless">Lossless repack (keeps text selectable, small saving)</option><option value="balanced" selected>Balanced 150 DPI (good quality, big saving on scans)</option><option value="small">Small 110 DPI (smaller file)</option><option value="tiny">Tiny 85 DPI (smallest, softer text)</option></select><div class="result" id="out"></div><div class="row"><button class="btn" id="go">Compress PDF</button></div><p class="muted">Honest note: Balanced, Small and Tiny rebuild each page as an image, so text is no longer selectable or searchable. For text documents, try Lossless first.</p>',
"""var file=null;var drop=document.getElementById('drop'),inp=document.getElementById('files');
drop.onclick=function(){inp.click();};
function setFile(f){file=f;if(f)document.getElementById('out').innerHTML='<b>'+f.name+'</b>: '+fmtBytes(f.size);}
inp.onchange=function(){setFile(inp.files[0]);};
drop.ondragover=function(e){e.preventDefault();drop.classList.add('over');};
drop.ondragleave=function(){drop.classList.remove('over');};
drop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');setFile(e.dataTransfer.files[0]);};
var MODES={balanced:{dpi:150,q:0.72},small:{dpi:110,q:0.55},tiny:{dpi:85,q:0.42}};
document.getElementById('go').onclick=async function(){if(!file){toast('Choose a PDF first');return;}
var out=document.getElementById('out');var mode=document.getElementById('mode').value;
try{var bytes;
if(mode==='lossless'){out.textContent='Repacking...';
var doc=await PDFLib.PDFDocument.load(await file.arrayBuffer());
bytes=await doc.save({useObjectStreams:true});}
else{var cfg=MODES[mode];
pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
var pdf=await pdfjsLib.getDocument({data:await file.arrayBuffer()}).promise;
var outDoc=await PDFLib.PDFDocument.create();
for(var i=1;i<=pdf.numPages;i++){tnProgress(out,(i-1)/pdf.numPages*100,'Compressing page '+i+' of '+pdf.numPages+'...');
var page=await pdf.getPage(i);var vp1=page.getViewport({scale:1});
var scale=cfg.dpi/72;var vp=page.getViewport({scale:scale});
var c=document.createElement('canvas');c.width=Math.round(vp.width);c.height=Math.round(vp.height);
var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);
await page.render({canvasContext:ctx,viewport:vp}).promise;
var jpg=await new Promise(function(res){c.toBlob(function(b){b.arrayBuffer().then(res);},'image/jpeg',cfg.q);});
var img=await outDoc.embedJpg(jpg);
var p=outDoc.addPage([vp1.width,vp1.height]);p.drawImage(img,{x:0,y:0,width:vp1.width,height:vp1.height});}
bytes=await outDoc.save({useObjectStreams:true});}
var pct=Math.round((1-bytes.length/file.size)*100);
out.innerHTML='Original: '+fmtBytes(file.size)+'<br>Compressed: <b>'+fmtBytes(bytes.length)+'</b> ('+(pct>0?pct+'% smaller':'no saving with this mode, try a stronger mode or Lossless')+')';
downloadBlob(new Blob([bytes],{type:'application/pdf'}),'compressed.pdf');
}catch(e){out.innerHTML='<div class=\"errbox\">Could not compress: '+e.message+'</div>';}};""",
[("Which mode should I choose?","Scanned or photo PDFs shrink most with Balanced or Small. For text documents, Lossless keeps the text selectable with a modest saving."),("Will quality drop?","Balanced at 150 DPI looks sharp on screen and prints acceptably. Tiny is for when size matters more than sharpness."),("Are my files uploaded?","No, compression happens in your browser.")])
T("gpa-calculator","GPA & CGPA Calculator","Calculators","calc","Calculate semester GPA and overall CGPA from credit hours.",
"Calculate GPA and CGPA online for free: add subjects with credit hours and grades on a 4.0 scale, combine with your previous CGPA, and see your result instantly.",
["Credit-hour weighted","Combine previous CGPA","Add unlimited subjects"],
'<div id="rows"></div><div class="row"><button class="btn ghost" id="add">+ Add Subject</button><button class="btn" id="go">Calculate GPA</button></div><div class="cols"><div><label class="f">Previous CGPA (optional)</label><input type="number" id="pcgpa" step="0.01" min="0" max="4" placeholder="e.g. 3.25"></div><div><label class="f">Previous credit hours</label><input type="number" id="pcredits" min="0" placeholder="e.g. 60"></div></div><div class="stats" id="out"></div>',
"""var GRADES=[['A',4.0],['A-',3.7],['B+',3.3],['B',3.0],['B-',2.7],['C+',2.3],['C',2.0],['C-',1.7],['D+',1.3],['D',1.0],['F',0.0]];
var rows=document.getElementById('rows');
function addRow(name,credits,grade){var d=document.createElement('div');d.className='gparow';
var opts=GRADES.map(function(g){return '<option value=\"'+g[1]+'\"'+(g[0]===grade?' selected':'')+'>'+g[0]+' ('+g[1].toFixed(1)+')</option>';}).join('');
d.innerHTML='<div><label class=\"f\">Subject</label><input type=\"text\" class=\"subj\" value=\"'+(name||'')+'\" placeholder=\"Subject name\"></div>'+
'<div><label class=\"f\">Credit hours</label><input type=\"number\" class=\"cr\" min=\"0\" step=\"0.5\" value=\"'+(credits||3)+'\"></div>'+
'<div><label class=\"f\">Grade</label><select class=\"gr\">'+opts+'</select></div>'+
'<button class=\"btn ghost del\" title=\"Remove subject\">✕</button>';
d.querySelector('.del').onclick=function(){d.remove();calc();};
d.querySelectorAll('input,select').forEach(function(el){el.addEventListener('input',calc);});
rows.appendChild(d);}
function calc(){var pts=0,cr=0;
rows.querySelectorAll('.gparow').forEach(function(r){var c=parseFloat(r.querySelector('.cr').value)||0;
var g=parseFloat(r.querySelector('.gr').value)||0;pts+=c*g;cr+=c;});
var gpa=cr?pts/cr:0;var html=[['Semester GPA',gpa.toFixed(2)],['Credit hours',cr],['Grade points',pts.toFixed(1)]];
var pc=parseFloat(document.getElementById('pcgpa').value),pcr=parseFloat(document.getElementById('pcredits').value);
if(pc>=0&&pcr>0&&cr>0){var cgpa=(pc*pcr+pts)/(pcr+cr);html.push(['New CGPA',cgpa.toFixed(2)]);}
document.getElementById('out').innerHTML=html.map(function(x){return '<div class=\"stat\"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('');}
document.getElementById('add').onclick=function(){addRow('',3,'A');};
document.getElementById('go').onclick=calc;
document.getElementById('pcgpa').oninput=calc;document.getElementById('pcredits').oninput=calc;
addRow('Subject 1',3,'A');addRow('Subject 2',3,'B+');addRow('Subject 3',2,'A-');addRow('Subject 4',3,'B');calc();""",
[("How is GPA calculated?","Each grade point is multiplied by the subject credit hours, added up, then divided by total credit hours."),("How do I get my CGPA?","Enter your previous CGPA and completed credit hours, and the new CGPA combines both.")])
T("date-difference-calculator","Date Difference Calculator","Calculators","calc","Find days between dates, and add or subtract days.",
"Calculate the difference between two dates online for free in years, months, weeks and days. Also add or subtract days, weeks, months or years from any date.",
["Years, months and days","Add or subtract time","Total days and weeks"],
'<div class="cols"><div><label class="f">Start date</label><input type="date" id="d1"></div><div><label class="f">End date</label><input type="date" id="d2"></div></div><div class="stats" id="out"></div><h3>Add or subtract</h3><div class="cols"><div><label class="f">From date</label><input type="date" id="d3"></div><div><label class="f">Amount</label><input type="number" id="amt" value="30"></div></div><div class="cols"><div><label class="f">Unit</label><select id="unit"><option value="days">Days</option><option value="weeks">Weeks</option><option value="months">Months</option><option value="years">Years</option></select></div><div><label class="f">Direction</label><select id="dir"><option value="1">Add</option><option value="-1">Subtract</option></select></div></div><div class="result" id="out2"></div>',
"""function parseD(id){var v=document.getElementById(id).value;if(!v)return null;
var p=v.split('-');return new Date(+p[0],+p[1]-1,+p[2]);}
function fmt(d){return d.toLocaleDateString(undefined,{weekday:'long',year:'numeric',month:'long',day:'numeric'});}
function diff(){var a=parseD('d1'),b=parseD('d2');var out=document.getElementById('out');
if(!a||!b){out.innerHTML='';return;}
var sign=1;if(b<a){var t=a;a=b;b=t;sign=-1;}
var totalDays=Math.round((b-a)/86400000);
var y=b.getFullYear()-a.getFullYear(),m=b.getMonth()-a.getMonth(),d=b.getDate()-a.getDate();
if(d<0){m--;d+=new Date(b.getFullYear(),b.getMonth(),0).getDate();}
if(m<0){y--;m+=12;}
var stats=[['Years, months, days',y+'y '+m+'m '+d+'d'],['Total days',totalDays.toLocaleString()],
['Total weeks',(totalDays/7).toFixed(1)],['Total months',(y*12+m+(d/30)).toFixed(1)]];
out.innerHTML=stats.map(function(x){return '<div class=\"stat\"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('')+
(sign<0?'<p class=\"muted\">End date is before start date, showing the gap.</p>':'');}
function shift(){var a=parseD('d3');var out=document.getElementById('out2');
if(!a){out.textContent='';return;}
var amt=(parseInt(document.getElementById('amt').value)||0)*parseInt(document.getElementById('dir').value);
var unit=document.getElementById('unit').value;var r=new Date(a);
if(unit==='days')r.setDate(r.getDate()+amt);
if(unit==='weeks')r.setDate(r.getDate()+amt*7);
if(unit==='months')r.setMonth(r.getMonth()+amt);
if(unit==='years')r.setFullYear(r.getFullYear()+amt);
out.innerHTML='Result: <b>'+fmt(r)+'</b>';}
var today=new Date();function iso(d){return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');}
document.getElementById('d1').value=iso(today);
document.getElementById('d2').value=iso(new Date(today.getFullYear()+1,today.getMonth(),today.getDate()));
document.getElementById('d3').value=iso(today);
['d1','d2'].forEach(function(id){document.getElementById(id).oninput=diff;});
['d3','amt','unit','dir'].forEach(function(id){document.getElementById(id).oninput=shift;});
diff();shift();""",
[("Does it count both start and end days?","It counts the exact gap. From Monday to Tuesday is 1 day. Add 1 if you need an inclusive count.")])
T("scientific-calculator","Scientific Calculator","Calculators","calc","Trig, logs, powers and roots with a full keypad and history.",
"Use a free scientific calculator online: sin, cos, tan, logarithms, powers, roots and factorial, with degrees/radians toggle and calculation history. Type expressions or tap the keypad.",
["Degrees and radians","History of results","Keyboard friendly"],
'<input class="calc-display" id="disp" value="" placeholder="0" autocomplete="off"><div class="row"><button class="btn ghost" id="deg">DEG</button><button class="btn ghost" id="clearHist">Clear History</button></div><div class="calc-keys" id="keys"></div><div class="result" id="hist"></div>',
"""var DEG=true,history=[];
function tokenize(s){var toks=[],i=0;s=s.replace(/\\s+/g,'');
while(i<s.length){var ch=s[i];
if(/[0-9.]/.test(ch)){var j=i;while(j<s.length&&/[0-9.]/.test(s[j]))j++;
toks.push({t:'num',v:parseFloat(s.slice(i,j))});i=j;}
else if(/[a-zA-Z]/.test(ch)){var j2=i;while(j2<s.length&&/[a-zA-Z]/.test(s[j2]))j2++;
toks.push({t:'name',v:s.slice(i,j2).toLowerCase()});i=j2;}
else if('+-*/%^(),!'.indexOf(ch)>-1){toks.push({t:ch});i++;}
else throw new Error('Unexpected character: '+ch);}
return toks;}
function evaluate(s){var toks=tokenize(s),pos=0;
function peek(){return toks[pos];}function next(){return toks[pos++];}
function expect(t){if(!peek()||peek().t!==t)throw new Error('Expected '+t);pos++;}
function parseExpr(){var v=parseTerm();
while(peek()&&(peek().t==='+'||peek().t==='-')){var op=next().t;var r=parseTerm();v=op==='+'?v+r:v-r;}
return v;}
function parseTerm(){var v=parseFactor();
while(peek()&&(peek().t==='*'||peek().t==='/'||peek().t==='%')){var op=next().t;var r=parseFactor();
v=op==='*'?v*r:op==='/'?v/r:v%r;}
return v;}
function parseFactor(){var v=parseUnary();
if(peek()&&peek().t==='^'){next();v=Math.pow(v,parseFactor());}
return v;}
function parseUnary(){if(peek()&&peek().t==='-'){next();return -parseUnary();}
if(peek()&&peek().t==='+'){next();return parseUnary();}
return parsePostfix();}
function fact(n){if(n<0||Math.floor(n)!==n)throw new Error('Factorial needs a whole number 0 or more');
var r=1;for(var i=2;i<=n;i++)r*=i;return r;}
function parsePostfix(){var v=parseAtom();
while(peek()&&peek().t==='!'){next();v=fact(v);}
return v;}
function ang(x){return DEG?x*Math.PI/180:x;}
function unAng(x){return DEG?x*180/Math.PI:x;}
var FUNCS={sin:function(x){return Math.sin(ang(x));},cos:function(x){return Math.cos(ang(x));},
tan:function(x){return Math.tan(ang(x));},asin:function(x){return unAng(Math.asin(x));},
acos:function(x){return unAng(Math.acos(x));},atan:function(x){return unAng(Math.atan(x));},
ln:function(x){return Math.log(x);},log:function(x){return Math.log10(x);},
sqrt:function(x){return Math.sqrt(x);},abs:function(x){return Math.abs(x);},
exp:function(x){return Math.exp(x);}};
function parseAtom(){var tk=next();if(!tk)throw new Error('Incomplete expression');
if(tk.t==='num')return tk.v;
if(tk.t==='('){var v=parseExpr();expect(')');return v;}
if(tk.t==='name'){if(tk.v==='pi')return Math.PI;if(tk.v==='e')return Math.E;
if(FUNCS[tk.v]){expect('(');var arg=parseExpr();expect(')');return FUNCS[tk.v](arg);}
throw new Error('Unknown name: '+tk.v);}
throw new Error('Unexpected: '+tk.t);}
var result=parseExpr();
if(pos<toks.length)throw new Error('Extra characters at the end');
return result;}
var disp=document.getElementById('disp');
function showHist(){document.getElementById('hist').innerHTML=history.length?
'<b>History</b><br>'+history.map(function(h){return h;}).join('<br>'):'';}
function equals(){var expr=disp.value.trim();if(!expr)return;
try{var r=evaluate(expr);var txt=String(Math.round(r*1e12)/1e12);
history.unshift(expr+' = <b>'+txt+'</b>');history=history.slice(0,10);showHist();disp.value=txt;}
catch(e){toast('Error: '+e.message);}}
var KEYS=['sin(','cos(','tan(','ln(','log(','7','8','9','/','sqrt(','4','5','6','*','^','1','2','3','-','(', '0','.','%','+',')','pi','e','!','C','='];
var keysBox=document.getElementById('keys');
KEYS.forEach(function(k){var b=document.createElement('button');b.textContent=k;
if('+-*/%^'.indexOf(k)>-1&&k.length===1)b.className='op';
if(k==='=')b.className='eq';
b.onclick=function(){if(k==='=')equals();
else if(k==='C'){disp.value='';}
else{disp.value+=k;}disp.focus();};
keysBox.appendChild(b);});
disp.addEventListener('keydown',function(e){if(e.key==='Enter')equals();});
document.getElementById('deg').onclick=function(){DEG=!DEG;this.textContent=DEG?'DEG':'RAD';toast(DEG?'Degrees mode':'Radians mode');};
document.getElementById('clearHist').onclick=function(){history=[];showHist();};""",
[("How do I calculate sin 30 degrees?","Keep DEG mode on and type sin(30), then press equals. The answer is 0.5."),("What does ^ mean?","Power. 2^10 means 2 to the power 10, which is 1024.")])
T("currency-converter","Currency Converter","Calculators","calc","Convert USD, PKR, EUR, GBP and 150+ currencies with live rates.",
"Convert currencies online for free with live exchange rates: US Dollar, Pakistani Rupee, Euro, Pound, Dirham, Riyal and more. Rates update daily and the rate date is always shown.",
["Live daily rates","PKR, USD, EUR, GBP, AED, SAR","Rate date always shown"],
'<div class="cols"><div><label class="f">Amount</label><input type="number" id="amt" value="100" min="0" step="any"></div><div><label class="f">From</label><select id="from"></select></div></div><div class="row"><button class="btn ghost" id="swap">⇅ Swap</button></div><label class="f">To</label><select id="to"></select><div class="stats" id="out"></div><div class="result" id="rate"></div><div class="result" id="popular"></div>',
"""var CURR={USD:'US Dollar',PKR:'Pakistani Rupee',EUR:'Euro',GBP:'British Pound',AED:'UAE Dirham',SAR:'Saudi Riyal',INR:'Indian Rupee',BDT:'Bangladeshi Taka',CNY:'Chinese Yuan',JPY:'Japanese Yen',CAD:'Canadian Dollar',AUD:'Australian Dollar',CHF:'Swiss Franc',QAR:'Qatari Riyal',KWD:'Kuwaiti Dinar',OMR:'Omani Rial',BHD:'Bahraini Dinar',MYR:'Malaysian Ringgit',SGD:'Singapore Dollar',TRY:'Turkish Lira',ZAR:'South African Rand',NZD:'New Zealand Dollar',KRW:'South Korean Won',THB:'Thai Baht',IDR:'Indonesian Rupiah',PHP:'Philippine Peso',LKR:'Sri Lankan Rupee',NPR:'Nepalese Rupee',AFN:'Afghan Afghani',RUB:'Russian Ruble'};
var FALLBACK={USD:1,PKR:276.51,EUR:0.9334,GBP:0.7825,AED:3.6725,SAR:3.75,INR:92.39,BDT:122.5,CNY:7.18,JPY:155.2,CAD:1.4,AUD:1.53,CHF:0.885,QAR:3.64,KWD:0.308,OMR:0.385,BHD:0.376,MYR:4.42,SGD:1.34,TRY:34.9,ZAR:18.1,NZD:1.69,KRW:1395,THB:34.6,IDR:15900,PHP:58.9,LKR:296,NPR:147.8,AFN:66.5,RUB:98.5};
var rates=null,rateDate='saved rates (18 Dec 2026), live fetch failed';
function fillSelect(id,sel){var el=document.getElementById(id);
Object.keys(CURR).forEach(function(c){var o=document.createElement('option');o.value=c;
o.textContent=c+' - '+CURR[c];if(c===sel)o.selected=true;el.appendChild(o);});}
fillSelect('from','USD');fillSelect('to','PKR');
function convert(){if(!rates)return;
var amt=parseFloat(document.getElementById('amt').value)||0;
var f=document.getElementById('from').value,t=document.getElementById('to').value;
var r=rates[t]/rates[f];var res=amt*r;
document.getElementById('out').innerHTML='<div class=\"stat\"><b>'+res.toLocaleString(undefined,{maximumFractionDigits:2})+' '+t+'</b><span>'+amt.toLocaleString()+' '+f+'</span></div>';
document.getElementById('rate').innerHTML='1 '+f+' = <b>'+r.toLocaleString(undefined,{maximumFractionDigits:6})+' '+t+'</b><br>1 '+t+' = '+(1/r).toLocaleString(undefined,{maximumFractionDigits:6})+' '+f+'<br><span class=\"muted\">Rates: '+rateDate+'. For guidance only, banks and exchanges may differ.</span>';
var pops=['PKR','USD','EUR','GBP','AED','SAR'];
document.getElementById('popular').innerHTML='<b>'+amt.toLocaleString()+' '+f+' in popular currencies</b><br>'+
pops.filter(function(c){return c!==f;}).map(function(c){
return c+': <b>'+(amt*rates[c]/rates[f]).toLocaleString(undefined,{maximumFractionDigits:2})+'</b>';}).join(' · ');}
['amt','from','to'].forEach(function(id){document.getElementById(id).addEventListener('input',convert);});
document.getElementById('swap').onclick=function(){var f=document.getElementById('from'),t=document.getElementById('to');
var v=f.value;f.value=t.value;t.value=v;convert();};
function useRates(r,date){rates=r;rateDate=date;convert();}
try{var cached=JSON.parse(localStorage.getItem('tn-rates')||'null');
if(cached&&Date.now()-cached.at<12*3600*1000)useRates(cached.rates,cached.date);}catch(e){}
fetch('https://open.er-api.com/v6/latest/USD').then(function(res){return res.json();}).then(function(d){
if(d&&d.rates){var date='live, updated '+d.time_last_update_utc;
useRates(d.rates,date);
try{localStorage.setItem('tn-rates',JSON.stringify({rates:d.rates,date:date,at:Date.now()}));}catch(e){}}
else if(!rates)useRates(FALLBACK,rateDate);
}).catch(function(){if(!rates)useRates(FALLBACK,rateDate);});""",
[("Where do rates come from?","A free exchange-rate service updated daily. The update date is shown under every result, and saved rates are used if you are offline."),("Is this the bank rate?","No, it is the mid-market rate. Banks and money changers add their own margin.")])
T("html-entity-converter","HTML Entity Converter","Developer Tools","code","Encode text to HTML entities or decode entities back to text.",
"Encode and decode HTML entities online for free: turn <, >, & and special characters into safe entities like &amp;lt;, or decode entities back into readable text.",
["Encode and decode","Numeric entity option","One-click copy"],
'<label class="f">Input</label><textarea id="t" placeholder="Paste text or HTML entities..."><p>Tom & Jerry © 2026</p></textarea><div class="checks"><label><input type="checkbox" id="numeric"> Encode all non-ASCII as numeric entities</label></div><div class="row"><button class="btn" id="enc">Encode</button><button class="btn ghost" id="dec">Decode</button><button class="btn ghost" id="copy">Copy Result</button></div><label class="f">Result</label><textarea id="o" readonly></textarea>',
"""var NAMED={'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'};
function encodeEntities(s,numeric){return Array.from(s).map(function(ch){
if(NAMED[ch])return NAMED[ch];
var c=ch.codePointAt(0);
if(numeric&&c>127)return '&#'+c+';';
return ch;}).join('');}
function decodeEntities(s){var ta=document.createElement('textarea');ta.innerHTML=s;return ta.value;}
document.getElementById('enc').onclick=function(){
document.getElementById('o').value=encodeEntities(document.getElementById('t').value,document.getElementById('numeric').checked);};
document.getElementById('dec').onclick=function(){
document.getElementById('o').value=decodeEntities(document.getElementById('t').value);};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('enc').click();""",
[("When do I need HTML entities?","When showing code or special characters inside a web page, so the browser displays them instead of treating them as HTML.")])
T("css-minifier","CSS Minifier","Developer Tools","code","Minify CSS safely and see exactly how much size you save.",
"Minify CSS online for free: remove comments and extra whitespace, keep calc() and strings safe, and see original versus minified size with percentage saved.",
["Safe with calc() and strings","Size saving shown","Copy or download"],
'<label class="f">Your CSS</label><textarea id="t" style="min-height:220px" placeholder="Paste CSS here...">/* Header styles */\n.header {\n  background : #5b4bdb ;\n  padding : 20px 0px ;\n  width : calc(100% - 40px) ;\n}\n.header a { color : #ffffff ; text-decoration : none ; }</textarea><div class="row"><button class="btn" id="go">Minify CSS</button><button class="btn ghost" id="copy">Copy</button><button class="btn ghost" id="dl">Download .min.css</button></div><div class="stats" id="stats"></div><label class="f">Minified CSS</label><textarea id="o" readonly style="min-height:160px"></textarea>',
"""function minifyCSS(css){var strings=[];var s=css.replace(/\"(?:\\\\.|[^\"\\\\])*\"|'(?:\\\\.|[^'\\\\])*'/g,function(m){
strings.push(m);return '\\u0001'+(strings.length-1)+'\\u0001';});
s=s.replace(/\\/\\*[\\s\\S]*?\\*\\//g,'');
s=s.replace(/\\s+/g,' ');
s=s.replace(/\\s*([{}:;,>~+])\\s*/g,'$1');
s=s.replace(/;}/g,'}');
s=s.replace(/\\b0(px|em|rem|%|vh|vw|s|ms)\\b/g,'0');
s=s.replace(/\\s+!important/g,'!important');
s=s.trim();
s=s.replace(/\\u0001(\\d+)\\u0001/g,function(m,i){return strings[+i];});
return s;}
function run(){var src=document.getElementById('t').value;var out=minifyCSS(src);
document.getElementById('o').value=out;
var saved=src.length?Math.round((1-out.length/src.length)*100):0;
document.getElementById('stats').innerHTML=[['Original',fmtBytes(src.length)],['Minified',fmtBytes(out.length)],['Saved',saved+'%']]
.map(function(x){return '<div class=\"stat\"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('');}
document.getElementById('go').onclick=run;
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('dl').onclick=function(){downloadBlob(new Blob([document.getElementById('o').value],{type:'text/css'}),'style.min.css')};
run();""",
[("Is minified CSS safe?","Comments and whitespace are removed while strings and calc() spacing are preserved. Always keep your original file.")])
T("javascript-minifier","JavaScript Minifier","Developer Tools","code","Conservatively minify JavaScript and verify it still parses.",
"Minify JavaScript online for free with a conservative, safe approach: comments and blank lines removed, line structure kept so nothing breaks, and the result is parse-checked before you download.",
["Conservative and safe","Parse check included","Size saving shown"],
'<label class="f">Your JavaScript</label><textarea id="t" style="min-height:220px" placeholder="Paste JavaScript here...">// Greet the user\nfunction greet(name) {\n    const message = "Hello, " + name;\n\n    return message;\n}\n\nconsole.log(greet("World"));</textarea><div class="row"><button class="btn" id="go">Minify JavaScript</button><button class="btn ghost" id="copy">Copy</button><button class="btn ghost" id="dl">Download .min.js</button></div><div class="stats" id="stats"></div><div class="result" id="check"></div><label class="f">Minified JavaScript</label><textarea id="o" readonly style="min-height:160px"></textarea><p class="muted">This is a conservative minifier: it removes comments, blank lines and indentation but keeps line breaks, so automatic semicolon behaviour cannot break your code. For maximum compression use a build tool like Terser.</p>',
"""function minifyJS(src){var out='',i=0,n=src.length;
while(i<n){var ch=src[i],nx=src[i+1];
if(ch==='/'&&nx==='/'){while(i<n&&src[i]!=='\\n')i++;}
else if(ch==='/'&&nx==='*'){i+=2;while(i<n&&!(src[i]==='*'&&src[i+1]==='/')){if(src[i]==='\\n')out+='\\n';i++;}i+=2;}
else if(ch==='\"'||ch===\"'\"||ch==='`'){var q=ch;out+=ch;i++;
while(i<n){out+=src[i];if(src[i]==='\\\\'){i++;if(i<n)out+=src[i];}
else if(src[i]===q){i++;break;}i++;}}
else{out+=ch;i++;}}
out=out.split('\\n').map(function(l){return l.replace(/\\s+$/,'').replace(/^\\s+/,'');})
.filter(function(l){return l.length>0;}).join('\\n');
return out;}
function run(){var src=document.getElementById('t').value;var out=minifyJS(src);
document.getElementById('o').value=out;
var saved=src.length?Math.round((1-out.length/src.length)*100):0;
document.getElementById('stats').innerHTML=[['Original',fmtBytes(src.length)],['Minified',fmtBytes(out.length)],['Saved',saved+'%']]
.map(function(x){return '<div class=\"stat\"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('');
try{new Function(out);document.getElementById('check').innerHTML='<div class=\"okbox\">✓ Parse check passed: the minified code is valid JavaScript.</div>';}
catch(e){document.getElementById('check').innerHTML='<div class=\"errbox\">⚠ Parse check failed: '+e.message+'. Keep your original code.</div>';}}
document.getElementById('go').onclick=run;
document.getElementById('copy').onclick=function(){copyText(document.getElementById('o').value)};
document.getElementById('dl').onclick=function(){downloadBlob(new Blob([document.getElementById('o').value],{type:'text/javascript'}),'script.min.js')};
run();""",
[("Why is the saving smaller than other minifiers?","Safety first: line breaks are kept so automatic semicolon insertion cannot change behaviour, and variable names are never renamed.")])
T("json-validator","JSON Validator","Developer Tools","code","Validate JSON, find the exact error line, and browse the tree.",
"Validate JSON online for free: instant valid or invalid result, the exact line and column of any error, key and depth statistics, and a collapsible tree view of your data.",
["Exact error line and column","Collapsible tree view","Key and depth stats"],
'<label class="f">Your JSON</label><textarea id="t" style="min-height:220px" placeholder="Paste JSON here...">{\\n  "name": "ToolNest",\\n  "tools": 54,\\n  "free": true,\\n  "categories": ["PDF", "Image", "Text"]\\n}</textarea><div class="row"><button class="btn" id="go">Validate JSON</button><button class="btn ghost" id="pretty">Pretty Print</button><button class="btn ghost" id="copy">Copy</button></div><div id="msg"></div><div class="stats" id="stats"></div><div class="result tree" id="tree"></div>',
"""function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');}
function statsOf(v){var keys=0,depth=0;
function walk(x,d){depth=Math.max(depth,d);
if(Array.isArray(x))x.forEach(function(i){walk(i,d+1);});
else if(x&&typeof x==='object'){Object.keys(x).forEach(function(k){keys++;walk(x[k],d+1);});}}
walk(v,1);return {keys:keys,depth:depth};}
function treeHTML(v,key){var label=key!==undefined?'<b>'+esc(key)+'</b>: ':'';
if(Array.isArray(v)){if(!v.length)return label+'[]';
return '<details open><summary>'+label+'Array ('+v.length+')</summary>'+
v.map(function(i,idx){return treeHTML(i,idx);}).join('')+'</details>';}
if(v&&typeof v==='object'){var ks=Object.keys(v);if(!ks.length)return label+'{}';
return '<details open><summary>'+label+'Object ('+ks.length+' keys)</summary>'+
ks.map(function(k){return treeHTML(v[k],k);}).join('')+'</details>';}
return '<div>'+label+esc(JSON.stringify(v))+'</div>';}
function validate(){var s=document.getElementById('t').value;var msg=document.getElementById('msg');
try{var v=JSON.parse(s);var st=statsOf(v);
msg.innerHTML='<div class=\"okbox\">✓ Valid JSON</div>';
document.getElementById('stats').innerHTML=[['Type',Array.isArray(v)?'Array':typeof v],['Keys',st.keys],['Depth',st.depth],['Size',fmtBytes(s.length)]]
.map(function(x){return '<div class=\"stat\"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>';}).join('');
document.getElementById('tree').innerHTML=treeHTML(v);
return v;}
catch(e){var m=/position (\\d+)/.exec(e.message);var where='';
if(m){var pos=+m[1];var upto=s.slice(0,pos);var line=upto.split('\\n').length;
var col=pos-upto.lastIndexOf('\\n');where=' at line '+line+', column '+col;}
msg.innerHTML='<div class=\"errbox\">✕ Invalid JSON'+where+'<br>'+esc(e.message)+'</div>';
document.getElementById('stats').innerHTML='';document.getElementById('tree').innerHTML='';
return undefined;}}
document.getElementById('go').onclick=validate;
document.getElementById('pretty').onclick=function(){var v=validate();
if(v!==undefined)document.getElementById('t').value=JSON.stringify(v,null,2);};
document.getElementById('copy').onclick=function(){copyText(document.getElementById('t').value)};
validate();""",
[("How do I find the error?","The message shows the line and column where parsing failed. Common causes are trailing commas, single quotes and unquoted keys.")])

T("background-remover","AI Background Remover","Image Tools","image","Remove image backgrounds with real AI, free in your browser.",
"Remove backgrounds online for free with real AI that runs in your browser: transparent PNG, white or passport-blue background, custom color, gradient or your own image behind the subject. Your photo is never uploaded. First use downloads the AI model (about 40 MB Fast, 80 MB Quality), then it is cached.",
["Real AI, photo never uploaded","Transparent, color or image background","Perfect before passport photos"],
'<div class="drop" id="drop"><b>Drop an image here or click to choose</b><small>Or paste an image anywhere on this page. Person, product or pet photos work best.</small></div>\n<input type="file" id="files" accept="image/*" hidden>\n<div class="result" id="note"><b>Real AI, in your browser:</b> the first removal downloads the AI model (about 40 MB for Fast, 80 MB for Quality) and can take a minute on slow connections. After that it is cached and much faster. Your photo is never uploaded. <a href="passport-photo-maker.html">Tip: clean the photo here, then make a passport photo.</a></div>\n<div class="cols"><div><label class="f" for="model">AI model</label><select id="model"><option value="isnet_quint8">Fast (about 40 MB, best for phones)</option><option value="isnet_fp16">Quality (about 80 MB, better hair edges)</option></select></div>\n<div><label class="f" for="bgmode">New background</label><select id="bgmode"><option value="transparent">Transparent</option><option value="white">White</option><option value="blue">Passport blue</option><option value="color">Custom color</option><option value="gradient">Gradient</option><option value="image">My image</option></select></div></div>\n<div class="cols"><div><label class="f" for="bgcolor">Custom color</label><input type="color" id="bgcolor" value="#7c3aed" style="height:48px"></div>\n<div><label class="f" for="bgfile">Background image</label><input type="file" id="bgfile" accept="image/*"></div></div>\n<div class="compare" id="compare" style="display:none"><img id="beforeImg" alt="Original image"><div class="compare-after checker"><img id="afterImg" alt="Background removed result"></div><input type="range" id="cmp" min="0" max="100" value="50" aria-label="Before after comparison slider"><span class="cmp-tag left">Before</span><span class="cmp-tag right">After</span></div>\n<div class="result" id="out" aria-live="polite">Choose an image to start.</div>\n<div class="row"><button class="btn" id="go">Remove Background</button><button class="btn ghost" id="sample">Try Sample Image</button><button class="btn ghost" id="cancel" style="display:none">Cancel</button></div>\n<div class="row"><button class="btn" id="dlPng" disabled>Download PNG</button><button class="btn ghost" id="dlJpg" disabled>Download JPG</button><button class="btn ghost" id="copyImg" disabled>Copy Image</button><button class="btn ghost" id="reset">Reset</button></div>\n',
"var file=null,cutout=null,bgImg=null,cancelled=false,origUrl=null;\nvar drop=document.getElementById('drop'),inp=document.getElementById('files'),out=document.getElementById('out');\nfunction setFile(f){if(!f)return;if(!/^image\\//.test(f.type)){toast('Please choose an image file');return;}\nfile=f;cutout=null;if(origUrl)URL.revokeObjectURL(origUrl);origUrl=URL.createObjectURL(f);\ndocument.getElementById('beforeImg').src=origUrl;document.getElementById('afterImg').removeAttribute('src');\ndocument.getElementById('compare').style.display='block';setCmp(50);\nout.innerHTML='<b>'+f.name+'</b> ('+fmtBytes(f.size)+') ready. Press Remove Background.';\n['dlPng','dlJpg','copyImg'].forEach(function(id){document.getElementById(id).disabled=true;});}\ndrop.onclick=function(){inp.click();};\ninp.onchange=function(){setFile(inp.files[0]);};\ndrop.ondragover=function(e){e.preventDefault();drop.classList.add('over');};\ndrop.ondragleave=function(){drop.classList.remove('over');};\ndrop.ondrop=function(e){e.preventDefault();drop.classList.remove('over');setFile(e.dataTransfer.files[0]);};\ndocument.addEventListener('paste',function(e){var it=[].slice.call(e.clipboardData.items||[]).find(function(i){return i.type.indexOf('image')===0;});if(it)setFile(it.getAsFile());});\nfunction setCmp(v){document.querySelector('.compare-after').style.clipPath='inset(0 0 0 '+v+'%)';}\ndocument.getElementById('cmp').oninput=function(){setCmp(this.value);};\ndocument.getElementById('bgfile').onchange=function(){var f=this.files[0];if(!f)return;var i=new Image();i.onload=function(){bgImg=i;if(cutout)showResult();toast('Background image ready');};i.src=URL.createObjectURL(f);};\n['bgmode','bgcolor'].forEach(function(id){document.getElementById(id).oninput=function(){if(cutout)showResult();};});\nasync function shrink(f,max){var bmp=await createImageBitmap(f);if(Math.max(bmp.width,bmp.height)<=max)return f;\nvar k=max/Math.max(bmp.width,bmp.height);var c=document.createElement('canvas');c.width=Math.round(bmp.width*k);c.height=Math.round(bmp.height*k);\nc.getContext('2d').drawImage(bmp,0,0,c.width,c.height);\nreturn await new Promise(function(r){c.toBlob(r,'image/png');});}\ndocument.getElementById('sample').onclick=function(){var c=document.createElement('canvas');c.width=800;c.height=600;var x=c.getContext('2d');\nvar g=x.createLinearGradient(0,0,0,600);g.addColorStop(0,'#7dd3fc');g.addColorStop(1,'#fef3c7');x.fillStyle=g;x.fillRect(0,0,800,600);\nx.fillStyle='#f59e0b';x.beginPath();x.arc(680,100,55,0,7);x.fill();x.fillStyle='#16a34a';x.fillRect(0,470,800,130);\nx.fillStyle='#334155';x.beginPath();x.arc(400,240,85,0,7);x.fill();x.fillStyle='#fbbf24';x.beginPath();x.arc(400,225,62,0,7);x.fill();\nx.fillStyle='#7c3aed';x.beginPath();x.moveTo(300,520);x.quadraticCurveTo(400,300,500,520);x.closePath();x.fill();\nc.toBlob(function(b){setFile(new File([b],'sample.png',{type:'image/png'}));toast('Sample loaded, press Remove Background');},'image/png');};\ndocument.getElementById('cancel').onclick=function(){cancelled=true;out.textContent='Cancelling... the current step will finish and the result will be discarded.';};\ndocument.getElementById('go').onclick=async function(){if(!file){toast('Choose an image first');return;}\ncancelled=false;var go=this;go.disabled=true;document.getElementById('cancel').style.display='';\ntry{out.innerHTML='Loading AI model... first time downloads about '+(document.getElementById('model').value==='isnet_fp16'?'80':'40')+' MB, please keep this tab open.';\nvar mod=await import('https://cdn.jsdelivr.net/npm/@imgly/background-removal@1.7.0/+esm');\nvar removeBackground=mod.removeBackground||mod.default;\nvar input=await shrink(file,2560);\nvar blob=await removeBackground(input,{model:document.getElementById('model').value,\npublicPath:'https://staticimgly.com/@imgly/background-removal-data/1.7.0/dist/',\nprogress:function(key,cur,total){if(total>0)tnProgress(out,cur/total*100,'Downloading AI model: '+Math.round(cur/total*100)+'%');else out.textContent='AI is removing the background...';},\noutput:{format:'image/png',quality:1,type:'foreground'}});\nif(cancelled){out.textContent='Cancelled. Your image is unchanged.';return;}\ncutout=await createImageBitmap(blob);showResult();\nout.innerHTML='<b>Done.</b> Drag the slider to compare. Result: '+cutout.width+' x '+cutout.height+' px.';\n['dlPng','dlJpg','copyImg'].forEach(function(id){document.getElementById(id).disabled=false;});\n}catch(e){out.innerHTML='<b>Background removal failed.</b> '+(e&&e.message?e.message:e)+'<br>Check your connection and press Remove Background to retry. A smaller image or the Fast model helps on phones.';}\ngo.disabled=false;document.getElementById('cancel').style.display='none';};\nfunction compose(){var c=document.createElement('canvas');c.width=cutout.width;c.height=cutout.height;var x=c.getContext('2d');\nvar mode=document.getElementById('bgmode').value;\nif(mode==='white'||mode==='blue'||mode==='color'){x.fillStyle=mode==='white'?'#ffffff':mode==='blue'?'#dbeafe':document.getElementById('bgcolor').value;x.fillRect(0,0,c.width,c.height);}\nelse if(mode==='gradient'){var g=x.createLinearGradient(0,0,c.width,c.height);g.addColorStop(0,'#7c3aed');g.addColorStop(1,'#fb7185');x.fillStyle=g;x.fillRect(0,0,c.width,c.height);}\nelse if(mode==='image'&&bgImg){var k=Math.max(c.width/bgImg.naturalWidth,c.height/bgImg.naturalHeight);var w=bgImg.naturalWidth*k,h=bgImg.naturalHeight*k;x.drawImage(bgImg,(c.width-w)/2,(c.height-h)/2,w,h);}\nx.drawImage(cutout,0,0);return c;}\nfunction showResult(){compose().toBlob(function(b){document.getElementById('afterImg').src=URL.createObjectURL(b);},'image/png');}\ndocument.getElementById('dlPng').onclick=function(){if(cutout)compose().toBlob(function(b){downloadBlob(b,'background-removed.png');},'image/png');};\ndocument.getElementById('dlJpg').onclick=function(){if(!cutout)return;var c=compose();if(document.getElementById('bgmode').value==='transparent'){var x=c.getContext('2d');x.globalCompositeOperation='destination-over';x.fillStyle='#ffffff';x.fillRect(0,0,c.width,c.height);}\nc.toBlob(function(b){downloadBlob(b,'background-removed.jpg');},'image/jpeg',0.95);};\ndocument.getElementById('copyImg').onclick=function(){if(!cutout)return;compose().toBlob(async function(b){try{await navigator.clipboard.write([new ClipboardItem({'image/png':b})]);toast('Image copied');}catch(e){toast('Copy not supported here, download instead');}},'image/png');};\ndocument.getElementById('reset').onclick=function(){file=null;cutout=null;inp.value='';document.getElementById('compare').style.display='none';out.textContent='Choose an image to start.';['dlPng','dlJpg','copyImg'].forEach(function(id){document.getElementById(id).disabled=true;});};\n",
[("Is this real AI background removal?","Yes. An ISNet segmentation model runs in your browser through ONNX. Your photo is processed on your device and never uploaded."),
("Why does the first removal take time?","The AI model downloads once, about 40 MB for Fast or 80 MB for Quality, and is then cached by your browser. Later removals start much faster."),
("Can I use it for passport photos?","Yes. Remove the background, choose white or passport blue, download, then use the Passport Photo Maker for the exact size and print sheet."),
("Fast or Quality model?","Fast is best for phones and slow connections. Quality is larger and usually cleaner around hair.")])
T("image-enhancement","Image Enhancement","Image Tools","image","Enhance photos with auto fix, presets, adjustments and AI upscale.",
"Enhance images online for free: one-click Auto Enhance, presets, brightness, contrast, saturation, sharpness, denoise, clarity and more, plus classic 2x upscale and a real AI ESRGAN 2x upscale that runs in your browser. Before and after slider, batch download, no upload.",
["Auto Enhance and 8 presets","13 pro adjustments with undo","Real AI 2x upscale, in-browser"],
'<div class="drop" id="drop"><b>Drop image(s) here or click to choose</b><small>Or paste an image. Multiple files = batch with the same settings.</small></div>\n<input type="file" id="files" accept="image/*" multiple hidden>\n<div class="result" id="note"><b>Honest note:</b> adjustments and classic 2x upscale are high-quality canvas processing, not magic. <b>AI Upscale</b> below uses a real ESRGAN model (UpscalerJS) in your browser: first use downloads about 2.4 MB (TensorFlow.js + model), then it is cached. On phones AI upscale can take a while, so it works in tiles with progress and cancel. Results vary by photo.</div>\n<div class="compare" id="compare" style="display:none"><img id="beforeImg" alt="Original image"><div class="compare-after"><canvas id="cv" aria-label="Enhanced image preview"></canvas></div><input type="range" id="cmp" min="0" max="100" value="50" aria-label="Before after comparison slider"><span class="cmp-tag left">Before</span><span class="cmp-tag right">After</span></div>\n<div class="result" id="out" aria-live="polite">Choose an image to start.</div>\n<div class="row"><button class="btn" id="auto">✨ Auto Enhance</button><button class="btn ghost" data-preset="vivid">Vivid</button><button class="btn ghost" data-preset="portrait">Portrait</button><button class="btn ghost" data-preset="landscape">Landscape</button><button class="btn ghost" data-preset="vintage">Vintage</button><button class="btn ghost" data-preset="bw">B&amp;W</button><button class="btn ghost" data-preset="warm">Warm</button><button class="btn ghost" data-preset="cool">Cool</button><button class="btn ghost" data-preset="hdr">HDR-ish</button></div>\n<div id="sliders" class="cols"></div>\n<div class="cols"><div><label class="f" for="crop">Quick crop</label><select id="crop"><option value="0">No crop</option><option value="1">Square 1:1</option><option value="1.333">4:3</option><option value="1.778">16:9</option><option value="0.5625">9:16</option></select></div>\n<div><label class="f" for="fmt">Download format</label><select id="fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div></div>\n<div class="cols"><div><label class="f" for="qual">Quality: <span id="qv">92</span>%</label><input type="range" id="qual" min="40" max="100" value="92"></div>\n<div><label class="f" for="scale">Export size</label><select id="scale"><option value="1">Original size</option><option value="2">Classic 2x upscale (smooth + sharpen)</option></select></div></div>\n<div class="row"><button class="btn ghost" id="rotL">Rotate Left</button><button class="btn ghost" id="rotR">Rotate Right</button><button class="btn ghost" id="flipH">Flip Horizontal</button><button class="btn ghost" id="flipV">Flip Vertical</button><button class="btn ghost" id="undo">Undo</button><button class="btn ghost" id="redo">Redo</button><button class="btn ghost" id="reset">Reset</button></div>\n<div class="row"><button class="btn" id="aiGo">🤖 AI Upscale 2x (ESRGAN)</button><button class="btn ghost" id="aiCancel" style="display:none">Cancel AI</button></div>\n<div class="row"><button class="btn" id="dl" disabled>Download Enhanced</button><button class="btn ghost" id="copyImg" disabled>Copy Image</button><button class="btn ghost" id="batch" disabled>Batch Download All</button></div>\n',
'var ADJ=[[\'brightness\',\'Brightness\',-100,100,0],[\'contrast\',\'Contrast\',-100,100,0],[\'saturation\',\'Saturation\',-100,100,0],[\'vibrance\',\'Vibrance\',-100,100,0],[\'sharpness\',\'Sharpness\',0,100,0],[\'denoise\',\'Denoise (soft blend)\',0,100,0],[\'gamma\',\'Gamma\',-100,100,0],[\'temperature\',\'Temperature\',-100,100,0],[\'tint\',\'Tint\',-100,100,0],[\'highlights\',\'Highlights\',-100,100,0],[\'shadows\',\'Shadows\',-100,100,0],[\'clarity\',\'Clarity\',-100,100,0],[\'hue\',\'Hue\',-180,180,0]];\nvar S={},files=[],img=null,rot=0,flipX=1,flipY=1,undoStack=[],redoStack=[],aiCanvas=null,aiCancelled=false;\nADJ.forEach(function(a){S[a[0]]=a[4];});\nvar sliders=document.getElementById(\'sliders\');\nADJ.forEach(function(a){var d=document.createElement(\'div\');\nd.innerHTML=\'<label class="f" for="s-\'+a[0]+\'">\'+a[1]+\': <span id="v-\'+a[0]+\'">\'+a[4]+\'</span></label><input type="range" id="s-\'+a[0]+\'" min="\'+a[2]+\'" max="\'+a[3]+\'" value="\'+a[4]+\'">\';\nsliders.appendChild(d);\nd.querySelector(\'input\').addEventListener(\'input\',function(){S[a[0]]=+this.value;document.getElementById(\'v-\'+a[0]).textContent=this.value;aiCanvas=null;render();});\nd.querySelector(\'input\').addEventListener(\'change\',pushUndo);});\nfunction snapshot(){return JSON.stringify({S:S,rot:rot,flipX:flipX,flipY:flipY,crop:document.getElementById(\'crop\').value});}\nfunction restore(j){var o=JSON.parse(j);S=o.S;rot=o.rot;flipX=o.flipX;flipY=o.flipY;document.getElementById(\'crop\').value=o.crop;\nADJ.forEach(function(a){document.getElementById(\'s-\'+a[0]).value=S[a[0]];document.getElementById(\'v-\'+a[0]).textContent=S[a[0]];});aiCanvas=null;render();}\nfunction pushUndo(){undoStack.push(snapshot());if(undoStack.length>40)undoStack.shift();redoStack=[];}\ndocument.getElementById(\'undo\').onclick=function(){if(undoStack.length<2){toast(\'Nothing to undo\');return;}redoStack.push(undoStack.pop());restore(undoStack[undoStack.length-1]);};\ndocument.getElementById(\'redo\').onclick=function(){if(!redoStack.length){toast(\'Nothing to redo\');return;}var j=redoStack.pop();undoStack.push(j);restore(j);};\nvar drop=document.getElementById(\'drop\'),inp=document.getElementById(\'files\'),out=document.getElementById(\'out\');\nfunction loadFiles(list){files=[].slice.call(list).filter(function(f){return /^image\\//.test(f.type);});\nif(!files.length){toast(\'Choose image files\');return;}\nvar i=new Image();i.onload=function(){img=i;aiCanvas=null;undoStack=[];pushUndo();\ndocument.getElementById(\'beforeImg\').src=i.src;document.getElementById(\'compare\').style.display=\'block\';setCmp(50);render();\nout.innerHTML=\'<b>\'+files[0].name+\'</b> \'+i.naturalWidth+\' x \'+i.naturalHeight+\' px\'+(files.length>1?\' + \'+(files.length-1)+\' more for batch\':\'\')+\'. Adjust or press Auto Enhance.\';\n[\'dl\',\'copyImg\'].forEach(function(id){document.getElementById(id).disabled=false;});\ndocument.getElementById(\'batch\').disabled=files.length<2;};\ni.src=URL.createObjectURL(files[0]);}\ndrop.onclick=function(){inp.click();};inp.onchange=function(){loadFiles(inp.files);};\ndrop.ondragover=function(e){e.preventDefault();drop.classList.add(\'over\');};\ndrop.ondragleave=function(){drop.classList.remove(\'over\');};\ndrop.ondrop=function(e){e.preventDefault();drop.classList.remove(\'over\');loadFiles(e.dataTransfer.files);};\ndocument.addEventListener(\'paste\',function(e){var it=[].slice.call(e.clipboardData.items||[]).find(function(x){return x.type.indexOf(\'image\')===0;});if(it)loadFiles([it.getAsFile()]);});\nfunction setCmp(v){document.querySelector(\'.compare-after\').style.clipPath=\'inset(0 0 0 \'+v+\'%)\';}\ndocument.getElementById(\'cmp\').oninput=function(){setCmp(this.value);};\nfunction clamp(v){return v<0?0:v>255?255:v;}\nfunction process(srcCanvas){var c=document.createElement(\'canvas\');c.width=srcCanvas.width;c.height=srcCanvas.height;\nvar x=c.getContext(\'2d\');x.drawImage(srcCanvas,0,0);\nvar id=x.getImageData(0,0,c.width,c.height),d=id.data;\nvar blurC=document.createElement(\'canvas\');blurC.width=c.width;blurC.height=c.height;var bx=blurC.getContext(\'2d\');\nbx.filter=\'blur(2px)\';bx.drawImage(srcCanvas,0,0);var bd=bx.getImageData(0,0,c.width,c.height).data;\nvar blur2=document.createElement(\'canvas\');blur2.width=c.width;blur2.height=c.height;var b2=blur2.getContext(\'2d\');\nb2.filter=\'blur(10px)\';b2.drawImage(srcCanvas,0,0);var cd=b2.getImageData(0,0,c.width,c.height).data;\nvar br=S.brightness*1.2,con=1+S.contrast/100,sat=1+S.saturation/100,vib=S.vibrance/100;\nvar gam=Math.pow(2,-S.gamma/60),temp=S.temperature*0.5,tint=S.tint*0.35;\nvar hi=S.highlights/100,sh=S.shadows/100,hue=S.hue*Math.PI/180;\nvar cosH=Math.cos(hue),sinH=Math.sin(hue);\nvar sharp=S.sharpness/100*1.4,den=S.denoise/100*0.75,clar=S.clarity/100*0.9;\nfor(var i=0;i<d.length;i+=4){var r=d[i],g=d[i+1],b=d[i+2];\nif(den>0){r+=(bd[i]-r)*den;g+=(bd[i+1]-g)*den;b+=(bd[i+2]-b)*den;}\nif(sharp>0){r+=(d[i]-bd[i])*sharp;g+=(d[i+1]-bd[i+1])*sharp;b+=(d[i+2]-bd[i+2])*sharp;}\nif(clar!==0){r+=(d[i]-cd[i])*clar;g+=(d[i+1]-cd[i+1])*clar;b+=(d[i+2]-cd[i+2])*clar;}\nr+=temp;b-=temp;g+=tint;r-=tint*0.4;b-=tint*0.4;\nr=(r-128)*con+128+br;g=(g-128)*con+128+br;b=(b-128)*con+128+br;\nvar lum=0.299*r+0.587*g+0.114*b;\nif(hi!==0){var hf=Math.max(0,(lum-128)/127);var ha=hi*55*hf*hf;r+=ha;g+=ha;b+=ha;}\nif(sh!==0){var sf=Math.max(0,(128-lum)/128);var sa=sh*55*sf*sf;r+=sa;g+=sa;b+=sa;}\nlum=0.299*r+0.587*g+0.114*b;\nvar mx=Math.max(r,g,b),mn=Math.min(r,g,b);\nvar vibF=1+vib*(1-(mx-mn)/255);\nvar sf2=sat*vibF;\nr=lum+(r-lum)*sf2;g=lum+(g-lum)*sf2;b=lum+(b-lum)*sf2;\nif(hue!==0){var nr=(0.299+0.701*cosH+0.168*sinH)*r+(0.587-0.587*cosH+0.330*sinH)*g+(0.114-0.114*cosH-0.500*sinH)*b;\nvar ng=(0.299-0.299*cosH-0.328*sinH)*r+(0.587+0.413*cosH+0.035*sinH)*g+(0.114-0.114*cosH+0.292*sinH)*b;\nvar nb=(0.299-0.300*cosH+1.250*sinH)*r+(0.587-0.588*cosH-1.050*sinH)*g+(0.114+0.886*cosH-0.203*sinH)*b;r=nr;g=ng;b=nb;}\nif(gam!==1){r=255*Math.pow(clamp(r)/255,gam);g=255*Math.pow(clamp(g)/255,gam);b=255*Math.pow(clamp(b)/255,gam);}\nd[i]=clamp(r);d[i+1]=clamp(g);d[i+2]=clamp(b);}\nx.putImageData(id,0,0);return c;}\nfunction baseCanvas(source,maxDim){var w=source.naturalWidth||source.width,h=source.naturalHeight||source.height;\nvar crop=+document.getElementById(\'crop\').value;var sx=0,sy=0,sw=w,sh=h;\nif(crop>0){if(w/h>crop){sw=h*crop;sx=(w-sw)/2;}else{sh=w/crop;sy=(h-sh)/2;}}\nvar dw=sw,dh=sh;if(rot%180!==0){dw=sh;dh=sw;}\nvar k=maxDim?Math.min(1,maxDim/Math.max(dw,dh)):1;\nvar c=document.createElement(\'canvas\');c.width=Math.round(dw*k);c.height=Math.round(dh*k);\nvar x=c.getContext(\'2d\');x.imageSmoothingEnabled=true;x.imageSmoothingQuality=\'high\';\nx.translate(c.width/2,c.height/2);x.rotate(rot*Math.PI/180);x.scale(flipX*k,flipY*k);\nx.drawImage(source,sx,sy,sw,sh,-sw/2,-sh/2,sw,sh);return c;}\nfunction render(){if(!img)return;var cv=document.getElementById(\'cv\');\nvar src=aiCanvas||process(baseCanvas(img,1400));\ncv.width=src.width;cv.height=src.height;cv.getContext(\'2d\').drawImage(src,0,0);}\ndocument.getElementById(\'crop\').onchange=function(){pushUndo();aiCanvas=null;render();};\ndocument.getElementById(\'qual\').oninput=function(){document.getElementById(\'qv\').textContent=this.value;};\nfunction setAdj(o){ADJ.forEach(function(a){S[a[0]]=o[a[0]]||0;document.getElementById(\'s-\'+a[0]).value=S[a[0]];document.getElementById(\'v-\'+a[0]).textContent=S[a[0]];});aiCanvas=null;render();pushUndo();}\nvar PRESETS={vivid:{saturation:35,vibrance:25,contrast:18,sharpness:35,clarity:20},\nportrait:{brightness:8,contrast:6,saturation:8,vibrance:14,sharpness:18,denoise:22,shadows:18,temperature:6},\nlandscape:{saturation:28,vibrance:20,contrast:22,clarity:35,sharpness:45,highlights:-15,shadows:12},\nvintage:{saturation:-35,contrast:-12,brightness:10,temperature:24,gamma:12,clarity:-10},\nbw:{saturation:-100,contrast:24,clarity:28,sharpness:30,highlights:-8,shadows:10},\nwarm:{temperature:32,tint:6,saturation:12,brightness:4},\ncool:{temperature:-32,tint:-4,saturation:8,contrast:8},\nhdr:{contrast:26,clarity:55,shadows:38,highlights:-38,saturation:20,vibrance:18,sharpness:40}};\ndocument.querySelectorAll(\'[data-preset]\').forEach(function(b){b.onclick=function(){if(!img){toast(\'Choose an image first\');return;}setAdj(PRESETS[b.dataset.preset]);toast(b.textContent+\' preset applied\');};});\ndocument.getElementById(\'auto\').onclick=function(){if(!img){toast(\'Choose an image first\');return;}\nvar c=baseCanvas(img,400),x=c.getContext(\'2d\'),d=x.getImageData(0,0,c.width,c.height).data;\nvar hist=new Array(256).fill(0),sr=0,sg=0,sb=0,n=0;\nfor(var i=0;i<d.length;i+=16){var l=Math.round(0.299*d[i]+0.587*d[i+1]+0.114*d[i+2]);hist[l]++;sr+=d[i];sg+=d[i+1];sb+=d[i+2];n++;}\nvar lo=0,hi=255,acc=0;for(var v=0;v<256;v++){acc+=hist[v];if(acc>n*0.01){lo=v;break;}}\nacc=0;for(var v2=255;v2>=0;v2--){acc+=hist[v2];if(acc>n*0.01){hi=v2;break;}}\nvar stretch=hi>lo?Math.min(60,Math.round(((255/(hi-lo))-1)*70)):0;\nvar avg=(sr+sg+sb)/(3*n),temp=Math.round(Math.max(-30,Math.min(30,(sb/n-sr/n)*0.35)));\nvar bright=Math.round(Math.max(-25,Math.min(25,(128-avg)*0.25)));\nsetAdj({brightness:bright,contrast:Math.max(8,stretch),saturation:14,vibrance:16,sharpness:32,clarity:16,temperature:temp,shadows:12,highlights:-10});\ntoast(\'Auto Enhance applied\');};\n[[\'rotL\',-90],[\'rotR\',90]].forEach(function(p){document.getElementById(p[0]).onclick=function(){rot=(rot+p[1]+360)%360;aiCanvas=null;render();pushUndo();};});\ndocument.getElementById(\'flipH\').onclick=function(){flipX*=-1;aiCanvas=null;render();pushUndo();};\ndocument.getElementById(\'flipV\').onclick=function(){flipY*=-1;aiCanvas=null;render();pushUndo();};\ndocument.getElementById(\'reset\').onclick=function(){rot=0;flipX=1;flipY=1;document.getElementById(\'crop\').value=\'0\';setAdj({});toast(\'Reset to original settings\');};\nfunction exportCanvas(source){if(aiCanvas&&source===img)return aiCanvas;\nvar c=process(baseCanvas(source,0));\nif(document.getElementById(\'scale\').value===\'2\'){var up=document.createElement(\'canvas\');up.width=c.width*2;up.height=c.height*2;\nvar x=up.getContext(\'2d\');x.imageSmoothingEnabled=true;x.imageSmoothingQuality=\'high\';x.drawImage(c,0,0,up.width,up.height);\nvar keep=S.sharpness;S.sharpness=Math.min(100,keep+30);var out2=process(up);S.sharpness=keep;return out2;}\nreturn c;}\nfunction ext(){return document.getElementById(\'fmt\').value.split(\'/\')[1].replace(\'jpeg\',\'jpg\');}\ndocument.getElementById(\'dl\').onclick=function(){if(!img)return;var c=exportCanvas(img);\nc.toBlob(function(b){downloadBlob(b,\'enhanced.\'+ext());out.innerHTML=\'Downloaded <b>\'+c.width+\' x \'+c.height+\' px</b> (\'+fmtBytes(b.size)+\').\';},document.getElementById(\'fmt\').value,document.getElementById(\'qual\').value/100);};\ndocument.getElementById(\'copyImg\').onclick=function(){if(!img)return;exportCanvas(img).toBlob(async function(b){try{await navigator.clipboard.write([new ClipboardItem({\'image/png\':b})]);toast(\'Image copied\');}catch(e){toast(\'Copy not supported here, download instead\');}},\'image/png\');};\ndocument.getElementById(\'batch\').onclick=async function(){if(files.length<2||typeof JSZip===\'undefined\'){toast(\'Batch needs multiple images\');return;}\nvar zip=new JSZip();out.textContent=\'Processing \'+files.length+\' images...\';\nfor(var i=0;i<files.length;i++){var im=await new Promise(function(res){var t=new Image();t.onload=function(){res(t);};t.src=URL.createObjectURL(files[i]);});\nvar c=process(baseCanvas(im,0));var blob=await new Promise(function(r){c.toBlob(r,document.getElementById(\'fmt\').value,document.getElementById(\'qual\').value/100);});\nzip.file(\'enhanced-\'+(i+1)+\'.\'+ext(),blob);tnProgress(out,(i+1)/files.length*100,\'Batch \'+(i+1)+\' of \'+files.length);}\ndownloadBlob(await zip.generateAsync({type:\'blob\'}),\'enhanced-images.zip\');out.textContent=\'Batch ZIP downloaded.\';};\nfunction loadScript(src){return new Promise(function(res,rej){var s=document.createElement(\'script\');s.src=src;s.onload=res;s.onerror=function(){rej(new Error(\'Could not load \'+src));};document.head.appendChild(s);});}\ndocument.getElementById(\'aiCancel\').onclick=function(){aiCancelled=true;out.textContent=\'Cancelling AI upscale after the current tile...\';};\ndocument.getElementById(\'aiGo\').onclick=async function(){if(!img){toast(\'Choose an image first\');return;}\naiCancelled=false;var btn=this;btn.disabled=true;document.getElementById(\'aiCancel\').style.display=\'\';\ntry{out.textContent=\'Loading AI upscale model (about 2.4 MB first time, then cached)...\';\nif(!window.tf)await loadScript(\'https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.22.0/dist/tf.min.js\');\nif(!window.DefaultUpscalerJSModel)await loadScript(\'https://cdn.jsdelivr.net/npm/@upscalerjs/default-model@1.0.0/dist/umd/index.min.js\');\nif(!window.Upscaler)await loadScript(\'https://cdn.jsdelivr.net/npm/upscaler@1.0.0/dist/browser/umd/upscaler.min.js\');\nvar model=JSON.parse(JSON.stringify(window.DefaultUpscalerJSModel));\nmodel._internals.path=\'https://cdn.jsdelivr.net/npm/@upscalerjs/default-model@1.0.0/models/model.json\';\nvar upscaler=new window.Upscaler({model:model});\nvar src=process(baseCanvas(img,1024));\nout.innerHTML=\'AI upscaling \'+src.width+\' x \'+src.height+\' to \'+(src.width*2)+\' x \'+(src.height*2)+\' in tiles. Keep this tab open.\';\nvar result=await upscaler.upscale(src,{patchSize:64,padding:2,progress:function(pct){\ntnProgress(out,pct*100,\'AI upscale: \'+Math.round(pct*100)+\'%\');if(aiCancelled)throw new Error(\'cancelled\');}});\nif(aiCancelled)throw new Error(\'cancelled\');\nvar ri=new Image();await new Promise(function(res,rej){ri.onload=res;ri.onerror=rej;ri.src=result;});\naiCanvas=document.createElement(\'canvas\');aiCanvas.width=ri.naturalWidth;aiCanvas.height=ri.naturalHeight;\naiCanvas.getContext(\'2d\').drawImage(ri,0,0);render();\nout.innerHTML=\'<b>AI upscale done:</b> \'+aiCanvas.width+\' x \'+aiCanvas.height+\' px. Download it below. Changing any adjustment returns to the original size.\';\n}catch(e){if(aiCancelled||(e&&e.message===\'cancelled\'))out.textContent=\'AI upscale cancelled. Classic 2x export below still works.\';\nelse out.innerHTML=\'<b>AI upscale failed:</b> \'+(e&&e.message?e.message:e)+\'<br>Try a smaller image, or use Classic 2x in Export size below.\';}\nbtn.disabled=false;document.getElementById(\'aiCancel\').style.display=\'none\';};\n',
[("Is the AI upscale real?","Yes. AI Upscale uses an ESRGAN model through UpscalerJS and TensorFlow.js in your browser. First use downloads about 2.4 MB, then it is cached. It works in tiles with progress and cancel."),
("What is classic 2x upscale?","High-quality smoothing plus sharpening. It is not AI super-resolution, and the page labels it honestly. Use it when AI is too slow on your device."),
("Are my photos uploaded?","No. Adjustments, classic upscale and AI upscale all run on your device."),
("Can I enhance many photos at once?","Yes. Choose multiple images, set your adjustments, then Batch Download All applies the same settings and gives a ZIP.")])

T("temp-mail","Temp Mail","Utility Tools","mail","Get a free disposable email address and read its inbox instantly.",
"Create a free temporary email address online in one tap and read incoming mail right here, with auto-refresh, custom username, QR code and one-tap code copying. Powered by Guerrilla Mail. Disposable mail is for sign-ups and one-time codes only, never for bank or important accounts, and messages are stored by the third-party mail service, not privately on your device.",
["Instant disposable address, no sign-up","Auto-refresh inbox with code copy","Custom username and QR code"],
'<div class="result" id="note"><b>Disposable email, powered by Guerrilla Mail.</b> Use it for sign-ups and one-time codes you do not want in your real inbox. <b>Never</b> use it for bank, government or important accounts: anyone who knows the address may read it, mail is stored by the Guerrilla Mail service (not private, not on your device), some sites block disposable domains, and one-time codes sometimes never arrive. Addresses last about 60 minutes.</div>\n<div class="cols"><div><label class="f" for="addr">Your temporary email address</label><input type="text" id="addr" readonly value="Creating your address..." style="font-weight:700;font-size:17px">\n<div class="row"><button class="btn" id="copyAddr">Copy Address</button><button class="btn ghost" id="newAddr">New Random Address</button></div>\n<label class="f" for="custom">Custom username (optional)</label><input type="text" id="custom" placeholder="e.g. myname123" maxlength="30" autocomplete="off">\n<div class="row"><button class="btn ghost" id="setCustom">Use This Username</button></div>\n<p class="muted" id="expiry" aria-live="polite"></p></div>\n<div style="text-align:center"><canvas id="qrCv" width="180" height="180" aria-label="QR code of your temporary email address" style="max-width:180px;width:100%;height:auto;background:#fff;border-radius:12px;padding:6px"></canvas><p class="muted">Scan to copy the address on another device</p></div></div>\n<div class="row"><button class="btn" id="refresh">Refresh Inbox</button><span class="muted" id="pollNote" aria-live="polite"></span></div>\n<div class="result" id="status" aria-live="polite">Connecting to Guerrilla Mail...</div>\n<h3>Inbox</h3><div id="inbox"><p class="muted">No messages yet. Give the address above to a site and wait a few seconds.</p></div>\n<div id="msgView" style="display:none"><div class="row"><button class="btn ghost" id="backBtn">Back to Inbox</button><button class="btn ghost" id="delBtn">Delete This Message</button><button class="btn ghost" id="copyCode" style="display:none">Copy Code</button></div>\n<h3 id="msgSubject"></h3><p class="muted" id="msgMeta"></p><div id="msgAtt"></div><div class="result" id="msgBody" style="overflow-wrap:anywhere"></div></div>\n<h3>Previous Addresses (this browser only)</h3><p class="muted">Saved only in this browser so you can reopen a recent inbox. They expire after about 60 minutes and anyone using this browser could open them, so do not use them for anything important.</p><div id="history"><p class="muted">None yet.</p></div>\n<p class="muted">Email service: <a href="https://www.guerrillamail.com" target="_blank" rel="noopener noreferrer">Guerrilla Mail</a>. ToolNest does not receive or store your mail.</p>',
'\nvar API=\'https://api.guerrillamail.com/ajax.php\';\nvar cur=null,msgs=[],openId=null,pollIn=10,checking=false;\nfunction el(id){return document.getElementById(id);}\nfunction escH(s){return String(s==null?\'\':s).replace(/[&<>"\']/g,function(c){return {\'&\':\'&amp;\',\'<\':\'&lt;\',\'>\':\'&gt;\',\'"\':\'&quot;\',"\'":\'&#39;\'}[c];});}\nfunction api(f,params){var q=new URLSearchParams(Object.assign({f:f,lang:\'en\'},params||{}));\nreturn fetch(API+\'?\'+q.toString(),{headers:{\'Accept\':\'application/json\'}}).then(function(r){\nif(!r.ok)throw new Error(\'Mail service returned \'+r.status);\nreturn r.json();});}\nfunction saveCur(){try{localStorage.setItem(\'tn-temp-mail\',JSON.stringify(cur));\nvar h=JSON.parse(localStorage.getItem(\'tn-temp-mail-history\')||\'[]\');\nh=h.filter(function(x){return x.address!==cur.address;});h.unshift(cur);h=h.slice(0,5);\nlocalStorage.setItem(\'tn-temp-mail-history\',JSON.stringify(h));}catch(e){}\nrenderHistory();}\nfunction renderHistory(){var h=[];try{h=JSON.parse(localStorage.getItem(\'tn-temp-mail-history\')||\'[]\');}catch(e){}\nif(!h.length){el(\'history\').innerHTML=\'<p class="muted">None yet.</p>\';return;}\nel(\'history\').innerHTML=h.map(function(x,i){var left=Math.max(0,Math.round((x.ts+3600-Date.now()/1000)/60));\nreturn \'<div class="row" style="align-items:center"><button class="btn ghost" data-hist="\'+i+\'">\'+escH(x.address)+\'</button><span class="muted">\'+(left>0?left+\' min left\':\'probably expired\')+\'</span></div>\';}).join(\'\');\nel(\'history\').querySelectorAll(\'[data-hist]\').forEach(function(b){b.onclick=function(){\ncur=h[+b.dataset.hist];saveCur();showAddress();el(\'msgView\').style.display=\'none\';checkInbox(true);};});}\nfunction drawQR(text){var cv=el(\'qrCv\'),x=cv.getContext(\'2d\');x.fillStyle=\'#ffffff\';x.fillRect(0,0,180,180);\nif(typeof qrcode===\'undefined\')return;\ntry{var qr=qrcode(0,\'M\');qr.addData(text,\'Byte\');qr.make();var n=qr.getModuleCount();\nvar cell=Math.floor(168/n),off=Math.floor((180-cell*n)/2);x.fillStyle=\'#17182b\';\nfor(var r=0;r<n;r++)for(var c=0;c<n;c++)if(qr.isDark(r,c))x.fillRect(off+c*cell,off+r*cell,cell,cell);}catch(e){}}\nfunction showAddress(){el(\'addr\').value=cur.address;drawQR(cur.address);tickExpiry();}\nfunction tickExpiry(){if(!cur)return;var left=Math.round(cur.ts+3600-Date.now()/1000);\nel(\'expiry\').textContent=left>0?(\'This address expires in about \'+Math.floor(left/60)+\' min \'+(left%60)+\' sec. Reading mail may extend it, but do not rely on that.\')\n:\'This address has probably expired. Create a new one for fresh mail.\';}\nfunction adopt(data){cur={address:data.email_addr,sid:data.sid_token,ts:data.email_timestamp||Math.floor(Date.now()/1000)};\nsaveCur();showAddress();}\nfunction newAddress(){el(\'status\').textContent=\'Creating a new address...\';\nreturn api(\'get_email_address\').then(function(d){adopt(d);msgs=[];renderInbox();\nel(\'msgView\').style.display=\'none\';\nel(\'status\').innerHTML=\'Your disposable address is ready: <b>\'+escH(cur.address)+\'</b>. Inbox checks automatically every 10 seconds.\';\nreturn checkInbox(true);}).catch(function(e){\nel(\'status\').innerHTML=\'<b>Could not create an address.</b> \'+escH(e.message)+\'. Check your connection and press New Random Address to retry.\';});}\nfunction renderInbox(){if(!msgs.length){el(\'inbox\').innerHTML=\'<p class="muted">No messages yet. Give the address above to a site and wait a few seconds, then refresh.</p>\';return;}\nel(\'inbox\').innerHTML=msgs.map(function(m){var unread=String(m.mail_read)===\'0\';\nvar when=m.mail_timestamp&&+m.mail_timestamp>0?new Date(+m.mail_timestamp*1000).toLocaleTimeString([],{hour:\'2-digit\',minute:\'2-digit\'}):escH(m.mail_date||\'\');\nreturn \'<div class="result" style="cursor:pointer" data-msg="\'+escH(m.mail_id)+\'" role="button" tabindex="0" aria-label="Open message \'+escH(m.mail_subject||\'(no subject)\')+\'">\'\n+(unread?\'<b>● New</b> \':\'\')+\'<b>\'+escH(m.mail_subject||\'(no subject)\')+\'</b>\'\n+(+m.att>0?\' 📎 \'+escH(m.att):\'\')+\'<br><span class="muted">From \'+escH(m.mail_from||\'unknown\')+\' · \'+when+\'</span>\'\n+\'<br>\'+escH(String(m.mail_excerpt||\'\').replace(/\\s+/g,\' \').slice(0,140))+\'</div>\';}).join(\'\');\nel(\'inbox\').querySelectorAll(\'[data-msg]\').forEach(function(d){\nd.onclick=function(){openMessage(d.dataset.msg);};\nd.onkeydown=function(e){if(e.key===\'Enter\'||e.key===\' \'){e.preventDefault();openMessage(d.dataset.msg);}};});}\nfunction checkInbox(manual){if(!cur||checking)return Promise.resolve();checking=true;pollIn=10;\nif(manual)el(\'pollNote\').textContent=\'Checking...\';\nreturn api(\'check_email\',{seq:0,sid_token:cur.sid}).then(function(d){\nif(d.sid_token)cur.sid=d.sid_token;\nvar list=(d.list||[]).slice().sort(function(a,b){return (+b.mail_id)-(+a.mail_id);});\nvar fresh=list.length>msgs.length;\nmsgs=list;renderInbox();\nel(\'status\').innerHTML=\'Inbox for <b>\'+escH(cur.address)+\'</b>: \'+msgs.length+\' message\'+(msgs.length===1?\'\':\'s\')+\'. Last checked \'+new Date().toLocaleTimeString([],{hour:\'2-digit\',minute:\'2-digit\',second:\'2-digit\'})+\'.\';\nif(fresh&&manual===false)toast(\'New email arrived\');\n}).catch(function(e){el(\'status\').innerHTML=\'<b>Inbox check failed.</b> \'+escH(e.message)+\'. It will retry automatically, or press Refresh Inbox.\';\n}).then(function(){checking=false;});}\nfunction sanitize(html){var doc=new DOMParser().parseFromString(html||\'\',\'text/html\');\ndoc.querySelectorAll(\'script,iframe,object,embed,form,link,meta,style,base,title\').forEach(function(n){n.remove();});\ndoc.querySelectorAll(\'*\').forEach(function(n){[].slice.call(n.attributes||[]).forEach(function(a){\nvar name=a.name.toLowerCase(),val=String(a.value||\'\');\nif(name.indexOf(\'on\')===0||name===\'style\'||name===\'srcdoc\')n.removeAttribute(a.name);\nelse if((name===\'href\'||name===\'src\')&&/^\\s*(javascript|data|vbscript):/i.test(val))n.removeAttribute(a.name);});\nif(n.tagName===\'A\'){n.setAttribute(\'target\',\'_blank\');n.setAttribute(\'rel\',\'noopener noreferrer\');}\nif(n.tagName===\'IMG\'){var s=document.createElement(\'span\');s.textContent=\'[image: \'+(n.getAttribute(\'alt\')||\'blocked for privacy\')+\']\';n.replaceWith(s);}});\nreturn doc.body.innerHTML;}\nfunction openMessage(id){openId=id;el(\'status\').textContent=\'Opening message...\';\napi(\'fetch_email\',{email_id:id,sid_token:cur.sid}).then(function(m){\nif(m.sid_token)cur.sid=m.sid_token;\nel(\'msgSubject\').textContent=m.mail_subject||\'(no subject)\';\nel(\'msgMeta\').textContent=\'From \'+(m.mail_from||\'unknown\')+(m.reply_to?\' · Reply to \'+m.reply_to:\'\');\nvar attHtml=\'\';\nif(+m.att>0)attHtml=\'<div class="result">📎 This message has \'+escH(m.att)+\' attachment\'+(+m.att===1?\'\':\'s\')+\'. For safety, attachments are not downloaded here. Open the message in Guerrilla Mail only if you trust the sender.</div>\';\nif(Array.isArray(m.att_list))attHtml+=m.att_list.map(function(a){return \'<div class="result">📎 \'+escH(a.name||a.filename||\'attachment\')+\'</div>\';}).join(\'\');\nel(\'msgAtt\').innerHTML=attHtml;\nvar body=m.mail_body||\'\';\nel(\'msgBody\').innerHTML=body?sanitize(body):escH(m.mail_excerpt||\'(empty message)\');\nvar text=el(\'msgBody\').textContent||\'\';\nvar code=(text.match(/\\b(\\d{4,8})\\b/)||[])[1];\nvar cb=el(\'copyCode\');\nif(code){cb.style.display=\'\';cb.textContent=\'Copy Code: \'+code;cb.onclick=function(){copyText(code);};}\nelse cb.style.display=\'none\';\nel(\'msgView\').style.display=\'block\';el(\'msgView\').scrollIntoView({behavior:\'smooth\',block:\'start\'});\nel(\'status\').innerHTML=\'Message open. Remember: links in disposable mail can be phishing. Check the sender before tapping.\';\nmsgs.forEach(function(x){if(String(x.mail_id)===String(id))x.mail_read=1;});renderInbox();\n}).catch(function(e){el(\'status\').innerHTML=\'<b>Could not open the message.</b> \'+escH(e.message);});}\nel(\'copyAddr\').onclick=function(){if(cur)copyText(cur.address);};\nel(\'newAddr\').onclick=function(){newAddress();};\nel(\'refresh\').onclick=function(){checkInbox(true);};\nel(\'backBtn\').onclick=function(){el(\'msgView\').style.display=\'none\';openId=null;checkInbox(true);};\nel(\'delBtn\').onclick=function(){if(!openId)return;\napi(\'del_email\',{\'email_ids[]\':openId,sid_token:cur.sid}).then(function(){\nmsgs=msgs.filter(function(x){return String(x.mail_id)!==String(openId);});\nopenId=null;el(\'msgView\').style.display=\'none\';renderInbox();toast(\'Message deleted\');\n}).catch(function(e){toast(\'Delete failed: \'+e.message);});};\nel(\'setCustom\').onclick=function(){var u=el(\'custom\').value.trim().toLowerCase();\nif(!/^[a-z0-9][a-z0-9._-]{2,29}$/.test(u)){toast(\'Use 3 to 30 letters, numbers, dot, dash or underscore\');return;}\nif(!cur){toast(\'Wait for your address first\');return;}\nel(\'status\').textContent=\'Setting username \'+u+\'...\';\napi(\'set_email_user\',{email_user:u,sid_token:cur.sid}).then(function(d){\nif(d.alias_error)throw new Error(d.alias_error);\nadopt(d);msgs=[];renderInbox();el(\'msgView\').style.display=\'none\';\nel(\'status\').innerHTML=\'Your address is now <b>\'+escH(cur.address)+\'</b>. Note: a username anyone can guess is easier for others to read.\';\nreturn checkInbox(true);\n}).catch(function(e){el(\'status\').innerHTML=\'<b>Username not set.</b> \'+escH(e.message)+\'. Try another one.\';});};\nsetInterval(function(){tickExpiry();\nif(document.hidden||!cur)return;\npollIn--;el(\'pollNote\').textContent=\'Auto-refresh in \'+Math.max(0,pollIn)+\'s\';\nif(pollIn<=0)checkInbox(false);},1000);\n(function init(){var saved=null;\ntry{saved=JSON.parse(localStorage.getItem(\'tn-temp-mail\')||\'null\');}catch(e){}\nrenderHistory();\nif(saved&&saved.address&&saved.sid&&Date.now()/1000<saved.ts+3600){\ncur=saved;showAddress();\nel(\'status\').innerHTML=\'Welcome back. Your address <b>\'+escH(cur.address)+\'</b> is still active. Checking inbox...\';\ncheckInbox(true);\n}else newAddress();})();\n',
[("Is temp mail safe for bank or important accounts?","No. Never use disposable email for bank, government, password recovery or anything important. Anyone who knows the address may read it, it expires in about 60 minutes, and mail is stored by the Guerrilla Mail service, not privately on your device."),
("Why did my one-time code not arrive?","Some sites block disposable domains, and some codes are delayed or filtered. Wait a minute, press Refresh Inbox, and if it still does not come, use your real email for that site."),
("How long does the address last?","About 60 minutes. Previous addresses are saved only in this browser so you can reopen a recent inbox before it expires."),
("Who provides the email service?","Guerrilla Mail. ToolNest only shows the inbox in your browser and does not receive or store your mail. Links in disposable mail can be phishing, so check the sender before tapping.")])

T("online-timer","Online Timer & Stopwatch","Utility Tools","utility","Countdown timer, stopwatch with laps and Pomodoro focus timer.",
"Free online timer, stopwatch and Pomodoro clock in one tool: set a countdown with presets, time laps with fastest and slowest splits, or run 25/5 focus rounds with an alarm, fullscreen display and screen wake lock. No sign-up, works on mobile.",
["Timer, stopwatch and Pomodoro in one","Alarm beep and flashing tab title","Fullscreen big display, space to pause"],
'<div class="mode-tabs" role="tablist" aria-label="Timer mode"><button data-mode="timer" class="on">⏳ Timer</button><button data-mode="stopwatch">⏱ Stopwatch</button><button data-mode="pomodoro">🍅 Pomodoro</button></div>\n<div class="timer-stage"><div class="timer-ring"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><linearGradient id="tnRingGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#f59e0b"/></linearGradient></defs><circle class="track" cx="100" cy="100" r="88" fill="none" stroke-width="13"/><circle class="prog" id="ring" cx="100" cy="100" r="88" fill="none" stroke-width="13" stroke-dasharray="553" stroke-dashoffset="0"/></svg>\n<div class="timer-face"><div class="timer-time" id="display" aria-live="off">05:00</div><div class="timer-label" id="phaseLabel">Countdown timer</div></div></div>\n<div id="timerOpts"><div class="timer-presets"><button data-min="1">1 min</button><button data-min="5">5 min</button><button data-min="10">10 min</button><button data-min="15">15 min</button><button data-min="30">30 min</button><button data-min="60">1 hour</button></div>\n<div class="cols" style="max-width:520px;margin:14px auto 0"><div><label class="f" for="th">Hours</label><input type="number" id="th" min="0" max="99" value="0"></div><div><label class="f" for="tm">Minutes</label><input type="number" id="tm" min="0" max="59" value="5"></div><div><label class="f" for="ts">Seconds</label><input type="number" id="ts" min="0" max="59" value="0"></div></div></div>\n<div id="pomoOpts" style="display:none"><div class="cols" style="max-width:560px;margin:14px auto 0"><div><label class="f" for="pw">Focus minutes</label><input type="number" id="pw" min="1" max="180" value="25"></div><div><label class="f" for="pb">Break minutes</label><input type="number" id="pb" min="1" max="60" value="5"></div><div><label class="f" for="pr">Rounds</label><input type="number" id="pr" min="1" max="20" value="4"></div></div><p class="muted" id="pomoInfo">Round 1 of 4 · Focus</p></div>\n<div class="timer-controls"><button class="btn" id="startBtn">▶ Start</button><button class="btn ghost" id="lapBtn" style="display:none">Lap</button><button class="btn ghost" id="resetBtn">Reset</button><button class="btn ghost" id="fsBtn">⛶ Fullscreen</button></div>\n<div class="checks" style="justify-content:center"><label><input type="checkbox" id="mute"> Mute alarm</label><label><input type="checkbox" id="wake" checked> Keep screen awake</label></div>\n<p class="muted">Press <b>Space</b> to start or pause. The alarm beeps and the tab title flashes when time is up.</p>\n<div class="lap-list" id="laps"></div><div class="row" id="lapActions" style="display:none;justify-content:center"><button class="btn ghost" id="copyLaps">Copy Laps</button></div></div>',
"""
var mode='timer',running=false,endAt=0,remainMs=5*60*1000,totalMs=remainMs,elapsedBase=0,startedAt=0,tick=null,laps=[],lastLapAt=0;
var pomo={phase:'focus',round:1};
var baseTitle=document.title,flashTimer=null,wakeLock=null;
function el(id){return document.getElementById(id);}
function fmt(ms){ms=Math.max(0,Math.round(ms));var t=Math.floor(ms/1000),h=Math.floor(t/3600),m=Math.floor(t%3600/60),sec=t%60;
var mm=(h>0&&m<10?'0':'')+m,ss=(sec<10?'0':'')+sec;
if(mode==='stopwatch'){var cs=Math.floor(ms%1000/10);return (h>0?h+':':'')+mm+':'+ss+'.'+(cs<10?'0':'')+cs;}
return (h>0?h+':':'')+mm+':'+ss;}
function ringFrac(f){el('ring').style.strokeDashoffset=String(553*(1-Math.max(0,Math.min(1,f))));}
function draw(){var ms,label;
if(mode==='stopwatch'){ms=elapsedBase+(running?Date.now()-startedAt:0);label='Stopwatch';
ringFrac((ms%60000)/60000);}
else{ms=running?Math.max(0,endAt-Date.now()):remainMs;
label=mode==='pomodoro'?(pomo.phase==='focus'?'Focus · Round '+pomo.round:'Break · Round '+pomo.round):'Countdown timer';
ringFrac(totalMs?ms/totalMs:0);}
el('display').textContent=fmt(ms);el('phaseLabel').textContent=label;
el('startBtn').textContent=running?'⏸ Pause':((mode==='stopwatch'?elapsedBase>0:remainMs<totalMs)?'▶ Resume':'▶ Start');}
function beep(){if(el('mute').checked)return;try{var ctx=new (window.AudioContext||window.webkitAudioContext)();
[0,0.35,0.7].forEach(function(d){var o=ctx.createOscillator(),g=ctx.createGain();o.connect(g);g.connect(ctx.destination);
o.frequency.value=880;o.type='sine';var t=ctx.currentTime+d;g.gain.setValueAtTime(0.0001,t);
g.gain.exponentialRampToValueAtTime(0.35,t+0.03);g.gain.exponentialRampToValueAtTime(0.0001,t+0.3);
o.start(t);o.stop(t+0.32);});}catch(e){}}
function flashTitle(msg){stopFlash();var on=false;
flashTimer=setInterval(function(){document.title=on?baseTitle:msg;on=!on;},700);
setTimeout(stopFlash,15000);}
function stopFlash(){if(flashTimer)clearInterval(flashTimer);flashTimer=null;document.title=baseTitle;}
function wake(on){try{if(on&&el('wake').checked&&navigator.wakeLock){
navigator.wakeLock.request('screen').then(function(w){wakeLock=w;}).catch(function(){});}
else if(!on&&wakeLock){wakeLock.release();wakeLock=null;}}catch(e){}}
function stopTick(){if(tick)clearInterval(tick);tick=null;}
function finish(){running=false;stopTick();wake(false);remainMs=0;draw();beep();
if(mode==='pomodoro'){var rounds=Math.max(1,+el('pr').value||4);
if(pomo.phase==='focus'){pomo.phase='break';setPomo();flashTitle('☕ Break time!');toast('Focus done. Break time!');start();}
else if(pomo.round<rounds){pomo.round++;pomo.phase='focus';setPomo();flashTitle('🍅 Focus time!');toast('Break over. Round '+pomo.round+' focus.');start();}
else{pomo={phase:'focus',round:1};setPomo();flashTitle('✅ Pomodoro complete!');toast('All rounds complete. Well done!');}}
else{flashTitle('⏰ Time is up!');toast('Time is up!');}}
function loop(){if(mode==='stopwatch'){draw();return;}
if(Date.now()>=endAt){finish();return;}draw();}
function start(){stopFlash();
if(mode==='stopwatch'){startedAt=Date.now();}
else{if(remainMs<=0)resetTimer(false);endAt=Date.now()+remainMs;}
running=true;wake(true);stopTick();tick=setInterval(loop,mode==='stopwatch'?31:120);draw();}
function pause(){if(mode==='stopwatch')elapsedBase+=Date.now()-startedAt;
else remainMs=Math.max(0,endAt-Date.now());
running=false;stopTick();wake(false);draw();}
function setFromInputs(){var h=Math.max(0,+el('th').value||0),m=Math.max(0,+el('tm').value||0),sec=Math.max(0,+el('ts').value||0);
totalMs=remainMs=Math.max(1000,(h*3600+m*60+sec)*1000);draw();}
function setPomo(){var mins=pomo.phase==='focus'?Math.max(1,+el('pw').value||25):Math.max(1,+el('pb').value||5);
totalMs=remainMs=mins*60000;
el('pomoInfo').textContent='Round '+pomo.round+' of '+Math.max(1,+el('pr').value||4)+' · '+(pomo.phase==='focus'?'Focus':'Break');
draw();}
function resetTimer(redraw){running=false;stopTick();wake(false);stopFlash();
if(mode==='stopwatch'){elapsedBase=0;laps=[];lastLapAt=0;renderLaps();}
else if(mode==='pomodoro'){pomo={phase:'focus',round:1};setPomo();}
else setFromInputs();
if(redraw!==false)draw();}
function setMode(m){mode=m;running=false;stopTick();wake(false);stopFlash();
document.querySelectorAll('.mode-tabs button').forEach(function(b){b.classList.toggle('on',b.dataset.mode===m);});
el('timerOpts').style.display=m==='timer'?'':'none';
el('pomoOpts').style.display=m==='pomodoro'?'':'none';
el('lapBtn').style.display=m==='stopwatch'?'':'none';
el('laps').style.display=m==='stopwatch'?'':'none';
el('lapActions').style.display=(m==='stopwatch'&&laps.length)?'':'none';
resetTimer();}
document.querySelectorAll('.mode-tabs button').forEach(function(b){b.onclick=function(){setMode(b.dataset.mode);};});
document.querySelectorAll('.timer-presets button').forEach(function(b){b.onclick=function(){
var mins=+b.dataset.min;el('th').value=Math.floor(mins/60);el('tm').value=mins%60;el('ts').value=0;
running=false;stopTick();setFromInputs();};});
['th','tm','ts'].forEach(function(id){el(id).onchange=function(){if(!running)setFromInputs();};});
['pw','pb','pr'].forEach(function(id){el(id).onchange=function(){if(!running&&mode==='pomodoro')setPomo();};});
el('startBtn').onclick=function(){running?pause():start();};
el('resetBtn').onclick=function(){resetTimer();toast('Reset');};
el('fsBtn').onclick=function(){var panel=document.querySelector('.panel');
if(document.fullscreenElement)document.exitFullscreen();
else if(panel.requestFullscreen)panel.requestFullscreen().catch(function(){toast('Fullscreen not supported here');});};
function renderLaps(){var box=el('laps');
el('lapActions').style.display=laps.length?'':'none';
if(!laps.length){box.innerHTML='';return;}
var splits=laps.map(function(l,i){return l-(i?laps[i-1]:0);});
var fast=Math.min.apply(null,splits),slow=Math.max.apply(null,splits);
box.innerHTML=laps.map(function(l,i){var cls=laps.length>1?(splits[i]===fast?' fast':splits[i]===slow?' slow':''):'';
var tag=laps.length>1?(splits[i]===fast?' · fastest':splits[i]===slow?' · slowest':''):'';
return '<div class="lap-row'+cls+'"><b>Lap '+(i+1)+'</b><span>'+fmt(l)+'</span><span class="lap-split">+'+fmt(splits[i])+tag+'</span></div>';}).join('');}
el('lapBtn').onclick=function(){if(mode!=='stopwatch')return;
var now=elapsedBase+(running?Date.now()-startedAt:0);
if(now<=0){toast('Start the stopwatch first');return;}
laps.push(now);renderLaps();};
el('copyLaps').onclick=function(){var lines=laps.map(function(l,i){
return 'Lap '+(i+1)+': '+fmt(l)+' (+'+fmt(l-(i?laps[i-1]:0))+')';});
copyText(lines.join('\\n'));};
document.addEventListener('keydown',function(e){
if(e.code==='Space'&&!/input|textarea|select|button/i.test(document.activeElement.tagName)){
e.preventDefault();running?pause():start();}});
document.addEventListener('visibilitychange',function(){
if(!document.hidden&&running)wake(true);});
draw();
""",
[("Does the timer keep working if I switch tabs?","Yes. It counts from the real clock, so it stays accurate in a background tab, and the tab title flashes when time is up. Browsers may delay the beep in a hidden tab, so keep the tab visible for important timings."),
("What is Pomodoro mode?","25 minutes of focus, then a 5 minute break, repeated for your chosen rounds. It moves to the next phase automatically and counts your rounds."),
("Can I keep the screen on?","Yes, tick Keep screen awake and the tool uses the Wake Lock API where the browser supports it, useful for workouts and cooking.")])
T("tally-counter","Tally Counter","Utility Tools","calc","Tap counter with multiple named counters for tasbeeh, people and stock.",
"Free online tally counter with a big tap button: count tasbeeh, people, stock or laps with multiple named counters in different colours, custom steps, a running total, history log and CSV export. Counts save on your device, no sign-up.",
["Multiple named counters, each its own colour","Big tap button with vibration on mobile","Saves automatically, export to CSV"],
'<div class="row" style="margin-top:0"><button class="btn" id="addCounter">＋ Add Counter</button>\n<button class="btn ghost" id="exportCsv">Export CSV</button><button class="btn ghost" id="copyAll">Copy Counts</button>\n<button class="btn ghost" id="resetAll">Reset All</button></div>\n<div class="checks"><label><input type="checkbox" id="vibrate" checked> Vibrate on tap (mobile)</label></div>\n<p class="muted">Tap the big button to count. The highlighted counter is active: <b>Space</b> or <b>↑</b> adds, <b>↓</b> subtracts. Counters save on this device automatically. Perfect for tasbeeh, counting people, stock and laps.</p>\n<div class="counter-grid" id="counters"></div>\n<div class="counter-total" id="total"></div>\n<h3 style="margin-top:28px">History</h3><div id="history"><p class="muted">No counts yet.</p></div>\n<div class="row"><button class="btn ghost" id="clearHistory">Clear History</button></div>',
"""
var COLORS=['linear-gradient(140deg,#5b21b6,#7c3aed)','linear-gradient(140deg,#047857,#10b981)',
'linear-gradient(140deg,#b45309,#f59e0b)','linear-gradient(140deg,#be123c,#f43f5e)',
'linear-gradient(140deg,#0f766e,#06b6d4)','linear-gradient(140deg,#1d4ed8,#3b82f6)',
'linear-gradient(140deg,#a21caf,#d946ef)','linear-gradient(140deg,#334155,#64748b)'];
var state={counters:[],history:[],active:0};
try{var saved=JSON.parse(localStorage.getItem('tn-counters')||'null');
if(saved&&saved.counters&&saved.counters.length)state=saved;}catch(e){}
if(!state.counters.length)state.counters=[{name:'Counter 1',count:0,step:1,color:0}];
function el(id){return document.getElementById(id);}
function save(){try{localStorage.setItem('tn-counters',JSON.stringify(state));}catch(e){}}
function escH(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){
return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function buzz(){if(el('vibrate').checked&&navigator.vibrate)navigator.vibrate(18);}
function log(name,delta,value){state.history.unshift({t:new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit',second:'2-digit'}),
name:name,delta:delta,value:value});state.history=state.history.slice(0,100);}
function render(){var box=el('counters');
box.innerHTML=state.counters.map(function(c,i){
return '<div class="counter-card'+(i===state.active?' active':'')+'" data-i="'+i+'" style="background:'+COLORS[c.color%COLORS.length]+'">'
+'<input class="cname" data-name="'+i+'" value="'+escH(c.name)+'" maxlength="40" aria-label="Counter name" placeholder="Name">'
+'<button class="counter-del" data-del="'+i+'" aria-label="Delete counter">✕</button>'
+'<div class="counter-num">'+c.count+'</div>'
+'<button class="counter-tap" data-tap="'+i+'">＋ '+c.step+'</button>'
+'<div class="counter-row"><button data-minus="'+i+'">− '+c.step+'</button>'
+'<input type="number" data-step="'+i+'" value="'+c.step+'" min="1" max="100000" aria-label="Step size">'
+'<button data-reset="'+i+'">Reset</button></div></div>';}).join('');
var total=state.counters.reduce(function(a,c){return a+c.count;},0);
el('total').innerHTML='Total of all counters: <b>'+total+'</b>';
el('history').innerHTML=state.history.length?state.history.slice(0,30).map(function(h){
return '<div class="lap-row"><b>'+escH(h.t)+'</b><span>'+escH(h.name)+'</span><span class="lap-split">'
+(h.delta>0?'+':'')+h.delta+' → '+h.value+'</span></div>';}).join('')
:'<p class="muted">No counts yet.</p>';
box.querySelectorAll('[data-tap]').forEach(function(b){b.onclick=function(){bump(+b.dataset.tap,1);};});
box.querySelectorAll('[data-minus]').forEach(function(b){b.onclick=function(){bump(+b.dataset.minus,-1);};});
box.querySelectorAll('[data-reset]').forEach(function(b){b.onclick=function(){var i=+b.dataset.reset;
if(state.counters[i].count===0)return;
if(confirm('Reset "'+state.counters[i].name+'" to 0?')){
log(state.counters[i].name,-state.counters[i].count,0);state.counters[i].count=0;save();render();}};});
box.querySelectorAll('[data-del]').forEach(function(b){b.onclick=function(){var i=+b.dataset.del;
if(state.counters.length<2){toast('Keep at least one counter');return;}
if(confirm('Delete counter "'+state.counters[i].name+'"?')){
state.counters.splice(i,1);state.active=Math.max(0,Math.min(state.active,state.counters.length-1));
save();render();}};});
box.querySelectorAll('[data-name]').forEach(function(inp){inp.onchange=function(){
state.counters[+inp.dataset.name].name=inp.value.trim()||'Counter';save();render();};
inp.onfocus=function(){state.active=+inp.dataset.name;};});
box.querySelectorAll('[data-step]').forEach(function(inp){inp.onchange=function(){
var v=Math.max(1,Math.min(100000,Math.abs(+inp.value)||1));
state.counters[+inp.dataset.step].step=v;save();render();};});
box.querySelectorAll('.counter-card').forEach(function(card){
card.addEventListener('click',function(){state.active=+card.dataset.i;
box.querySelectorAll('.counter-card').forEach(function(x){x.classList.toggle('active',+x.dataset.i===state.active);});});});
save();}
function bump(i,dir){var c=state.counters[i];if(!c)return;state.active=i;
var delta=dir*c.step;c.count+=delta;log(c.name,delta,c.count);buzz();render();}
el('addCounter').onclick=function(){if(state.counters.length>=12){toast('Maximum 12 counters');return;}
state.counters.push({name:'Counter '+(state.counters.length+1),count:0,step:1,
color:state.counters.length%COLORS.length});
state.active=state.counters.length-1;render();
var names=document.querySelectorAll('.cname');var last=names[names.length-1];
if(last){last.focus();last.select();}};
el('resetAll').onclick=function(){if(confirm('Reset ALL counters to 0?')){
state.counters.forEach(function(c){if(c.count)log(c.name,-c.count,0);c.count=0;});render();toast('All counters reset');}};
el('clearHistory').onclick=function(){state.history=[];render();};
el('copyAll').onclick=function(){copyText(state.counters.map(function(c){
return c.name+': '+c.count;}).join('\\n'));};
el('exportCsv').onclick=function(){var rows=[['Counter','Count','Step']].concat(
state.counters.map(function(c){return [c.name,c.count,c.step];}));
var csv=rows.map(function(r){return r.map(function(x){
return '"'+String(x).replace(/"/g,'""')+'"';}).join(',');}).join('\\n');
downloadBlob(new Blob([csv],{type:'text/csv'}),'counters.csv');};
document.addEventListener('keydown',function(e){
if(/input|textarea|select/i.test(document.activeElement.tagName))return;
if(e.code==='Space'||e.key==='ArrowUp'){e.preventDefault();bump(state.active,1);}
else if(e.key==='ArrowDown'){e.preventDefault();bump(state.active,-1);}});
render();
""",
[("Can I use it as a tasbeeh counter?","Yes. Rename a counter to your zikr, tap the big button for each count, and add more counters for different azkar. Counts save on your device."),
("Are my counts saved if I close the page?","Yes, counters and history are stored in your browser on this device and restored when you return."),
("Can I count more than one thing at once?","Yes, add up to 12 counters, each with its own name, colour and step size, and see the total of all counters.")])

CDN={"pdf-merge": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js\"></script><script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js\"></script>", "pdf-split": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js\"></script><script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js\"></script>", "pdf-to-images": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js\"></script><script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "pdf-rotate": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js\"></script><script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js\"></script>", "image-to-pdf": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js\"></script>", "pdf-compressor": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf-lib/1.17.1/pdf-lib.min.js\"></script><script src=\"https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js\"></script>", "qr-code-generator": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js\"></script>", "markdown-to-html": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/marked/12.0.2/marked.min.js\"></script>", "image-compressor": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "image-resizer": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "image-converter": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "image-watermark": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "favicon-generator": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "image-enhancement": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js\"></script>", "temp-mail": "<script src=\"https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js\"></script>"}
def head(title,desc,path,tool=""):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{DOMAIN}{path}">
<meta name="theme-color" content="#2a1668">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}">
<meta property="og:image" content="{DOMAIN}/logo.svg"><meta property="og:site_name" content="ToolNest">
<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="logo.svg">
<link rel="dns-prefetch" href="https://cdnjs.cloudflare.com"><link rel="dns-prefetch" href="https://cdn.jsdelivr.net">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Sora:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,{html.escape(LOGO,quote=True)}">
<link rel="stylesheet" href="assets/style.css"></head><body data-tool="{tool}">'''

# name, slug, icon, short description (order = display order everywhere)
CATS=[
 ("PDF Tools","pdf-tools","pdf","Merge, split, rotate and compress PDF files"),
 ("Image Tools","image-tools","image","Compress, resize, crop and enhance photos"),
 ("Text Tools","text-tools","text","Count, clean, convert and compare text"),
 ("Developer Tools","developer-tools","code","JSON, encoding, regex, hash and code tools"),
 ("Calculators","calculators","calc","Age, BMI, GPA, currency and unit maths"),
 ("Generators","generators","qr","QR codes, passwords, gradients and shadows"),
 ("Utility Tools","utility-tools","utility","Temp mail, notepad and everyday helpers"),
]
CAT_SLUG={c[0]:c[1] for c in CATS}
def cat_count(name): return sum(1 for t in TOOLS if t[2]==name)
def cat_link(name): return f"index.html?cat={CAT_SLUG[name]}#all-tools"
def header(active=""):
    mega="".join(
      f'<a class="mega-item{" on" if active==name else ""}" href="{cat_link(name)}">'
      f'<span class="mega-ic" style="background:{GRAD[name]}">{ICONS[icon]}</span>'
      f'<span class="mega-tx"><b>{name}</b><small>{desc}</small></span>'
      f'<span class="mega-n">{cat_count(name)}</span></a>'
      for name,slug,icon,desc in CATS)
    drawer_cats="".join(
      f'<a class="drawer-cat{" on" if active==name else ""}" href="{cat_link(name)}">'
      f'<span class="mega-ic" style="background:{GRAD[name]}">{ICONS[icon]}</span>{name}'
      f'<span class="mega-n">{cat_count(name)}</span></a>'
      for name,slug,icon,desc in CATS)
    def on(key): return ' class="on" aria-current="page"' if active==key else ""
    cat_on=' class="navdrop-btn on"' if active in CAT_SLUG else ' class="navdrop-btn"'
    return f'''<header class="site"><div class="wrap nav">
<a class="logo" href="index.html" aria-label="ToolNest home">{logo()}<span>Tool<em>Nest</em><small>Free online tools</small></span></a>
<nav class="mainnav" aria-label="Main">
<a href="index.html"{on("home")}>Home</a>
<div class="navdrop"><button{cat_on} id="catBtn" aria-haspopup="true" aria-expanded="false">Categories <span aria-hidden="true">▾</span></button>
<div class="mega" role="menu" aria-label="Tool categories">{mega}
<a class="mega-all" href="index.html#all-tools">Browse all {len(TOOLS)} tools →</a></div></div>
<a href="index.html#featuredSection">Popular</a>
<a href="about.html"{on("about")}>About</a>
<a href="contact.html"{on("contact")}>Contact</a>
</nav>
<div class="nav-actions">
<button class="iconbtn icon-only" id="navSearch" aria-label="Search tools" title="Search tools">⌕</button>
<a class="iconbtn admin-link" href="admin.html" title="Admin panel">⚙<span> Admin</span></a>
<button class="iconbtn" id="themeBtn" aria-label="Toggle dark mode">🌙 Dark</button>
<button class="iconbtn icon-only burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">☰</button>
</div></div>
<div class="drawer" id="drawer" hidden>
<nav aria-label="Mobile">
<a href="index.html"{on("home")}>Home</a>
<a href="index.html#featuredSection">★ Popular Tools</a>
<a href="index.html#all-tools">All {len(TOOLS)} Tools</a>
<div class="drawer-head">Categories</div>{drawer_cats}
<div class="drawer-head">Company</div>
<a href="about.html"{on("about")}>About</a>
<a href="privacy.html"{on("privacy")}>Privacy</a>
<a href="contact.html"{on("contact")}>Contact</a>
<a href="admin.html">⚙ Admin Panel</a>
</nav></div></header>'''
def footer():
    pop=["pdf-merge","background-remover","qr-code-generator","image-compressor","temp-mail","word-counter","password-generator"]
    by_slug={t[0]:t for t in TOOLS}
    links="".join(f'<li><a href="{x}.html">{by_slug[x][1]}</a></li>' for x in pop if x in by_slug)
    catlinks="".join(
      f'<li><a href="{cat_link(name)}"><span class="foot-dot" style="background:{GRAD[name]}"></span>{name}'
      f'<span class="foot-n">{cat_count(name)}</span></a></li>' for name,slug,icon,desc in CATS)
    return f'''<footer class="site"><div class="wrap"><div class="foot-grid">
<div class="foot-brand"><a class="logo" href="index.html">{logo()}<span>Tool<em>Nest</em><small>Free online tools</small></span></a>
<p>Free online tools that run in your browser. Your files are never uploaded, so your documents and images stay private.</p>
<div class="foot-badges"><span>{len(TOOLS)} free tools</span><span>{len(CATS)} categories</span><span>No sign-up</span><span>100% private</span></div></div>
<div><h4>Categories</h4><ul class="foot-cats">{catlinks}</ul></div>
<div><h4>Popular Tools</h4><ul>{links}</ul></div>
<div><h4>Company</h4><ul>
<li><a href="about.html">About ToolNest</a></li>
<li><a href="privacy.html">Privacy Policy</a></li>
<li><a href="contact.html">Contact</a></li>
<li><a href="index.html#all-tools">All Tools</a></li>
<li><a href="admin.html">Admin Panel</a></li>
</ul></div></div>
<div class="copy"><span>© 2026 ToolNest · All tools are free to use</span>
<span class="copy-note">🔒 Your files are processed in your browser and never leave your device</span></div>
</div></footer>
<script defer src="assets/config.js"></script><script defer src="assets/app.js"></script><script defer src="assets/layers.js"></script><script defer src="assets/advanced.js"></script><script defer src="assets/spec.js"></script><script>if("serviceWorker" in navigator&&location.protocol==="https:")navigator.serviceWorker.register("sw.js").catch(function(){{}});</script></body></html>'''
def tool_page(t):
    slug,title,cat,icon,desc,summary,takes,ui,js,faqs=t
    faq_schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    app_schema={"@context":"https://schema.org","@type":"WebApplication","name":title,"url":f"{DOMAIN}/{slug}.html","applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}
    related=[x for x in TOOLS if x[2]==cat and x[0]!=slug][:3] or [x for x in TOOLS if x[0]!=slug][:3]
    rel="".join(card(x) for x in related)
    takes_html="".join(f"<li>{x}</li>" for x in takes)
    faq_html="".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faqs)
    ui=re.sub(r'<label class="f">((?:(?!</label>).)*)</label>\s*<(input|select|textarea)([^>]*\bid="([^"]+)")',r'<label class="f" for="\4">\1</label><\2\3',ui,flags=re.S)
    return head(f"{title} Online Free | ToolNest",desc,f"/{slug}.html",slug)+header(cat)+f'''
<main class="tool"><div class="wrap">
<div class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>›</span> <a href="{cat_link(cat)}">{cat}</a> <span>›</span> <b aria-current="page">{title}</b></div>
<div class="tool-banner" style="background:{GRAD[cat]}"><div class="tb-art">{_cat_art()[cat]}</div>
<div class="tb-main"><div class="tb-orb">{ICONS[icon]}</div>
<h1>{title}</h1><p>{desc} Free, no sign-up, and your files never leave your device.</p>
<div class="tb-tags"><span>{cat}</span><span>100% Free</span><span>No sign-up</span><span>Private</span></div></div>
<div class="tb-actions"><button class="favbtn" data-slug="{slug}">☆ Favorite</button><button class="sharebtn">Share</button></div></div>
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
    return f'''<article class="card" data-cat="{cat}" data-slug="{slug}" data-name="{title.lower()} {desc.lower()}">
<button class="favbtn" data-slug="{slug}" aria-label="Save {title} to favorites">☆</button>
<div class="media">{_cat_art()[cat]}<span class="badge">{cat}</span><span class="orb">{ICONS[icon]}</span></div>
<div class="body"><h3>{title}</h3><p>{desc}</p><a class="btn" href="{slug}.html">Open Tool</a></div></article>'''
HERO_ART='''<svg class="hero-art" viewBox="0 0 540 420" role="img" aria-label="ToolNest nest illustration with tool eggs">
<defs><linearGradient id="hn1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fcd34d"/><stop offset="1" stop-color="#f59e0b"/></linearGradient>
<linearGradient id="hn2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e0e7ff"/></linearGradient>
<linearGradient id="hn3" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b45309"/><stop offset="1" stop-color="#92400e"/></linearGradient></defs>
<circle cx="270" cy="205" r="168" fill="rgba(255,255,255,.09)"/><circle cx="270" cy="205" r="128" fill="rgba(255,255,255,.1)"/>
<circle cx="270" cy="205" r="168" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="2" stroke-dasharray="3 9"/>
<ellipse cx="270" cy="372" rx="168" ry="20" fill="rgba(10,4,50,.35)"/>
<g><ellipse cx="196" cy="238" rx="52" ry="66" fill="url(#hn2)" transform="rotate(-13 196 238)"/>
<text x="196" y="250" text-anchor="middle" font-family="Arial" font-weight="900" font-size="24" fill="#dc2626" transform="rotate(-13 196 238)">PDF</text></g>
<g><ellipse cx="344" cy="238" rx="52" ry="66" fill="url(#hn2)" transform="rotate(13 344 238)"/>
<text x="344" y="250" text-anchor="middle" font-family="Arial" font-weight="900" font-size="23" fill="#059669" transform="rotate(13 344 238)">IMG</text></g>
<g><ellipse cx="270" cy="216" rx="60" ry="76" fill="url(#hn1)"/>
<path d="M238 182c7-12 18-19 31-20" stroke="#fff7e0" stroke-width="8" fill="none" stroke-linecap="round"/>
<text x="270" y="238" text-anchor="middle" font-family="Arial" font-weight="900" font-size="27" fill="#7c2d12">QR</text></g>
<path d="M112 262c26 62 84 98 158 98s132-36 158-98c-30 16-58 22-84 14-22-6-44-6-74 2-30-8-52-8-74-2-26 8-54 2-84-14z" fill="url(#hn3)"/>
<path d="M128 292c30 44 80 68 142 68s112-24 142-68" stroke="#f59e0b" stroke-width="9" fill="none" stroke-linecap="round" opacity=".75"/>
<path d="M156 324c28 26 68 40 114 40s86-14 114-40" stroke="#d97706" stroke-width="8" fill="none" stroke-linecap="round" opacity=".8"/>
<g stroke="#78350f" stroke-width="6" stroke-linecap="round"><path d="M150 272l34 26M210 288l26 30M330 288l-26 30M390 272l-34 26"/></g>
<g><ellipse cx="416" cy="196" rx="34" ry="27" fill="#38bdf8" transform="rotate(-14 416 196)"/>
<circle cx="444" cy="172" r="19" fill="#38bdf8"/><path d="M460 170l17 5-16 8z" fill="#f59e0b"/>
<circle cx="449" cy="168" r="3.6" fill="#0c1a2e"/><path d="M404 188c12-8 26-8 36 2-10 9-26 10-36-2z" fill="#0284c7"/>
<path d="M436 154c3-8 9-13 16-15-1 8-5 14-12 18z" fill="#34d399"/></g>
<g fill="#fbbf24"><path d="M96 96l5 13 13 5-13 5-5 13-5-13-13-5 13-5z"/><path d="M452 84l4 10 10 4-10 4-4 10-4-10-10-4 10-4z"/>
<circle cx="140" cy="52" r="5"/><circle cx="408" cy="42" r="4"/><circle cx="70" cy="190" r="4.5"/></g>
<path d="M84 150c14-12 30-16 46-12-4 15-16 27-32 31z" fill="#34d399" opacity=".9"/>
<path d="M470 250c-14-10-29-13-44-8 5 14 17 24 32 27z" fill="#34d399" opacity=".85"/></svg>'''
def hub():
    catbtns=(f'<button class="catbtn on" data-cat="All Tools">All Tools <span class="cat-n">{len(TOOLS)}</span></button>'
      +"".join(f'<button class="catbtn" data-cat="{name}">{name} <span class="cat-n">{cat_count(name)}</span></button>'
               for name,slug,icon,desc in CATS))
    sections="".join(
      f'<section class="cat-section" id="cat-{slug}" data-cat="{name}">'
      f'<div class="cat-head"><span class="cat-orb" style="background:{GRAD[name]}">{ICONS[icon]}</span>'
      f'<div><h3>{name}</h3><p>{desc}</p></div>'
      f'<span class="cat-count">{cat_count(name)} tools</span></div>'
      f'<div class="grid tool-grid">'+"".join(card(t) for t in TOOLS if t[2]==name)+'</div></section>'
      for name,slug,icon,desc in CATS)
    anchors=""
    mq="".join(f'<a href="{t[0]}.html">{t[1]}</a>' for t in TOOLS)
    marquee=f'<div class="marquee" aria-label="All tools"><div class="marquee-track">{mq}{mq}</div></div>' 
    return head("ToolNest: Free Online Tools, PDF, Image, Text and More",
      "Free online tools: merge and split PDF, compress and resize images, QR code generator, word counter, password generator and more. No sign-up, files never uploaded.","/")+header("home")+f'''
<section class="hero"><div class="hero-grid-bg"></div><div class="wrap hero-grid"><div>
<span class="eyebrow"><i></i>{len(TOOLS)} free tools · No sign-up · Private</span>
<h1>Free online tools for <span class="grad">everyday tasks</span></h1>
<p class="lead">Merge PDFs, compress images, generate QR codes, count words and more. Everything runs in your browser, so your files are never uploaded.</p>
<div class="searchbar"><input id="search" type="text" placeholder="Search {len(TOOLS)} tools, e.g. pdf merge" aria-label="Search tools"><kbd>/</kbd><button class="btn" id="searchBtn">Search</button></div>
<div class="popular"><span>Popular:</span><button data-q="pdf">PDF</button><button data-q="image">Image</button><button data-q="qr">QR Code</button><button data-q="password">Password</button><button data-q="json">JSON</button><button data-q="calculator">Calculator</button></div>
<div class="trust"><span><b>✓</b>Files never uploaded</span><span><b>✓</b>No watermarks</span><span><b>✓</b>Works on mobile</span></div>
</div><div class="hero-scene">{HERO_ART}
<span class="chip c1"><i>PDF</i>Merge PDF</span><span class="chip c2"><i>IMG</i>Compress Image</span>
<span class="chip c3"><i>Aa</i>Word Counter</span><span class="chip c4"><i>QR</i>QR Generator</span></div></div>
<svg class="hero-wave" viewBox="0 0 1440 64" preserveAspectRatio="none" aria-hidden="true"><path d="M0 40 C240 4 480 64 720 40 C960 16 1200 56 1440 28 L1440 64 L0 64Z"/></svg></section>
<div class="wrap">{marquee}</div>
<main><div class="wrap">
<div class="stats-strip"><div class="stat"><b>{len(TOOLS)}</b><span>Free tools</span></div><div class="stat"><b>7</b><span>Categories</span></div><div class="stat"><b>100%</b><span>Private, in-browser</span></div><div class="stat"><b>$0</b><span>No sign-up ever</span></div></div>
<section class="home-row" id="featuredSection"><div class="section-head"><div><span class="eyebrow2">★ Hand-picked</span><h2>Featured Tools</h2></div><span>Essentials people use every day</span></div><div class="grid" id="featuredGrid"></div></section>
<section class="home-row" id="favSection"><div class="section-head"><div><span class="eyebrow2">Saved by you</span><h2>★ Your Favorites</h2></div><span>Kept on this device</span></div><div class="grid" id="favGrid"></div></section>
<section class="home-row" id="recentSection"><div class="section-head"><div><span class="eyebrow2">Jump back in</span><h2>Recently Used</h2></div><span>Pick up where you left off</span></div><div class="grid" id="recentGrid"></div></section>
<div class="section-head" id="all-tools"><div><span class="eyebrow2">The full nest</span><h2>All Tools by Category</h2></div><span id="count" aria-live="polite"></span></div>
<div class="filterbar"><div class="cats" role="tablist" aria-label="Filter by category">{catbtns}</div></div>
<div id="allTools">{sections}</div>
<div class="result empty" id="none" style="display:none"><b>No tools found</b>Try another word, or browse a category above.</div>
<div class="section-head"><div><span class="eyebrow2">Simple as 1, 2, 3</span><h2>How ToolNest works</h2></div></div>
<div class="steps"><div class="step" data-n="1"><div class="num"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg></div><h3>Pick a tool</h3><p>Search or browse {len(TOOLS)} tools across PDF, image, text, developer, calculator, generator and utility categories. Star your favorites for one-tap access.</p></div>
<div class="step" data-n="2"><div class="num"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 16V4M6 10l6-6 6 6M4 20h16"/></svg></div><h3>Add your file or text</h3><p>Drag and drop files or paste text. Everything is processed locally in your browser, so nothing is uploaded to a server.</p></div>
<div class="step" data-n="3"><div class="num"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v12M6 10l6 6 6-6M4 20h16"/></svg></div><h3>Download the result</h3><p>Copy the output or download it with a proper file name, ready to use. No watermark, no limits, no account.</p></div></div>
<div class="section-head"><div><span class="eyebrow2">Made for you</span><h2>Why ToolNest?</h2></div></div>
<div class="why">
<div class="why-card w1"><div class="wic"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></div><h3>Private by design</h3><p>Your files are processed on your own device. Nothing is uploaded, stored or tracked.</p></div>
<div class="why-card w2"><div class="wic"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2L4 14h6l-1 8 9-12h-6z"/></svg></div><h3>Fast and light</h3><p>No waiting for uploads or queues. Tools open instantly and work even on slow connections.</p></div>
<div class="why-card w3"><div class="wic"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v10M15 9.5c-.6-1-1.7-1.5-3-1.5-1.8 0-3 .9-3 2.2 0 3 6 1.6 6 4.1 0 1.3-1.3 2.2-3 2.2-1.4 0-2.6-.6-3.2-1.6"/></svg></div><h3>Truly free</h3><p>Every tool is free with no sign-up, no watermarks and no daily limits.</p></div>
<div class="why-card w4"><div class="wic"><svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg></div><h3>Beautiful on mobile</h3><p>Designed thumb-first for phones, with dark mode for comfortable night use.</p></div>
</div>
<div class="summary"><b>Summary:</b> ToolNest is a free toolbox of {len(TOOLS)} everyday utilities, from PDF and image tools to calculators, generators and everyday utilities, that run entirely in your browser.</div>
<div class="takeaways"><h2>Key Takeaways</h2><ul><li>Private by design: files are processed on your device, never uploaded</li><li>Free with no sign-up, watermarks or limits</li><li>Fast on phone and computer, with dark mode</li></ul></div>
</div></main>
<script>
var cards=[].slice.call(document.querySelectorAll('#allTools .card'));var activeCat='All Tools';
function apply(){{var q=document.getElementById('search').value.toLowerCase().trim();var shown=0;
cards.forEach(function(c){{var ok=(activeCat==='All Tools'||c.dataset.cat===activeCat)&&(!q||c.dataset.name.indexOf(q)>-1);c.style.display=ok?'':'none';if(ok)shown++;}});
document.querySelectorAll('.cat-section').forEach(function(sec){{var any=[].slice.call(sec.querySelectorAll('.card')).some(function(c){{return c.style.display!=='none';}});sec.style.display=any?'':'none';}});
document.body.classList.toggle('filtering',!!q||activeCat!=='All Tools');
document.getElementById('none').style.display=shown?'none':'block';
document.getElementById('count').textContent=(activeCat==='All Tools'&&!q)?cards.length+' tools in 7 categories':'Showing '+shown+' of '+cards.length+' tools';}}
document.getElementById('search').oninput=apply;document.getElementById('searchBtn').onclick=apply;
function setCat(cat,scroll){{activeCat=cat;document.querySelectorAll('.catbtn').forEach(function(x){{x.classList.toggle('on',x.dataset.cat===cat);}});apply();
try{{var u=new URL(location.href);var slugMap={{{",".join(chr(39)+c[0]+chr(39)+":"+chr(39)+c[1]+chr(39) for c in CATS)}}};
if(cat==='All Tools')u.searchParams.delete('cat');else u.searchParams.set('cat',slugMap[cat]);
history.replaceState(null,'',u.pathname+u.search+'#all-tools');}}catch(e){{}}
if(scroll)document.getElementById('all-tools').scrollIntoView({{behavior:'smooth'}});}}
document.querySelectorAll('.catbtn').forEach(function(b){{b.onclick=function(){{setCat(b.dataset.cat,false);}}}});
document.querySelectorAll('.popular button').forEach(function(b){{b.onclick=function(){{document.getElementById('search').value=b.dataset.q;apply();document.getElementById('all-tools').scrollIntoView({{behavior:'smooth'}});}}}});
function cloneInto(slugs,gridId,sectionId){{var grid=document.getElementById(gridId);grid.innerHTML='';var n=0;
slugs.forEach(function(slug){{var c=document.querySelector('#allTools .card[data-slug="'+slug+'"]');if(c){{var cl=c.cloneNode(true);cl.classList.add('in');grid.appendChild(cl);n++;}}}});
document.getElementById(sectionId).classList.toggle('show',n>0);}}
window.tnRefreshHome=function(){{var favs=[];try{{favs=JSON.parse(localStorage.getItem('tn-favs')||'[]')}}catch(e){{}}
var recent=[];try{{recent=JSON.parse(localStorage.getItem('tn-recent')||'[]')}}catch(e){{}}
cloneInto(favs,'favGrid','favSection');cloneInto(recent,'recentGrid','recentSection');}};
window.tnRefreshHome();
(function(){{var slugMap={{{",".join(chr(39)+c[1]+chr(39)+":"+chr(39)+c[0]+chr(39) for c in CATS)}}};
var want=new URLSearchParams(location.search).get('cat');
if(!want&&location.hash.indexOf('#cat-')===0)want=location.hash.slice(5);
if(want&&slugMap[want])setCat(slugMap[want],false);else apply();
if(location.hash==='#search'){{var si=document.getElementById('search');si.scrollIntoView();setTimeout(function(){{si.focus();}},350);}}}})();
</script>'''+footer()
(ROOT/"index.html").write_text(hub())
for t in TOOLS:(ROOT/f"{t[0]}.html").write_text(tool_page(t))
urls=[DOMAIN+"/"]+[f"{DOMAIN}/{t[0]}.html" for t in TOOLS]+[f"{DOMAIN}/{x}.html" for x in ("about","privacy","contact")]
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{u}</loc></url>\n" for u in urls)+"</urlset>\n")
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /toolnest/admin.html\nSitemap: {DOMAIN}/sitemap.xml\n")
(ROOT/"render.yaml").write_text("services:\n  - type: web\n    name: toolnest\n    runtime: static\n    buildCommand: \"\"\n    staticPublishPath: .\n")
(ROOT/"logo.svg").write_text(LOGO)

def simple_page(slug,title,desc,body):
    return head(f"{title} | ToolNest",desc,f"/{slug}.html")+header(slug)+f'<main class="tool"><div class="wrap"><div class="crumb"><a href="index.html">Home</a> › {title}</div><h1>{title}</h1><div class="panel">{body}</div></div></main>'+footer()
(ROOT/"about.html").write_text(simple_page("about","About ToolNest","About ToolNest: free online tools that run in your browser, private by design.",
"<p>ToolNest is a free toolbox of everyday utilities: PDF, image, text, developer, calculator, generator and utility tools. Everything runs in your browser, so your files are never uploaded.</p><p>Some tools download an AI model on first use (Background Remover, AI Upscale) and cache it on your device. The processing still happens locally.</p><p><a href=\"index.html\">Browse all tools</a></p>"))
(ROOT/"privacy.html").write_text(simple_page("privacy","Privacy Policy","ToolNest privacy: files are processed in your browser and never uploaded.",
"<p><b>Your files stay on your device.</b> PDF, image and text tools process everything locally in your browser. We do not upload, store or sell your files or text.</p><p>Favorites, recently used tools, notepad notes, usage counters and admin settings are stored in your browser local storage on your device only.</p><p>Exceptions that use the network: Temp Mail uses the Guerrilla Mail service, so messages sent to your temporary address are received and stored by that third-party service, not privately on your device. Currency Converter fetches live exchange rates, AI tools download their model files once from a CDN, and fonts and libraries load from CDNs. Your photos and documents are not sent with those requests.</p><p>Hosting is GitHub Pages, which may log standard web server data such as IP address and browser type.</p>"))
(ROOT/"contact.html").write_text(simple_page("contact","Contact","Contact ToolNest for feedback, bug reports and tool requests.",
"<p>Found a bug, or want a new tool? Open an issue on GitHub and describe what happened, which tool, and your phone or browser.</p><p><a class=\"btn\" href=\"https://github.com/Muddasir0994/toolnest/issues\" target=\"_blank\" rel=\"noopener\">Open a GitHub Issue</a></p>"))
(ROOT/"404.html").write_text(head("Page Not Found | ToolNest","This ToolNest page does not exist. Browse free online tools instead.","/404.html")+header()+
'<main class="tool"><div class="wrap" style="text-align:center;padding:60px 0"><div style="font-size:76px">🪹</div><h1>404: This egg is empty</h1><p>The page you wanted is not in the nest. It may have moved, or the link may be wrong.</p><div class="row" style="justify-content:center"><a class="btn" href="index.html">Browse All Tools</a><a class="btn ghost" href="background-remover.html">Try AI Background Remover</a></div></div></main>'+footer())
(ROOT/"manifest.webmanifest").write_text(json.dumps({"name":"ToolNest: Free Online Tools","short_name":"ToolNest","start_url":"./index.html","scope":"./","display":"standalone","background_color":"#2a1668","theme_color":"#2a1668","icons":[{"src":"logo.svg","sizes":"any","type":"image/svg+xml","purpose":"any"}]},indent=2))
(ROOT/"sw.js").write_text("""const V='toolnest-v2026-12-18-5';
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(['./','./index.html','./assets/style.css','./assets/app.js','./assets/config.js','./assets/layers.js','./logo.svg'])).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin)return;
e.respondWith(fetch(e.request).then(r=>{const copy=r.clone();caches.open(V).then(c=>c.put(e.request,copy));return r;}).catch(()=>caches.match(e.request).then(m=>m||caches.match('./index.html'))));});
""")


# ---- Layers config: tools.config.json is the single source of truth ----
FEATURED={"online-timer","temp-mail","background-remover","image-enhancement","pdf-merge","image-compressor","qr-code-generator","password-generator","word-counter","online-notepad","currency-converter","passport-photo-maker"}
cfg_path=ROOT/"tools.config.json"
try: CFG=json.loads(cfg_path.read_text())
except Exception: CFG={}
CFG.setdefault("version",1)
CFG.setdefault("site",{"name":"ToolNest","proPrice":"$4.99/month","adminPasswordHash":"34130fada05f82baa424398d3def64b9895ab331ec0cea7591314716d8befa40"})
CFG.setdefault("tiers",{"guest":{"label":"Guest","maxFileMB":50,"dailyUses":None},
"free":{"label":"Free Account","maxFileMB":100,"dailyUses":None},
"pro":{"label":"Pro","maxFileMB":500,"dailyUses":None}})
CFG.setdefault("tools",{})
for i,t in enumerate(TOOLS):
    c=CFG["tools"].setdefault(t[0],{})
    c.setdefault("tier","free"); c.setdefault("enabled",True)
    c.setdefault("featured",t[0] in FEATURED); c.setdefault("order",i+1)
    c["category"]=t[2]; c["title"]=t[1]
    c.setdefault("limits",{"maxFileMB":None,"dailyUses":None})
cfg_path.write_text(json.dumps(CFG,indent=2))
(ROOT/"assets/config.js").write_text("window.TN_CONFIG="+json.dumps(CFG)+";\n")

def admin_page():
    return head("ToolNest Admin Panel","Control ToolNest tools, tiers and limits.","/admin.html")+header("admin")+"""
<main class="admin-wrap">
<div id="loginBox" class="login-box"><div class="login-ic">🛠</div><h1>Admin Panel</h1>
<p class="muted">Enter the admin password to control tools, tiers and limits.<br>
Client-side gate only until a backend is connected. Default password: <b>toolnest-admin</b> (change it below after login).</p>
<label class="f" style="text-align:left">Password</label><input type="password" id="pw" autocomplete="current-password">
<div class="row" style="justify-content:center"><button class="btn" id="loginBtn">Login</button></div>
<p class="muted" id="loginErr"></p></div>
<div id="dash" style="display:none">
<div class="section-head"><h2>🛠 ToolNest Admin</h2><span>Changes apply across the site immediately on this device. Export the config and commit it as tools.config.json to make changes permanent for everyone.</span></div>
<div class="stats-strip" style="margin:18px 0" id="stats"></div>
<div class="admin-bar">
<input type="text" id="q" placeholder="Search tools..." style="max-width:240px">
<select id="tierFilter" style="max-width:170px"><option value="">All tiers</option><option value="free">Free</option><option value="pro">Pro</option><option value="locked">Locked</option></select>
<label class="muted">Preview as
<select id="previewTier" style="width:auto"><option value="guest">Guest</option><option value="free">Free Account</option><option value="pro">Pro</option></select></label>
<span class="spacer"></span>
<button class="btn ghost" id="exportBtn">Export Config</button>
<button class="btn ghost" id="importBtn">Import Config</button>
<input type="file" id="importFile" accept="application/json" hidden>
<button class="btn ghost" id="resetCfg">Reset Overrides</button>
<button class="btn ghost" id="resetUsage">Reset Usage</button>
<button class="btn ghost" id="logoutBtn">Logout</button></div>
<div class="table-scroll"><table class="admin-table"><thead><tr>
<th>Tool</th><th>Category</th><th>Tier</th><th>Enabled</th><th>Featured</th><th>Order</th><th>Max file MB</th><th>Daily uses</th><th>Used today</th>
</tr></thead><tbody id="rows"></tbody></table></div>
<div class="panel" style="margin-top:24px"><h2 style="margin-top:0">Change Admin Password</h2>
<p class="muted">Stored as a SHA-256 hash in the config override on this device. Export the config to make it permanent.</p>
<div class="cols"><div><label class="f">New password</label><input type="password" id="newPw"></div>
<div><label class="f">Confirm</label><input type="password" id="newPw2"></div></div>
<div class="row"><button class="btn" id="pwBtn">Change Password</button></div></div>
<p class="muted">Security note: this panel and tier locking run in the browser because ToolNest is a static site. They control the experience, not access to code. Real paid locking needs the backend described in README.md.</p>
</div></main>
<script>
function cfg(){return window.TN_LAYERS.config;}
async function sha(t){var b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(t));
return [].slice.call(new Uint8Array(b)).map(function(x){return x.toString(16).padStart(2,'0')}).join('');}
function save(){localStorage.setItem('tn-config-override',JSON.stringify(cfg()));renderStats();}
function showDash(){document.getElementById('loginBox').style.display='none';document.getElementById('dash').style.display='block';render();}
document.getElementById('loginBtn').onclick=async function(){
var h=await sha(document.getElementById('pw').value);
if(h===cfg().site.adminPasswordHash){sessionStorage.setItem('tn-admin','1');showDash();}
else document.getElementById('loginErr').textContent='Wrong password.';};
document.getElementById('pw').addEventListener('keydown',function(e){if(e.key==='Enter')document.getElementById('loginBtn').click();});
document.getElementById('logoutBtn').onclick=function(){sessionStorage.removeItem('tn-admin');location.reload();};
function renderStats(){var tools=cfg().tools;var slugs=Object.keys(tools);
var by=function(f){return slugs.filter(function(s){return f(tools[s])}).length;};
var u=window.TN_LAYERS.usage();var usedToday=Object.values(u.counts).reduce(function(a,b){return a+b},0);
document.getElementById('stats').innerHTML=
[['Total tools',slugs.length],['Free',by(function(c){return c.tier==='free'})],
['Pro',by(function(c){return c.tier==='pro'})],['Locked',by(function(c){return c.tier==='locked'})],
['Disabled',by(function(c){return c.enabled===false})],['Featured',by(function(c){return c.featured})],
['Uses today (this device)',usedToday]]
.map(function(x){return '<div class="stat"><b>'+x[1]+'</b><span>'+x[0]+'</span></div>'}).join('');}
function render(){renderStats();
document.getElementById('previewTier').value=localStorage.getItem('tn-user-tier')||'guest';
var q=document.getElementById('q').value.toLowerCase();var tf=document.getElementById('tierFilter').value;
var u=window.TN_LAYERS.usage();var tools=cfg().tools;
var slugs=Object.keys(tools).sort(function(a,b){return (tools[a].order||999)-(tools[b].order||999);});
var html='';
slugs.forEach(function(slug){var c=tools[slug];
if(q&&(c.title+' '+slug+' '+c.category).toLowerCase().indexOf(q)<0)return;
if(tf&&c.tier!==tf)return;
html+='<tr data-slug="'+slug+'"><td><b>'+c.title+'</b><br><small class="muted">'+slug+'</small></td><td>'+c.category+'</td>'+
'<td><select class="f-tier"><option value="free"'+(c.tier==='free'?' selected':'')+'>Free</option><option value="pro"'+(c.tier==='pro'?' selected':'')+'>Pro</option><option value="locked"'+(c.tier==='locked'?' selected':'')+'>Locked</option></select></td>'+
'<td><label class="switch"><input type="checkbox" class="f-enabled"'+(c.enabled!==false?' checked':'')+'><i></i></label></td>'+
'<td><label class="switch"><input type="checkbox" class="f-featured"'+(c.featured?' checked':'')+'><i></i></label></td>'+
'<td><input type="number" class="f-order" value="'+(c.order||'')+'"></td>'+
'<td><input type="number" class="f-mb" placeholder="plan" value="'+(c.limits&&c.limits.maxFileMB||'')+'"></td>'+
'<td><input type="number" class="f-daily" placeholder="∞" value="'+(c.limits&&c.limits.dailyUses||'')+'"></td>'+
'<td>'+(u.counts[slug]||0)+'</td></tr>';});
document.getElementById('rows').innerHTML=html||'<tr><td colspan="9">No tools match.</td></tr>';
document.querySelectorAll('#rows tr[data-slug]').forEach(function(tr){var slug=tr.dataset.slug;var c=cfg().tools[slug];
tr.querySelector('.f-tier').onchange=function(){c.tier=this.value;save();toast(c.title+' is now '+this.value);};
tr.querySelector('.f-enabled').onchange=function(){c.enabled=this.checked;save();};
tr.querySelector('.f-featured').onchange=function(){c.featured=this.checked;save();};
tr.querySelector('.f-order').onchange=function(){c.order=+this.value||999;save();};
tr.querySelector('.f-mb').onchange=function(){c.limits=c.limits||{};c.limits.maxFileMB=this.value?+this.value:null;save();};
tr.querySelector('.f-daily').onchange=function(){c.limits=c.limits||{};c.limits.dailyUses=this.value?+this.value:null;save();};});}
document.getElementById('q').oninput=render;
document.getElementById('tierFilter').onchange=render;
document.getElementById('previewTier').onchange=function(){localStorage.setItem('tn-user-tier',this.value);toast('Previewing as '+this.value);};
document.getElementById('exportBtn').onclick=function(){
downloadBlob(new Blob([JSON.stringify(cfg(),null,2)],{type:'application/json'}),'tools.config.json');
toast('Commit this as tools.config.json and rebuild to deploy');};
document.getElementById('importBtn').onclick=function(){document.getElementById('importFile').click();};
document.getElementById('importFile').onchange=function(){var f=this.files[0];if(!f)return;
f.text().then(function(t){try{var parsed=JSON.parse(t);if(!parsed.tools)throw new Error('No tools key');
localStorage.setItem('tn-config-override',JSON.stringify(parsed));location.reload();}
catch(e){toast('Invalid config: '+e.message);}});};
document.getElementById('resetCfg').onclick=function(){if(confirm('Remove all local config overrides?')){localStorage.removeItem('tn-config-override');location.reload();}};
document.getElementById('resetUsage').onclick=function(){localStorage.removeItem('tn-usage');render();toast('Usage counters reset');};
document.getElementById('pwBtn').onclick=async function(){var a=document.getElementById('newPw').value,b=document.getElementById('newPw2').value;
if(a.length<6){toast('Password must be at least 6 characters');return;}
if(a!==b){toast('Passwords do not match');return;}
cfg().site.adminPasswordHash=await sha(a);save();toast('Admin password changed');};
if(sessionStorage.getItem('tn-admin')==='1')showDash();
</script>"""+footer()
(ROOT/"admin.html").write_text(admin_page())

print("built",len(TOOLS),"tools + admin")
