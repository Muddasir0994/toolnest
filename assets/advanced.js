/* ToolNest Advanced layer: per-tool advanced features + general power layer.
   Loaded on every page; activates only on tool pages (body[data-tool]).
   Respects Layers locking: locked/pro/disabled tools get no advanced panel. */
(function(){
'use strict';
var slug=document.body&&document.body.dataset?document.body.dataset.tool:'';
if(!slug)return;
function $(id){return document.getElementById(id);}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function el(html){var d=document.createElement('div');d.innerHTML=html;return d.firstElementChild;}
function on(root,sel,ev,fn){var n=root.querySelector(sel);if(n)n.addEventListener(ev,fn);return n;}
function val(id){var n=$(id);return n?n.value:'';}
function setVal(id,v){var n=$(id);if(n){n.value=v;n.dispatchEvent(new Event('input',{bubbles:true}));n.dispatchEvent(new Event('change',{bubbles:true}));}}
function mainText(){var t=document.querySelector('.panel textarea');return t?t.value:'';}
function setMainText(v){var t=document.querySelector('.panel textarea');if(t){t.value=v;t.dispatchEvent(new Event('input',{bubbles:true}));t.focus();}}
function resultText(){
  var ids=['o','out','result','output'];
  for(var i=0;i<ids.length;i++){var n=$(ids[i]);if(n){var v=(n.value!==undefined&&n.tagName!=='DIV')?n.value:n.innerText;if(v&&v.trim())return v.trim();}}
  var tas=document.querySelectorAll('.panel textarea');
  if(tas.length>1&&tas[tas.length-1].value.trim())return tas[tas.length-1].value.trim();
  return '';}
function dlText(text,name){downloadBlob(new Blob([text],{type:'text/plain;charset=utf-8'}),name||(slug+'-result.txt'));}
function stats(text){
  var words=(text.match(/\S+/g)||[]).length;
  var sentences=(text.match(/[^.!?]+[.!?]+/g)||[]).length;
  var paras=text.split(/\n\s*\n/).filter(function(p){return p.trim();}).length;
  var lines=text?text.split('\n').length:0;
  return{words:words,chars:text.length,charsNoSpace:text.replace(/\s/g,'').length,
    sentences:sentences,paragraphs:paras,lines:lines,
    readingMin:words/200,speakingMin:words/130,
    avgWord:words?(text.replace(/\s/g,'').length/words):0};}
function fmtTime(min){if(min<1)return Math.max(1,Math.round(min*60))+' sec';return min.toFixed(1)+' min';}
function loadImg(file){return new Promise(function(res,rej){var img=new Image();
  img.onload=function(){res(img);};img.onerror=function(){rej(new Error('Could not read image'));};
  img.src=URL.createObjectURL(file);});}
function canvasBlob(c,type,q){return new Promise(function(res){c.toBlob(res,type,q);});}
function guardFiles(files){
  try{var lim=window.TN_LAYERS&&window.TN_LAYERS.config?null:null;}catch(e){}
  var maxMB=50;try{var cfg=window.TN_LAYERS.config;var tier=window.TN_LAYERS.userTier();
    maxMB=(cfg.tiers[tier]&&cfg.tiers[tier].maxFileMB)||50;
    var tc=cfg.tools[slug];if(tc&&tc.limits&&tc.limits.maxFileMB)maxMB=tc.limits.maxFileMB;}catch(e){}
  for(var i=0;i<files.length;i++){if(files[i].size>maxMB*1048576){
    toast('File too large for your plan (max '+maxMB+' MB)');return false;}}
  return true;}
async function zipDownload(items,zipName){
  if(typeof JSZip==='undefined'){toast('ZIP library still loading, try again in a moment');return;}
  var zip=new JSZip();items.forEach(function(it){zip.file(it.name,it.blob);});
  var blob=await zip.generateAsync({type:'blob'});downloadBlob(blob,zipName);}
function pdfjs(){if(window.pdfjsLib){pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';return pdfjsLib;}return null;}
async function pdfThumbs(file,container,onPick,scale){
  var lib=pdfjs();if(!lib){container.innerHTML='<div class="errbox">PDF preview library still loading. Try again in a moment.</div>';return null;}
  container.innerHTML='<p class="muted">Rendering page previews...</p>';
  var pdf=await lib.getDocument({data:await file.arrayBuffer()}).promise;
  container.innerHTML='';
  var grid=el('<div class="adv-thumbs"></div>');container.appendChild(grid);
  for(var i=1;i<=pdf.numPages;i++){
    var page=await pdf.getPage(i);var vp=page.getViewport({scale:scale||0.32});
    var c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;
    await page.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
    (function(n,canvas){var item=el('<button type="button" class="adv-thumb" aria-label="Page '+n+'"></button>');
      item.appendChild(canvas);item.insertAdjacentHTML('beforeend','<span>Page '+n+'</span>');
      item.onclick=function(){onPick(n,item);};grid.appendChild(item);})(i,c);
  }
  return pdf;}
function parseRange(s,max){var out=[];(s||'').split(',').forEach(function(p){p=p.trim();if(!p)return;
  var m=p.match(/^(\d+)-(\d+)$/);if(m){for(var i=+m[1];i<=+m[2];i++)if(i>=1&&i<=max)out.push(i);}
  else if(/^\d+$/.test(p)){var n=+p;if(n>=1&&n<=max)out.push(n);}});return out;}
function rangeString(nums){nums=nums.slice().sort(function(a,b){return a-b;});var parts=[],start=null,prev=null;
  nums.forEach(function(n){if(start===null){start=prev=n;}else if(n===prev+1){prev=n;}
    else{parts.push(start===prev?''+start:start+'-'+prev);start=prev=n;}});
  if(start!==null)parts.push(start===prev?''+start:start+'-'+prev);return parts.join(',');}

/* ---------- General power layer ---------- */
function generalLayer(panel){
  var bar=el('<div class="adv-bar" role="toolbar" aria-label="Advanced actions"></div>');
  var hasText=!!panel.querySelector('textarea');
  var hasFile=!!panel.querySelector('input[type=file]');
  bar.innerHTML=
    (hasText?'<button type="button" data-a="paste">📋 Paste</button>':'')+
    '<button type="button" data-a="copy">Copy Result</button>'+
    '<button type="button" data-a="dl">Download Result</button>'+
    (hasText?'<button type="button" data-a="hist">🕘 History</button>':'')+
    '<button type="button" data-a="clear">Reset</button>'+
    '<span class="adv-keys" title="Keyboard shortcuts">Ctrl+Enter run · Ctrl+S download</span>';
  panel.parentNode.insertBefore(bar,panel);
  var histBox=el('<div class="adv-hist" style="display:none"></div>');
  panel.parentNode.insertBefore(histBox,panel.nextSibling);
  function hist(){try{return JSON.parse(localStorage.getItem('tn-hist-'+slug)||'[]');}catch(e){return[];}}
  function saveHist(){
    if(!hasText)return;var v=mainText().trim();if(v.length<3)return;
    var h=hist().filter(function(x){return x!==v;});h.unshift(v);
    try{localStorage.setItem('tn-hist-'+slug,JSON.stringify(h.slice(0,10)));}catch(e){}}
  var deb=null;
  panel.addEventListener('input',function(){clearTimeout(deb);deb=setTimeout(saveHist,1500);});
  bar.addEventListener('click',async function(e){
    var b=e.target.closest('button');if(!b)return;var a=b.dataset.a;
    if(a==='paste'){try{var t=await navigator.clipboard.readText();
      if(t){setMainText(t);toast('Pasted from clipboard');}else toast('Clipboard is empty');}
      catch(err){toast('Paste blocked by browser, press Ctrl+V in the box');var ta=panel.querySelector('textarea');if(ta)ta.focus();}}
    if(a==='copy'){var r=resultText()||mainText();if(r)copyText(r);else toast('Nothing to copy yet');}
    if(a==='dl'){var r2=resultText()||mainText();if(r2)dlText(r2);else toast('Nothing to download yet');}
    if(a==='clear'){panel.querySelectorAll('textarea,input[type=text],input[type=number]').forEach(function(n){
        if(n.id!=='title'||slug==='online-notepad')n.value='';n.dispatchEvent(new Event('input',{bubbles:true}));});
      toast('Cleared');}
    if(a==='hist'){var h=hist();
      if(histBox.style.display!=='none'){histBox.style.display='none';return;}
      histBox.style.display='block';
      histBox.innerHTML='<b>Recent inputs on this device</b>'+(h.length?h.map(function(x,i){
        return '<div class="adv-hist-item"><span>'+esc(x.slice(0,110))+(x.length>110?'...':'')+'</span>'+
        '<button type="button" data-i="'+i+'">Restore</button></div>';}).join('')
        :'<p class="muted">Nothing saved yet. Type something and it will appear here.</p>');
      histBox.querySelectorAll('button[data-i]').forEach(function(btn){
        btn.onclick=function(){setMainText(h[+btn.dataset.i]);histBox.style.display='none';toast('Restored from history');};});}
  });
  document.addEventListener('keydown',function(e){
    if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){var go=$('go')||panel.querySelector('.btn');
      if(go){e.preventDefault();go.click();}}
    if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='s'){var r=resultText()||mainText();
      if(r){e.preventDefault();dlText(r);}}});
  /* paste files/images anywhere on the page into the tool file input */
  if(hasFile){document.addEventListener('paste',function(e){
    var files=e.clipboardData&&e.clipboardData.files;
    if(files&&files.length){var inp=panel.querySelector('input[type=file]');
      if(inp){try{var dt=new DataTransfer();
        for(var i=0;i<files.length;i++)dt.items.add(files[i]);
        inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));
        toast('File pasted from clipboard');}catch(err){}}}});
    /* drop files anywhere on panel */
    panel.addEventListener('dragover',function(e){e.preventDefault();});
    panel.addEventListener('drop',function(e){
      if(e.target.closest&&e.target.closest('.drop'))return;
      e.preventDefault();var files=e.dataTransfer.files;
      var inp=panel.querySelector('input[type=file]');
      if(inp&&files.length){try{var dt=new DataTransfer();
        for(var i=0;i<files.length;i++)dt.items.add(files[i]);
        inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));}catch(err){}}});}
  /* accessibility labels */
  panel.querySelectorAll('input,textarea,select').forEach(function(n){
    if(!n.getAttribute('aria-label')&&n.id)n.setAttribute('aria-label',n.id.replace(/[-_]/g,' '));});
}

/* ---------- Advanced registry ---------- */
var ADV={};
function advFile(id,label,accept,multiple){
  return '<label class="f">'+label+'</label><input type="file" id="'+id+'" accept="'+accept+'"'+(multiple?' multiple':'')+'>';}
function advOut(id){return '<div class="result" id="'+id+'" aria-live="polite"></div>';}

/* ===== PDF ===== */
ADV['pdf-merge']={title:'Inspect PDFs, add page numbers or a watermark',html:
  advFile('adv-files','PDF files to inspect','application/pdf',true)+
  '<div class="cols"><div><label class="f">Page number position</label><select id="adv-pos"><option value="bottom-center">Bottom center</option><option value="bottom-right">Bottom right</option><option value="top-center">Top center</option></select></div>'+
  '<div><label class="f">Watermark text (optional)</label><input type="text" id="adv-wm" placeholder="CONFIDENTIAL"></div></div>'+
  '<div class="row"><button class="btn ghost" id="adv-inspect">Inspect Files</button><button class="btn" id="adv-stamp">Add Numbers / Watermark</button></div>'+advOut('adv-out'),
  init:function(root){
    on(root,'#adv-inspect','click',async function(){
      var files=$('adv-files').files;if(!files.length){toast('Choose PDF files first');return;}
      if(!guardFiles(files))return;var rows=[];
      for(var i=0;i<files.length;i++){try{var d=await PDFLib.PDFDocument.load(await files[i].arrayBuffer(),{ignoreEncryption:true});
        rows.push('<tr><td>'+esc(files[i].name)+'</td><td>'+d.getPageCount()+'</td><td>'+fmtBytes(files[i].size)+'</td><td>'+esc(d.getTitle()||'-')+'</td><td>'+esc(d.getAuthor()||'-')+'</td></tr>');}
        catch(e){rows.push('<tr><td>'+esc(files[i].name)+'</td><td colspan="4">Could not read: '+esc(e.message)+'</td></tr>');}}
      $('adv-out').innerHTML='<div class="adv-tablewrap"><table class="adv-table"><tr><th>File</th><th>Pages</th><th>Size</th><th>Title</th><th>Author</th></tr>'+rows.join('')+'</table></div>';});
    on(root,'#adv-stamp','click',async function(){
      var files=$('adv-files').files;if(!files.length){toast('Choose a PDF first');return;}
      if(!guardFiles(files))return;
      try{var doc=await PDFLib.PDFDocument.load(await files[0].arrayBuffer());
        var font=await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
        var pos=$('adv-pos').value,wm=$('adv-wm').value.trim();
        doc.getPages().forEach(function(page,i){var s=page.getSize();var label=(i+1)+' / '+doc.getPageCount();
          var w=font.widthOfTextAtSize(label,11);
          var x=pos==='bottom-right'?s.width-w-28:(s.width-w)/2;
          var y=pos==='top-center'?s.height-26:22;
          page.drawText(label,{x:x,y:y,size:11,font:font,color:PDFLib.rgb(0.25,0.25,0.35)});
          if(wm){var ww=font.widthOfTextAtSize(wm,44);
            page.drawText(wm,{x:(s.width-ww)/2,y:s.height/2,size:44,font:font,
              color:PDFLib.rgb(0.85,0.2,0.2),opacity:0.16,rotate:PDFLib.degrees(32)});}});
        downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'numbered-'+files[0].name);
      }catch(e){toast('Could not process PDF: '+e.message+' (password-protected PDFs cannot be edited)');}});}};
ADV['pdf-split']={title:'Pick pages visually',html:
  '<p class="muted">Choose the same PDF here to see page thumbnails. Click pages to select them, the page box above fills automatically.</p>'+
  advFile('adv-file','PDF for page previews','application/pdf')+
  '<div class="row"><button class="btn ghost" id="adv-all">Select All</button><button class="btn ghost" id="adv-odd">Odd Pages</button><button class="btn ghost" id="adv-even">Even Pages</button><button class="btn ghost" id="adv-none">Clear</button></div>'+
  '<div id="adv-thumbs"></div>'+advOut('adv-out'),
  init:function(root){var selected={},total=0;
    function sync(){var nums=Object.keys(selected).filter(function(k){return selected[k];}).map(Number);
      setVal('pages',rangeString(nums));
      $('adv-out').innerHTML=nums.length?'<b>'+nums.length+' of '+total+' pages selected:</b> '+esc(rangeString(nums)):'No pages selected.';
      root.querySelectorAll('.adv-thumb').forEach(function(t,i){t.classList.toggle('sel',!!selected[i+1]);});}
    on(root,'#adv-file','change',async function(){var f=this.files[0];if(!f||!guardFiles([f]))return;
      selected={};var pdf=await pdfThumbs(f,$('adv-thumbs'),function(n){selected[n]=!selected[n];sync();});
      if(pdf){total=pdf.numPages;sync();}});
    function pick(fn){for(var i=1;i<=total;i++)selected[i]=fn(i);sync();}
    on(root,'#adv-all','click',function(){pick(function(){return true;});});
    on(root,'#adv-odd','click',function(){pick(function(i){return i%2===1;});});
    on(root,'#adv-even','click',function(){pick(function(i){return i%2===0;});});
    on(root,'#adv-none','click',function(){pick(function(){return false;});});}};
ADV['pdf-to-images']={title:'Format, quality, page range and ZIP download',html:
  advFile('adv-file','PDF file','application/pdf')+
  '<div class="cols"><div><label class="f">Format</label><select id="adv-fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div>'+
  '<div><label class="f">Scale</label><select id="adv-scale"><option value="1">1x screen</option><option value="2" selected>2x sharp</option><option value="3">3x print</option></select></div>'+
  '<div><label class="f">Pages (blank = all)</label><input type="text" id="adv-pages" placeholder="1-3,5"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Convert and Download ZIP</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',async function(){
    var f=$('adv-file').files[0];if(!f){toast('Choose a PDF first');return;}
    if(!guardFiles([f]))return;var lib=pdfjs();if(!lib){toast('PDF library loading, retry');return;}
    var fmt=$('adv-fmt').value,ext=fmt.split('/')[1].replace('jpeg','jpg'),scale=+$('adv-scale').value;
    var pdf=await lib.getDocument({data:await f.arrayBuffer()}).promise;
    var pages=parseRange($('adv-pages').value,pdf.numPages);
    if(!pages.length)pages=Array.from({length:pdf.numPages},function(_,i){return i+1;});
    var items=[];
    for(var k=0;k<pages.length;k++){var i=pages[k];
      tnProgress($('adv-out'),k/pages.length*100,'Rendering page '+i+' of '+pdf.numPages+'...');
      var page=await pdf.getPage(i);var vp=page.getViewport({scale:scale});
      var c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;
      var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);
      await page.render({canvasContext:ctx,viewport:vp}).promise;
      items.push({name:'page-'+i+'.'+ext,blob:await canvasBlob(c,fmt,0.92)});}
    $('adv-out').innerHTML='<b>'+items.length+' pages converted</b> at '+scale+'x as '+ext.toUpperCase()+'.';
    if(items.length===1)downloadBlob(items[0].blob,items[0].name);
    else await zipDownload(items,'pdf-pages.zip');});}};
ADV['pdf-rotate']={title:'Rotate pages one by one',html:
  '<p class="muted">Load a PDF, click a page thumbnail to rotate just that page by 90 degrees, then download.</p>'+
  advFile('adv-file','PDF file','application/pdf')+'<div id="adv-thumbs"></div>'+
  '<div class="row"><button class="btn" id="adv-go">Download Rotated PDF</button></div>'+advOut('adv-out'),
  init:function(root){var file=null,rots={};
    on(root,'#adv-file','change',async function(){file=this.files[0];rots={};
      if(!file||!guardFiles([file]))return;
      await pdfThumbs(file,$('adv-thumbs'),function(n,item){
        rots[n]=((rots[n]||0)+90)%360;
        var c=item.querySelector('canvas');if(c)c.style.transform='rotate('+rots[n]+'deg)';
        $('adv-out').textContent='Page '+n+' will rotate '+rots[n]+' degrees.';});});
    on(root,'#adv-go','click',async function(){if(!file){toast('Choose a PDF first');return;}
      try{var doc=await PDFLib.PDFDocument.load(await file.arrayBuffer());
        doc.getPages().forEach(function(page,i){var r=rots[i+1]||0;
          if(r)page.setRotation(PDFLib.degrees((page.getRotation().angle+r)%360));});
        downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'rotated-'+file.name);
      }catch(e){toast('Could not rotate: '+e.message);}});}};
ADV['image-to-pdf']={title:'Page size, margins, fit and page numbers',html:
  advFile('adv-files','Images','image/*',true)+
  '<div class="cols"><div><label class="f">Page size</label><select id="adv-size"><option value="a4">A4</option><option value="letter">Letter</option><option value="fit">Fit image exactly</option></select></div>'+
  '<div><label class="f">Margin (points)</label><input type="number" id="adv-margin" value="36" min="0" max="144"></div>'+
  '<div><label class="f">Orientation</label><select id="adv-orient"><option value="auto">Auto per image</option><option value="portrait">Portrait</option><option value="landscape">Landscape</option></select></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-nums" checked> Add page numbers</label>'+
  '<div class="row"><button class="btn" id="adv-go">Build PDF</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',async function(){
    var files=[].slice.call($('adv-files').files);
    if(!files.length){toast('Choose images first');return;}
    if(!guardFiles(files))return;
    var doc=await PDFLib.PDFDocument.create();
    var font=await doc.embedFont(PDFLib.StandardFonts.Helvetica);
    var margin=Math.max(0,+$('adv-margin').value||0),mode=$('adv-size').value,orient=$('adv-orient').value;
    for(var i=0;i<files.length;i++){tnProgress($('adv-out'),i/files.length*100,'Adding '+files[i].name+'...');
      var bytes=await files[i].arrayBuffer();var img;
      try{img=files[i].type==='image/png'?await doc.embedPng(bytes):await doc.embedJpg(bytes);}
      catch(e){var bmp=await loadImg(files[i]);var c=document.createElement('canvas');
        c.width=bmp.naturalWidth;c.height=bmp.naturalHeight;c.getContext('2d').drawImage(bmp,0,0);
        img=await doc.embedJpg(await (await canvasBlob(c,'image/jpeg',0.92)).arrayBuffer());}
      var pw,ph;
      if(mode==='fit'){pw=img.width+margin*2;ph=img.height+margin*2;}
      else{var base=mode==='letter'?[612,792]:[595,842];
        var land=orient==='landscape'||(orient==='auto'&&img.width>img.height);
        pw=land?base[1]:base[0];ph=land?base[0]:base[1];}
      var page=doc.addPage([pw,ph]);
      var scale=Math.min((pw-margin*2)/img.width,(ph-margin*2)/img.height);
      var w=img.width*scale,h=img.height*scale;
      page.drawImage(img,{x:(pw-w)/2,y:(ph-h)/2,width:w,height:h});
      if($('adv-nums').checked){var label=(i+1)+' / '+files.length;
        page.drawText(label,{x:(pw-font.widthOfTextAtSize(label,10))/2,y:18,size:10,font:font,color:PDFLib.rgb(0.4,0.4,0.45)});}}
    $('adv-out').innerHTML='<b>'+files.length+' images</b> placed in PDF.';
    downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'images.pdf');});}};
ADV['pdf-compressor']={title:'Target size helper and PDF info',html:
  advFile('adv-file','PDF to inspect','application/pdf')+
  '<div class="cols"><div><label class="f">Target size (KB)</label><input type="number" id="adv-target" value="500" min="50"></div></div>'+
  '<div class="row"><button class="btn ghost" id="adv-info">Inspect and Recommend Mode</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-info','click',async function(){
    var f=$('adv-file').files[0];if(!f){toast('Choose a PDF first');return;}
    if(!guardFiles([f]))return;
    try{var d=await PDFLib.PDFDocument.load(await f.arrayBuffer(),{ignoreEncryption:true});
      var pages=d.getPageCount(),kb=f.size/1024,target=+$('adv-target').value||500;
      var per=kb/pages,rec,mode;
      if(kb<=target){rec='Already under your target. Lossless mode keeps text selectable.';mode='lossless';}
      else if(per>400){rec='Large scanned pages. Tiny mode gives the biggest saving.';mode='tiny';}
      else if(per>180){rec='Small mode should get close to your target.';mode='small';}
      else{rec='Balanced mode keeps good quality with a solid saving.';mode='balanced';}
      var sel=$('mode');if(sel&&[].some.call(sel.options,function(o){return o.value===mode;}))sel.value=mode;
      $('adv-out').innerHTML='<b>'+esc(f.name)+'</b><br>Pages: '+pages+' · Size: '+fmtBytes(f.size)+
        ' · Average page: '+Math.round(per)+' KB<br>'+rec+'<br><span class="muted">Recommended mode is now selected above. Press Compress PDF.</span>';
    }catch(e){$('adv-out').innerHTML='<div class="errbox">Could not read this PDF: '+esc(e.message)+'. Password-protected PDFs cannot be compressed here.</div>';}});}};

/* ===== Image ===== */
function batchImages(root,process,zipName){
  return async function(){
    var files=[].slice.call($('adv-files').files);
    if(!files.length){toast('Choose images first');return;}
    if(!guardFiles(files))return;
    var items=[],rows=[];
    for(var i=0;i<files.length;i++){
      tnProgress($('adv-out'),i/files.length*100,'Processing '+files[i].name+' ('+(i+1)+' of '+files.length+')...');
      try{var r=await process(files[i]);items.push(r);
        rows.push('<tr><td>'+esc(files[i].name)+'</td><td>'+fmtBytes(files[i].size)+'</td><td>'+fmtBytes(r.blob.size)+'</td><td>'+Math.max(0,Math.round((1-r.blob.size/files[i].size)*100))+'%</td></tr>');}
      catch(e){rows.push('<tr><td>'+esc(files[i].name)+'</td><td colspan="3">Failed: '+esc(e.message)+'</td></tr>');}}
    $('adv-out').innerHTML='<div class="adv-tablewrap"><table class="adv-table"><tr><th>File</th><th>Before</th><th>After</th><th>Saved</th></tr>'+rows.join('')+'</table></div>';
    if(items.length===1)downloadBlob(items[0].blob,items[0].name);
    else if(items.length)await zipDownload(items,zipName);};}

ADV['image-compressor']={title:'Batch compress to a target size (KB)',html:
  advFile('adv-files','Images (multiple allowed)','image/*',true)+
  '<div class="cols"><div><label class="f">Target size per image (KB, 0 = quality only)</label><input type="number" id="adv-target" value="200" min="0"></div>'+
  '<div><label class="f">Format</label><select id="adv-fmt"><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div>'+
  '<div><label class="f">Max width (px, 0 = original)</label><input type="number" id="adv-maxw" value="1920" min="0"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Compress Batch</button></div>'+advOut('adv-out')+
  '<p class="muted">Metadata (EXIF, location) is stripped automatically because images are re-drawn on canvas.</p>',
  init:function(root){on(root,'#adv-go','click',batchImages(root,async function(file){
    var img=await loadImg(file);var maxw=+$('adv-maxw').value||0;
    var scale=maxw&&img.naturalWidth>maxw?maxw/img.naturalWidth:1;
    var c=document.createElement('canvas');
    c.width=Math.round(img.naturalWidth*scale);c.height=Math.round(img.naturalHeight*scale);
    c.getContext('2d').drawImage(img,0,0,c.width,c.height);
    var fmt=$('adv-fmt').value,target=(+$('adv-target').value||0)*1024;
    var blob=await canvasBlob(c,fmt,0.85);
    if(target){var lo=0.1,hi=0.95;
      for(var i=0;i<8;i++){var q=(lo+hi)/2;var b=await canvasBlob(c,fmt,q);
        if(b.size>target)hi=q;else{lo=q;blob=b;}}
      if(blob.size>target){/* shrink dimensions as last resort */
        var c2=document.createElement('canvas');var s2=Math.sqrt(target/blob.size)*0.95;
        c2.width=Math.max(50,Math.round(c.width*s2));c2.height=Math.max(50,Math.round(c.height*s2));
        c2.getContext('2d').drawImage(c,0,0,c2.width,c2.height);
        blob=await canvasBlob(c2,fmt,0.8);}}
    return{name:file.name.replace(/\.[^.]+$/,'')+'-compressed.'+(fmt==='image/webp'?'webp':'jpg'),blob:blob};
  },'compressed-images.zip'));}};
ADV['image-resizer']={title:'Social sizes, percent scale and batch resize',html:
  advFile('adv-files','Images (multiple allowed)','image/*',true)+
  '<div class="cols"><div><label class="f">Preset</label><select id="adv-preset">'+
  '<option value="">Custom percent below</option><option value="1080x1080">Instagram post 1080x1080</option>'+
  '<option value="1080x1350">Instagram portrait 1080x1350</option><option value="1280x720">YouTube thumbnail 1280x720</option>'+
  '<option value="1200x630">Facebook / OG 1200x630</option><option value="800x800">WhatsApp DP 800x800</option>'+
  '<option value="1920x1080">Full HD 1920x1080</option></select></div>'+
  '<div><label class="f">Scale percent</label><input type="number" id="adv-pct" value="50" min="1" max="400"></div>'+
  '<div><label class="f">Fit</label><select id="adv-fit"><option value="cover">Crop to fill</option><option value="contain">Fit inside (white bars)</option><option value="stretch">Stretch</option></select></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Resize Batch</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',batchImages(root,async function(file){
    var img=await loadImg(file);var preset=$('adv-preset').value;
    var W,H;
    if(preset){var p=preset.split('x');W=+p[0];H=+p[1];}
    else{var pct=(+$('adv-pct').value||100)/100;W=Math.round(img.naturalWidth*pct);H=Math.round(img.naturalHeight*pct);}
    var c=document.createElement('canvas');c.width=W;c.height=H;var ctx=c.getContext('2d');
    ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);
    var fit=$('adv-fit').value;
    if(!preset||fit==='stretch')ctx.drawImage(img,0,0,W,H);
    else{var s=fit==='cover'?Math.max(W/img.naturalWidth,H/img.naturalHeight)
                              :Math.min(W/img.naturalWidth,H/img.naturalHeight);
      var w=img.naturalWidth*s,h=img.naturalHeight*s;
      ctx.drawImage(img,(W-w)/2,(H-h)/2,w,h);}
    return{name:file.name.replace(/\.[^.]+$/,'')+'-'+W+'x'+H+'.jpg',blob:await canvasBlob(c,'image/jpeg',0.92)};
  },'resized-images.zip'));}};
ADV['image-converter']={title:'Batch convert with quality and background',html:
  advFile('adv-files','Images (multiple allowed)','image/*',true)+
  '<div class="cols"><div><label class="f">Convert to</label><select id="adv-fmt"><option value="image/png">PNG</option><option value="image/jpeg">JPG</option><option value="image/webp">WebP</option></select></div>'+
  '<div><label class="f">Quality (JPG/WebP): <span id="adv-qv">90</span>%</label><input type="range" id="adv-q" min="30" max="100" value="90"></div>'+
  '<div><label class="f">Background for transparency</label><input type="color" id="adv-bg" value="#ffffff" style="height:50px"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Convert Batch</button></div>'+advOut('adv-out'),
  init:function(root){
    on(root,'#adv-q','input',function(){$('adv-qv').textContent=this.value;});
    on(root,'#adv-go','click',batchImages(root,async function(file){
      var img=await loadImg(file);var c=document.createElement('canvas');
      c.width=img.naturalWidth;c.height=img.naturalHeight;var ctx=c.getContext('2d');
      var fmt=$('adv-fmt').value;
      if(fmt!=='image/png'){ctx.fillStyle=$('adv-bg').value;ctx.fillRect(0,0,c.width,c.height);}
      ctx.drawImage(img,0,0);
      var ext=fmt.split('/')[1].replace('jpeg','jpg');
      return{name:file.name.replace(/\.[^.]+$/,'')+'.'+ext,
        blob:await canvasBlob(c,fmt,+$('adv-q').value/100)};
    },'converted-images.zip'));}};
ADV['image-cropper']={title:'Rotate, flip and circular crop',html:
  advFile('adv-file','Image','image/*')+
  '<div class="row"><button class="btn ghost" id="adv-rot">Rotate 90°</button><button class="btn ghost" id="adv-fliph">Flip Horizontal</button><button class="btn ghost" id="adv-flipv">Flip Vertical</button></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-circle"> Circular crop (transparent corners, PNG)</label>'+
  '<div id="adv-preview"></div><div class="row"><button class="btn" id="adv-go">Download Transformed</button></div>'+advOut('adv-out'),
  init:function(root){var img=null,rot=0,fh=1,fv=1;
    function draw(){if(!img)return;var swap=rot%180!==0;
      var c=document.createElement('canvas');
      c.width=swap?img.naturalHeight:img.naturalWidth;
      c.height=swap?img.naturalWidth:img.naturalHeight;
      var ctx=c.getContext('2d');ctx.translate(c.width/2,c.height/2);
      ctx.rotate(rot*Math.PI/180);ctx.scale(fh,fv);
      ctx.drawImage(img,-img.naturalWidth/2,-img.naturalHeight/2);
      if($('adv-circle').checked){var s=Math.min(c.width,c.height);
        var c2=document.createElement('canvas');c2.width=s;c2.height=s;var x2=c2.getContext('2d');
        x2.beginPath();x2.arc(s/2,s/2,s/2,0,Math.PI*2);x2.clip();
        x2.drawImage(c,(c.width-s)/2,(c.height-s)/2,s,s,0,0,s,s);c=c2;}
      c.className='preview-canvas';c.id='adv-canvas';
      $('adv-preview').innerHTML='';$('adv-preview').appendChild(c);
      $('adv-out').textContent='Result: '+c.width+' x '+c.height+' px';}
    on(root,'#adv-file','change',async function(){if(this.files[0]){img=await loadImg(this.files[0]);rot=0;fh=1;fv=1;draw();}});
    on(root,'#adv-rot','click',function(){rot=(rot+90)%360;draw();});
    on(root,'#adv-fliph','click',function(){fh*=-1;draw();});
    on(root,'#adv-flipv','click',function(){fv*=-1;draw();});
    on(root,'#adv-circle','change',draw);
    on(root,'#adv-go','click',async function(){var c=$('adv-canvas');
      if(!c){toast('Choose an image first');return;}
      var circle=$('adv-circle').checked;
      downloadBlob(await canvasBlob(c,circle?'image/png':'image/jpeg',0.92),
        circle?'circular-crop.png':'transformed.jpg');});}};
ADV['passport-photo-maker']={title:'Print sheet copies and size guide',html:
  '<div class="cols"><div><label class="f">Copies on 4x6 sheet</label><select id="adv-copies"><option>4</option><option selected>6</option><option>8</option><option>9</option><option>12</option></select></div>'+
  '<div><label class="f">Cut guides</label><select id="adv-guides"><option value="1">Show light guides</option><option value="0">No guides</option></select></div></div>'+
  '<div class="row"><button class="btn" id="adv-sheet">Download Sheet With Chosen Copies</button></div>'+advOut('adv-out')+
  '<p class="muted">Uses the photo and size you set above. Print at 100% scale (no fit-to-page) on 4x6 inch photo paper.</p>',
  init:function(root){on(root,'#adv-sheet','click',async function(){
    var imgEl=$('img');
    if(!imgEl||!imgEl.src){toast('Add your photo above first');return;}
    var preset=$('preset');var pw=413,ph=531;
    if(preset){var m=preset.value.match(/(\d+)[x,](\d+)/);
      if(m){pw=Math.round(+m[1]*300/25.4);ph=Math.round(+m[2]*300/25.4);}}
    var copies=+$('adv-copies').value,guides=$('adv-guides').value==='1';
    var W=1800,H=1200;var c=document.createElement('canvas');c.width=W;c.height=H;
    var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);
    var img=new Image();img.src=imgEl.src;await img.decode().catch(function(){});
    var cols=Math.ceil(Math.sqrt(copies*W/H)),rows=Math.ceil(copies/cols);
    var cw=W/cols,ch=H/rows,scale=Math.min(cw/pw,ch/ph)*0.94;
    var w=pw*scale,h=ph*scale,n=0;
    for(var r=0;r<rows&&n<copies;r++)for(var col=0;col<cols&&n<copies;col++,n++){
      var x=col*cw+(cw-w)/2,y=r*ch+(ch-h)/2;
      /* cover-crop source to photo aspect */
      var sa=img.naturalWidth/img.naturalHeight,ta=pw/ph,sw,sh,sx,sy;
      if(sa>ta){sh=img.naturalHeight;sw=sh*ta;sx=(img.naturalWidth-sw)/2;sy=0;}
      else{sw=img.naturalWidth;sh=sw/ta;sx=0;sy=(img.naturalHeight-sh)/2;}
      ctx.drawImage(img,sx,sy,sw,sh,x,y,w,h);
      if(guides){ctx.strokeStyle='rgba(0,0,0,.25)';ctx.setLineDash([6,6]);ctx.strokeRect(x,y,w,h);ctx.setLineDash([]);}}
    $('adv-out').innerHTML='<b>'+copies+' copies</b> on a 4x6 inch sheet at 300 DPI.';
    downloadBlob(await canvasBlob(c,'image/jpeg',0.95),'passport-sheet-'+copies+'.jpg');});}};
ADV['image-watermark']={title:'Batch watermark many images at once',html:
  advFile('adv-files','Images (multiple allowed)','image/*',true)+
  '<div class="cols"><div><label class="f">Watermark text</label><input type="text" id="adv-txt" value="© ToolNest"></div>'+
  '<div><label class="f">Position</label><select id="adv-pos"><option value="br">Bottom right</option><option value="bl">Bottom left</option><option value="center">Center</option><option value="tile">Tiled diagonal</option></select></div>'+
  '<div><label class="f">Opacity: <span id="adv-ov">55</span>%</label><input type="range" id="adv-op" min="10" max="100" value="55"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Watermark Batch</button></div>'+advOut('adv-out'),
  init:function(root){
    on(root,'#adv-op','input',function(){$('adv-ov').textContent=this.value;});
    on(root,'#adv-go','click',batchImages(root,async function(file){
      var img=await loadImg(file);var c=document.createElement('canvas');
      c.width=img.naturalWidth;c.height=img.naturalHeight;var ctx=c.getContext('2d');
      ctx.drawImage(img,0,0);
      var txt=$('adv-txt').value||'©',pos=$('adv-pos').value;
      var size=Math.max(18,Math.round(c.width/18));
      ctx.font='700 '+size+'px Arial';ctx.fillStyle='rgba(255,255,255,'+(+$('adv-op').value/100)+')';
      ctx.shadowColor='rgba(0,0,0,.55)';ctx.shadowBlur=6;
      var tw=ctx.measureText(txt).width,pad=size*0.7;
      if(pos==='br')ctx.fillText(txt,c.width-tw-pad,c.height-pad);
      else if(pos==='bl')ctx.fillText(txt,pad,c.height-pad);
      else if(pos==='center')ctx.fillText(txt,(c.width-tw)/2,c.height/2);
      else{ctx.save();ctx.translate(c.width/2,c.height/2);ctx.rotate(-Math.PI/6);
        for(var y=-c.height;y<c.height;y+=size*3.2)
          for(var x=-c.width;x<c.width;x+=tw+size*2.4)ctx.fillText(txt,x,y);
        ctx.restore();}
      return{name:file.name.replace(/\.[^.]+$/,'')+'-watermarked.jpg',
        blob:await canvasBlob(c,'image/jpeg',0.92)};
    },'watermarked-images.zip'));}};
ADV['favicon-generator']={title:'All sizes in one ZIP with install code',html:
  advFile('adv-file','Source image (square works best)','image/*')+
  '<div class="row"><button class="btn" id="adv-go">Download Favicon Pack ZIP</button></div>'+advOut('adv-out')+
  '<p class="muted">Pack includes 16, 32, 48, 64, 128, 180 (Apple), 192 and 512 px PNGs plus a README with the HTML to paste.</p>',
  init:function(root){on(root,'#adv-go','click',async function(){
    var f=$('adv-file').files[0];if(!f){toast('Choose an image first');return;}
    if(!guardFiles([f]))return;
    var img=await loadImg(f);var sizes=[16,32,48,64,128,180,192,512];var items=[];
    for(var i=0;i<sizes.length;i++){var s=sizes[i];
      var c=document.createElement('canvas');c.width=s;c.height=s;var ctx=c.getContext('2d');
      var side=Math.min(img.naturalWidth,img.naturalHeight);
      ctx.drawImage(img,(img.naturalWidth-side)/2,(img.naturalHeight-side)/2,side,side,0,0,s,s);
      items.push({name:s===180?'apple-touch-icon.png':'favicon-'+s+'x'+s+'.png',
        blob:await canvasBlob(c,'image/png')});}
    var code='<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">\n'+
      '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">\n'+
      '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">';
    items.push({name:'README.txt',blob:new Blob(['Paste this into your page <head>:\n\n'+code],{type:'text/plain'})});
    $('adv-out').innerHTML='<b>Favicon pack ready:</b> '+sizes.length+' sizes. Preview: '+
      '<span style="display:inline-flex;gap:6px;align-items:center;background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:4px 10px">🌐 Your Site Title ×</span>';
    await zipDownload(items,'favicon-pack.zip');});}};

/* ===== Text ===== */
function textPanel(title,extra,fn){
  return{title:title,html:extra+'<div class="row"><button class="btn" id="adv-go">Run Advanced</button>'+
    '<button class="btn ghost" id="adv-copy">Copy</button><button class="btn ghost" id="adv-dl">Download</button></div>'+advOut('adv-out'),
  init:function(root){var last='';
    on(root,'#adv-go','click',function(){var r=fn(mainText(),root);
      if(r==null)return;last=typeof r==='string'?r:r.text;
      $('adv-out').innerHTML=typeof r==='string'?'<pre class="adv-pre">'+esc(r)+'</pre>':r.html;
      $('adv-out').querySelectorAll('.adv-mini').forEach(function(b){
        b.onclick=function(){copyText(b.dataset.v);};});});
    on(root,'#adv-copy','click',function(){if(last)copyText(last);else toast('Run it first');});
    on(root,'#adv-dl','click',function(){if(last)dlText(last);else toast('Run it first');});}};}

ADV['word-counter']=textPanel('Reading time, density and export','',function(t){
  if(!t.trim()){toast('Add some text above first');return null;}
  var s=stats(t);
  var freq={};(t.toLowerCase().match(/[a-z0-9']+/g)||[]).forEach(function(w){
    if(w.length>3)freq[w]=(freq[w]||0)+1;});
  var top=Object.keys(freq).sort(function(a,b){return freq[b]-freq[a];}).slice(0,8);
  var rows=top.map(function(w){var pct=(freq[w]/s.words*100).toFixed(1);
    return '<div class="adv-bar-row"><span>'+esc(w)+'</span><i style="width:'+Math.min(100,freq[w]/freq[top[0]]*100)+'%"></i><b>'+freq[w]+' ('+pct+'%)</b></div>';}).join('');
  var report='Words: '+s.words+'\nCharacters: '+s.chars+'\nSentences: '+s.sentences+
    '\nParagraphs: '+s.paragraphs+'\nReading time: '+fmtTime(s.readingMin)+
    '\nSpeaking time: '+fmtTime(s.speakingMin)+'\nAverage word length: '+s.avgWord.toFixed(1)+' letters';
  return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre><b>Keyword density</b>'+rows};});
ADV['character-counter']=textPanel('Platform limits and byte size','',function(t){
  var bytes=new Blob([t]).size;
  var limits=[['X / Twitter post',280],['SMS (single)',160],['Meta title (SEO)',60],
    ['Meta description (SEO)',160],['Instagram caption',2200],['YouTube title',100],['WhatsApp status',700]];
  var rows=limits.map(function(L){var left=L[1]-t.length;
    return '<tr><td>'+L[0]+'</td><td>'+L[1]+'</td><td style="color:'+(left<0?'#dc2626':'#059669')+'">'+
      (left<0?Math.abs(left)+' over':left+' left')+'</td></tr>';}).join('');
  var report='Characters: '+t.length+'\nWithout spaces: '+t.replace(/\s/g,'').length+
    '\nUTF-8 bytes: '+bytes+'\nLines: '+(t?t.split('\n').length:0);
  return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+
    '<div class="adv-tablewrap"><table class="adv-table"><tr><th>Platform</th><th>Limit</th><th>Status</th></tr>'+rows+'</table></div>'};});
ADV['case-converter']=textPanel('Developer case modes','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var words=t.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim().split(/\s+/).filter(Boolean);
  var cap=function(w){return w.charAt(0).toUpperCase()+w.slice(1);};
  var modes={
    'camelCase':words.map(function(w,i){return i?cap(w):w;}).join(''),
    'PascalCase':words.map(cap).join(''),
    'snake_case':words.join('_'),
    'kebab-case':words.join('-'),
    'CONSTANT_CASE':words.join('_').toUpperCase(),
    'Sentence case':t.toLowerCase().replace(/(^\s*\w|[.!?]\s*\w)/g,function(c){return c.toUpperCase();}),
    'aLtErNaTiNg':t.split('').map(function(c,i){return i%2?c.toUpperCase():c.toLowerCase();}).join(''),
    'iNVERSE':t.split('').map(function(c){return c===c.toUpperCase()?c.toLowerCase():c.toUpperCase();}).join('')};
  var text=Object.keys(modes).map(function(k){return k+': '+modes[k];}).join('\n');
  return{text:text,html:Object.keys(modes).map(function(k){
    return '<div class="adv-hist-item"><span><b>'+k+':</b> '+esc(modes[k])+'</span>'+
      '<button type="button" class="adv-mini" data-v="'+esc(modes[k])+'">Copy</button></div>';}).join('')
      };});
ADV['remove-duplicate-lines']=textPanel('Keep last, trim and blank-line control',
  '<label class="adv-check"><input type="checkbox" id="adv-keep" > Keep LAST occurrence instead of first</label>'+
  '<label class="adv-check"><input type="checkbox" id="adv-trim" checked> Trim spaces before comparing</label>'+
  '<label class="adv-check"><input type="checkbox" id="adv-blank" checked> Remove blank lines</label>',
  function(t,root){
    var lines=t.split('\n');var seen={},out=[];
    var order=root.querySelector('#adv-keep').checked?lines.slice().reverse():lines;
    order.forEach(function(line){
      var key=root.querySelector('#adv-trim').checked?line.trim().toLowerCase():line.toLowerCase();
      if(root.querySelector('#adv-blank').checked&&!line.trim())return;
      if(seen[key])return;seen[key]=1;out.push(line);});
    if(root.querySelector('#adv-keep').checked)out.reverse();
    var removed=lines.length-out.length;
    return{text:out.join('\n'),html:'<b>'+out.length+' unique lines</b> kept, '+removed+
      ' removed.<pre class="adv-pre">'+esc(out.join('\n'))+'</pre>'};});
ADV['online-notepad']={title:'Multiple notes, Markdown preview and export all',html:
  '<div class="cols"><div><label class="f">Saved notes on this device</label><select id="adv-notes"></select></div></div>'+
  '<div class="row"><button class="btn ghost" id="adv-save">Save Current as Note</button>'+
  '<button class="btn ghost" id="adv-load">Load Selected</button>'+
  '<button class="btn ghost" id="adv-del">Delete Selected</button>'+
  '<button class="btn ghost" id="adv-md">Markdown Preview</button>'+
  '<button class="btn" id="adv-export">Export All Notes</button></div>'+advOut('adv-out'),
  init:function(root){
    function notes(){try{return JSON.parse(localStorage.getItem('tn-notes')||'[]');}catch(e){return[];}}
    function refresh(){var n=notes();
      $('adv-notes').innerHTML=n.length?n.map(function(x,i){
        return '<option value="'+i+'">'+esc(x.title||('Note '+(i+1)))+' ('+x.text.length+' chars)</option>';}).join('')
        :'<option value="">No saved notes yet</option>';
      var s=stats(mainText());
      $('adv-out').innerHTML='<span class="muted">Current note: '+s.words+' words · reading '+fmtTime(s.readingMin)+
        ' · autosaved by the main editor · '+n.length+' saved note(s)</span>';}
    on(root,'#adv-save','click',function(){var t=mainText();if(!t.trim()){toast('Write something first');return;}
      var n=notes();n.unshift({title:val('title')||t.split('\n')[0].slice(0,40),text:t,at:Date.now()});
      localStorage.setItem('tn-notes',JSON.stringify(n.slice(0,50)));refresh();toast('Note saved');});
    on(root,'#adv-load','click',function(){var n=notes(),i=+$('adv-notes').value;
      if(n[i]){setMainText(n[i].text);if($('title'))$('title').value=n[i].title||'';refresh();}});
    on(root,'#adv-del','click',function(){var n=notes(),i=+$('adv-notes').value;
      if(n[i]){n.splice(i,1);localStorage.setItem('tn-notes',JSON.stringify(n));refresh();toast('Note deleted');}});
    on(root,'#adv-md','click',function(){var t=mainText();
      var html=t.replace(/&/g,'&amp;').replace(/</g,'&lt;')
        .replace(/^### (.*)$/gm,'<h3>$1</h3>').replace(/^## (.*)$/gm,'<h2>$1</h2>')
        .replace(/^# (.*)$/gm,'<h1>$1</h1>').replace(/\*\*(.+?)\*\*/g,'<b>$1</b>')
        .replace(/\*(.+?)\*/g,'<i>$1</i>').replace(/^- (.*)$/gm,'• $1')
        .replace(/\n/g,'<br>');
      $('adv-out').innerHTML='<div class="adv-md">'+html+'</div>';});
    on(root,'#adv-export','click',function(){var n=notes();
      if(!n.length){toast('No saved notes to export');return;}
      dlText(n.map(function(x){return '# '+(x.title||'Note')+'\n\n'+x.text;}).join('\n\n---\n\n'),'toolnest-notes.txt');});
    refresh();}};
ADV['diff-checker']=textPanel('Word and character diff with similarity',
  '<div class="cols"><div><label class="f">Compare by</label><select id="adv-mode"><option value="word">Words</option><option value="char">Characters</option><option value="line">Lines</option></select></div></div>',
  function(t,root){
    var a=val('a'),b=val('b');
    if(!a&&!b){toast('Fill both boxes above first');return null;}
    var mode=root.querySelector('#adv-mode').value;
    var tok=function(s){return mode==='word'?s.split(/(\s+)/):mode==='char'?s.split(''):s.split('\n');};
    var A=tok(a),B=tok(b);
    if(A.length>2500||B.length>2500){toast('Too long for advanced diff, shorten the text');return null;}
    var dp=[];for(var i=0;i<=A.length;i++){dp.push(new Array(B.length+1).fill(0));}
    for(i=A.length-1;i>=0;i--)for(var j=B.length-1;j>=0;j--)
      dp[i][j]=A[i]===B[j]?dp[i+1][j+1]+1:Math.max(dp[i+1][j],dp[i][j+1]);
    var html='',same=0;i=0;j=0;
    while(i<A.length&&j<B.length){
      if(A[i]===B[j]){html+=esc(A[i]);same++;i++;j++;}
      else if(dp[i+1][j]>=dp[i][j+1]){html+='<del class="adv-del">'+esc(A[i])+'</del>';i++;}
      else{html+='<ins class="adv-ins">'+esc(B[j])+'</ins>';j++;}}
    while(i<A.length)html+='<del class="adv-del">'+esc(A[i++])+'</del>';
    while(j<B.length)html+='<ins class="adv-ins">'+esc(B[j++])+'</ins>';
    var sim=Math.round(2*same/(A.length+B.length||1)*100);
    return{text:'Similarity: '+sim+'%',html:'<b>Similarity: '+sim+'%</b> · '+
      '<span class="adv-del">removed</span> <span class="adv-ins">added</span>'+
      '<div class="adv-pre" style="white-space:pre-wrap">'+html+'</div>'};});
ADV['slug-generator']=textPanel('Bulk slugs with options',
  '<div class="cols"><div><label class="f">Separator</label><select id="adv-sep"><option value="-">Dash -</option><option value="_">Underscore _</option></select></div>'+
  '<div><label class="f">Max length (0 = no limit)</label><input type="number" id="adv-max" value="60" min="0"></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-stop"> Remove stop words (the, a, and, of...)</label>',
  function(t,root){
    if(!t.trim()){toast('Add titles above, one per line');return null;}
    var sep=root.querySelector('#adv-sep').value,max=+root.querySelector('#adv-max').value||0;
    var stop={the:1,a:1,an:1,and:1,of:1,to:1,in:1,for:1,on:1,with:1,by:1,is:1};
    var out=t.split('\n').filter(function(l){return l.trim();}).map(function(line){
      var words=line.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
        .replace(/[^a-z0-9]+/g,' ').trim().split(/\s+/).filter(Boolean);
      if(root.querySelector('#adv-stop').checked)words=words.filter(function(w){return !stop[w];});
      var s=words.join(sep);
      if(max&&s.length>max){s=s.slice(0,max);var cut=s.lastIndexOf(sep);if(cut>10)s=s.slice(0,cut);}
      return s;});
    return out.join('\n');});
ADV['word-frequency']=textPanel('Bigrams, chart and CSV export','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var words=t.toLowerCase().match(/[a-z0-9']+/g)||[];
  var bi={};for(var i=0;i<words.length-1;i++){var k=words[i]+' '+words[i+1];bi[k]=(bi[k]||0)+1;}
  var top=Object.keys(bi).filter(function(k){return bi[k]>1;})
    .sort(function(a,b){return bi[b]-bi[a];}).slice(0,10);
  var csv='phrase,count\n'+top.map(function(k){return '"'+k+'",'+bi[k];}).join('\n');
  var rows=top.length?top.map(function(k){
    return '<div class="adv-bar-row"><span>'+esc(k)+'</span><i style="width:'+
      Math.round(bi[k]/bi[top[0]]*100)+'%"></i><b>'+bi[k]+'</b></div>';}).join('')
    :'<p class="muted">No repeated two-word phrases found.</p>';
  return{text:csv,html:'<b>Top two-word phrases (bigrams)</b>'+rows+
    '<p class="muted">Download gives these as CSV.</p>'};});
ADV['find-and-replace']=textPanel('Preview matches before replacing',
  '<label class="adv-check"><input type="checkbox" id="adv-whole"> Whole words only</label>',
  function(t,root){
    var find=val('find'),rep=val('rep');
    if(!find){toast('Enter the Find text above');return null;}
    var useRegex=$('regex')&&$('regex').checked;
    var caseSens=$('case')&&$('case').checked;
    var pattern=useRegex?find:find.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
    if(root.querySelector('#adv-whole').checked)pattern='\\b'+pattern+'\\b';
    var re;try{re=new RegExp(pattern,caseSens?'g':'gi');}
    catch(e){toast('Invalid pattern: '+e.message);return null;}
    var count=(t.match(re)||[]).length;
    var highlighted=esc(t).replace(new RegExp(esc(pattern).replace(/&quot;/g,'"'),caseSens?'g':'gi'),
      function(m){return '<mark>'+m+'</mark>';});
    var result=t.replace(re,rep);
    return{text:result,html:'<b>'+count+' match(es)</b> will become "'+esc(rep)+'".'+
      '<div class="adv-pre" style="white-space:pre-wrap">'+highlighted+'</div>'};});
ADV['sort-lines']=textPanel('Numeric, natural, length and shuffle sorting',
  '<div class="cols"><div><label class="f">Sort mode</label><select id="adv-mode">'+
  '<option value="natural">Natural (file2 before file10)</option><option value="numeric">Numeric value</option>'+
  '<option value="length">By length</option><option value="reverse">Reverse order</option>'+
  '<option value="shuffle">Shuffle randomly</option><option value="unique-sort">Sort + remove duplicates</option></select></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-desc"> Descending</label>'+
  '<label class="adv-check"><input type="checkbox" id="adv-trim" checked> Trim each line and drop blanks</label>',
  function(t,root){
    var lines=t.split('\n');
    if(root.querySelector('#adv-trim').checked)
      lines=lines.map(function(l){return l.trim();}).filter(Boolean);
    var mode=root.querySelector('#adv-mode').value;
    if(mode==='natural')lines.sort(function(a,b){return a.localeCompare(b,undefined,{numeric:true});});
    else if(mode==='numeric')lines.sort(function(a,b){return (parseFloat(a)||0)-(parseFloat(b)||0);});
    else if(mode==='length')lines.sort(function(a,b){return a.length-b.length;});
    else if(mode==='reverse')lines.reverse();
    else if(mode==='shuffle'){for(var i=lines.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));
      var tmp=lines[i];lines[i]=lines[j];lines[j]=tmp;}}
    else if(mode==='unique-sort'){lines=[...new Set(lines)].sort(function(a,b){
      return a.localeCompare(b,undefined,{numeric:true});});}
    if(root.querySelector('#adv-desc').checked&&mode!=='shuffle')lines.reverse();
    return lines.join('\n');});
ADV['text-reverser']=textPanel('ROT13, per-line and word-order tricks','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var rot13=t.replace(/[a-z]/gi,function(c){var b=c<='Z'?65:97;
    return String.fromCharCode((c.charCodeAt(0)-b+13)%26+b);});
  var perLine=t.split('\n').map(function(l){return l.split('').reverse().join('');}).join('\n');
  var wordOrder=t.split('\n').map(function(l){return l.split(/\s+/).reverse().join(' ');}).join('\n');
  var mirror=t+'\n'+t.split('').reverse().join('');
  return 'ROT13:\n'+rot13+'\n\nEach line reversed:\n'+perLine+
    '\n\nWord order reversed:\n'+wordOrder+'\n\nMirror:\n'+mirror;});
ADV['fancy-text-generator']={title:'Decorations and saved favorites',html:
  '<div class="row"><button class="btn ghost" data-deco="★">★ Stars</button>'+
  '<button class="btn ghost" data-deco="♥">♥ Hearts</button>'+
  '<button class="btn ghost" data-deco="✿">✿ Flowers</button>'+
  '<button class="btn ghost" data-deco="⚡">⚡ Bolts</button>'+
  '<button class="btn ghost" data-deco="꧁ ꧂">꧁ Frame ꧂</button></div>'+advOut('adv-out'),
  init:function(root){root.querySelectorAll('[data-deco]').forEach(function(b){
    b.onclick=function(){var t=mainText()||val('t')||'Your Text';var d=b.dataset.deco;
      var out=d.indexOf(' ') > -1?d.split(' ')[0]+' '+t+' '+d.split(' ')[1]
        :d+' '+t+' '+d;
      $('adv-out').innerHTML='<div class="adv-hist-item"><span style="font-size:19px">'+esc(out)+'</span>'+
        '<button type="button" id="adv-cp">Copy</button></div>';
      $('adv-cp').onclick=function(){copyText(out);};};});}};
ADV['basic-grammar-checker']=textPanel('Readability score and style warnings','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var s=stats(t);
  var syllables=(t.toLowerCase().match(/[aeiouy]+/g)||[]).length||1;
  var flesch=s.sentences&&s.words?Math.round(206.835-1.015*(s.words/s.sentences)-84.6*(syllables/s.words)):0;
  var level=flesch>=80?'Very easy':flesch>=60?'Easy':flesch>=40?'Medium':flesch>=20?'Hard':'Very hard';
  var warns=[];
  var longSent=t.split(/[.!?]+/).filter(function(x){return x.trim().split(/\s+/).length>28;}).length;
  if(longSent)warns.push(longSent+' sentence(s) over 28 words. Shorter sentences read better.');
  var passive=(t.match(/\b(is|are|was|were|be|been)\s+\w+ed\b/gi)||[]).length;
  if(passive)warns.push(passive+' possible passive voice phrase(s). Active voice is usually clearer.');
  var weak=(t.match(/\b(very|really|just|actually|basically)\b/gi)||[]).length;
  if(weak)warns.push(weak+' filler word(s) like very/really/just. Try removing them.');
  if(/\s{2,}/.test(t))warns.push('Double spaces found.');
  var report='Readability (Flesch): '+flesch+' ('+level+')\nWords: '+s.words+
    '\nSentences: '+s.sentences+'\nAverage sentence: '+
    (s.sentences?(s.words/s.sentences).toFixed(1):0)+' words\nReading time: '+fmtTime(s.readingMin);
  return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+
    (warns.length?warns.map(function(w){return '<div class="issue">'+esc(w)+'</div>';}).join('')
      :'<div class="okbox">No style warnings. Clean writing.</div>')};});
ADV['lorem-ipsum-generator']=textPanel('HTML output and custom word bank',
  '<div class="cols"><div><label class="f">Custom words (comma separated, optional)</label>'+
  '<input type="text" id="adv-words" placeholder="design, layout, sample"></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-html"> Wrap paragraphs in HTML &lt;p&gt; tags</label>',
  function(t,root){
    var bank='lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua enim ad minim veniam'.split(' ');
    var custom=root.querySelector('#adv-words').value.split(',').map(function(w){return w.trim();}).filter(Boolean);
    if(custom.length)bank=custom;
    var paras=[],count=Math.max(1,Math.min(20,+$('n').value||3));
    for(var p=0;p<count;p++){var sents=[];
      for(var s=0;s<4;s++){var words=[];
        for(var w=0;w<10;w++)words.push(bank[Math.floor(Math.random()*bank.length)]);
        var sent=words.join(' ');sents.push(sent.charAt(0).toUpperCase()+sent.slice(1)+'.');}
      paras.push(sents.join(' '));}
    return root.querySelector('#adv-html').checked
      ?paras.map(function(p){return '<p>'+p+'</p>';}).join('\n')
      :paras.join('\n\n');});

/* ===== Developer ===== */
function jsonParse(t){try{return{ok:true,v:JSON.parse(t)};}catch(e){return{ok:false,e:e};}}
function jsonTree(v,depth){
  depth=depth||0;if(depth>6)return esc(JSON.stringify(v));
  if(Array.isArray(v))return '<details open><summary>Array ['+v.length+']</summary>'+
    v.slice(0,100).map(function(x,i){return '<div><b>'+i+':</b> '+jsonTree(x,depth+1)+'</div>';}).join('')+'</details>';
  if(v&&typeof v==='object')return '<details open><summary>Object {'+Object.keys(v).length+' keys}</summary>'+
    Object.keys(v).map(function(k){return '<div><b>'+esc(k)+':</b> '+jsonTree(v[k],depth+1)+'</div>';}).join('')+'</details>';
  return '<span class="adv-json-'+(v===null?'null':typeof v)+'">'+esc(JSON.stringify(v))+'</span>';}
function sortKeys(v){if(Array.isArray(v))return v.map(sortKeys);
  if(v&&typeof v==='object'){var o={};Object.keys(v).sort().forEach(function(k){o[k]=sortKeys(v[k]);});return o;}
  return v;}
function jsonQuery(v,path){
  if(!path||path==='$')return v;
  var parts=path.replace(/^\$\.?/,'').replace(/\[(\d+)\]/g,'.$1').split('.').filter(Boolean);
  var cur=v;for(var i=0;i<parts.length;i++){if(cur==null)return undefined;cur=cur[parts[i]];}
  return cur;}
function jsonAdvanced(title){
  return{title:title,html:
    '<div class="cols"><div><label class="f">JSON path query (e.g. $.user.name or $.items[0])</label>'+
    '<input type="text" id="adv-path" placeholder="$."></div></div>'+
    '<div class="row"><button class="btn ghost" id="adv-tree">Tree View</button>'+
    '<button class="btn ghost" id="adv-sort">Sort Keys A-Z</button>'+
    '<button class="btn" id="adv-query">Run Query</button></div>'+advOut('adv-out'),
  init:function(root){
    function parsed(){var r=jsonParse(mainText());
      if(!r.ok){$('adv-out').innerHTML='<div class="errbox">Invalid JSON: '+esc(r.e.message)+'</div>';return null;}
      return r.v;}
    on(root,'#adv-tree','click',function(){var v=parsed();if(v!==null)
      $('adv-out').innerHTML='<div class="tree">'+jsonTree(v)+'</div>';});
    on(root,'#adv-sort','click',function(){var v=parsed();if(v!==null){
      setMainText(JSON.stringify(sortKeys(v),null,2));toast('Keys sorted');}});
    on(root,'#adv-query','click',function(){var v=parsed();if(v===null)return;
      var r=jsonQuery(v,$('adv-path').value.trim());
      $('adv-out').innerHTML=r===undefined?'<div class="errbox">Path not found.</div>'
        :'<pre class="adv-pre">'+esc(JSON.stringify(r,null,2))+'</pre>';});}};}
ADV['json-formatter']=jsonAdvanced('Tree view, sort keys and path query');
ADV['json-validator']=jsonAdvanced('Tree view, sort keys and path query');
ADV['json-to-csv']=textPanel('Delimiter choice, flatten nested and table preview',
  '<div class="cols"><div><label class="f">Delimiter</label><select id="adv-delim">'+
  '<option value=",">Comma ,</option><option value=";">Semicolon ;</option>'+
  '<option value="\t">Tab</option><option value="|">Pipe |</option></select></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-flat" checked> Flatten nested objects (user.name)</label>',
  function(t,root){
    var r=jsonParse(t);
    if(!r.ok){toast('Main box must contain a JSON array');return null;}
    var arr=Array.isArray(r.v)?r.v:[r.v];
    function flat(o,prefix,out){out=out||{};
      Object.keys(o||{}).forEach(function(k){var key=prefix?prefix+'.'+k:k;
        if(o[k]&&typeof o[k]==='object'&&!Array.isArray(o[k])&&root.querySelector('#adv-flat').checked)flat(o[k],key,out);
        else out[key]=Array.isArray(o[k])?o[k].join('; '):o[k];});
      return out;}
    var rows=arr.map(function(x){return flat(x,'',{});});
    var cols=[];rows.forEach(function(row){Object.keys(row).forEach(function(k){
      if(cols.indexOf(k)<0)cols.push(k);});});
    var d=root.querySelector('#adv-delim').value;
    var cell=function(v){v=v==null?'':String(v);
      return /[",\n;|\t]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v;};
    var csv=[cols.join(d)].concat(rows.map(function(row){
      return cols.map(function(c){return cell(row[c]);}).join(d);})).join('\n');
    var table='<div class="adv-tablewrap"><table class="adv-table"><tr>'+
      cols.map(function(c){return '<th>'+esc(c)+'</th>';}).join('')+'</tr>'+
      rows.slice(0,20).map(function(row){return '<tr>'+cols.map(function(c){
        return '<td>'+esc(row[c]==null?'':row[c])+'</td>';}).join('')+'</tr>';}).join('')+'</table></div>';
    return{text:csv,html:'<b>'+rows.length+' rows, '+cols.length+' columns</b>'+table};});
ADV['base64-encode-decode']={title:'File to Base64 and image preview',html:
  advFile('adv-file','File to encode','*/*')+
  '<label class="adv-check"><input type="checkbox" id="adv-urlsafe"> URL-safe output (- and _ instead of + and /)</label>'+
  '<div class="row"><button class="btn" id="adv-enc">Encode File</button>'+
  '<button class="btn ghost" id="adv-preview">Preview Decoded Image</button></div>'+advOut('adv-out'),
  init:function(root){
    on(root,'#adv-enc','click',function(){var f=$('adv-file').files[0];
      if(!f){toast('Choose a file first');return;}
      if(!guardFiles([f]))return;
      var reader=new FileReader();
      reader.onload=function(){var b64=String(reader.result).split(',')[1]||'';
        if($('adv-urlsafe').checked)b64=b64.replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
        setMainText(b64);
        $('adv-out').innerHTML='<b>'+esc(f.name)+'</b> ('+fmtBytes(f.size)+') encoded to '+
          b64.length.toLocaleString()+' Base64 characters, placed in the main box.';};
      reader.readAsDataURL(f);});
    on(root,'#adv-preview','click',function(){var t=mainText().trim()
        .replace(/-/g,'+').replace(/_/g,'/');
      if(!t){toast('Paste Base64 in the main box first');return;}
      $('adv-out').innerHTML='<img class="preview-img" alt="Decoded image preview" src="data:image/png;base64,'+t+'" '+
        'onerror="this.outerHTML=\'<div class=errbox>That Base64 is not a viewable image.</div>\'">';});}};
ADV['url-encode-decode']=textPanel('URL breakdown and query parameters','',function(t){
  var raw=t.trim();if(!raw){toast('Paste a URL above first');return null;}
  var u;try{u=new URL(raw.indexOf('://')>-1?raw:'https://'+raw);}
  catch(e){toast('Not a valid URL');return null;}
  var params=[];u.searchParams.forEach(function(v,k){params.push([k,v]);});
  var report='Protocol: '+u.protocol+'\nHost: '+u.hostname+'\nPort: '+(u.port||'(default)')+
    '\nPath: '+u.pathname+'\nHash: '+(u.hash||'-')+'\nQuery parameters: '+params.length+
    params.map(function(p){return '\n  '+p[0]+' = '+p[1];}).join('');
  var table=params.length?'<div class="adv-tablewrap"><table class="adv-table"><tr><th>Parameter</th><th>Value</th></tr>'+
    params.map(function(p){return '<tr><td>'+esc(p[0])+'</td><td>'+esc(p[1])+'</td></tr>';}).join('')+'</table></div>':'';
  return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+table};});
ADV['html-entity-converter']=textPanel('Named, numeric and hex entities','',function(t){
  if(!t){toast('Add text above first');return null;}
  var named=t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
    .replace(/"/g,'&quot;').replace(/'/g,'&#39;');
  var numeric=t.split('').map(function(c){return '&#'+c.codePointAt(0)+';';}).join('');
  var hex=t.split('').map(function(c){return '&#x'+c.codePointAt(0).toString(16)+';';}).join('');
  return 'Named entities:\n'+named+'\n\nNumeric (all chars):\n'+numeric+'\n\nHex (all chars):\n'+hex;});
function minifyAdvanced(kind){
  return textPanel('Beautify and size report','',function(t){
    if(!t.trim()){toast('Paste code above first');return null;}
    var pretty=t;
    if(kind==='css'){pretty=t.replace(/\s*{\s*/g,' {\n  ').replace(/;\s*/g,';\n  ')
      .replace(/\s*}\s*/g,'\n}\n').replace(/\n\s*\n/g,'\n');}
    else{var indent=0;pretty=t.split('\n').map(function(line){
      var s=line.trim();if(s.startsWith('}'))indent=Math.max(0,indent-1);
      var out='  '.repeat(indent)+s;
      if(s.endsWith('{'))indent++;return out;}).join('\n');}
    var report='Original: '+t.length+' chars, '+t.split('\n').length+' lines\n'+
      'Beautified below. Use the main Minify button for the smallest output.';
    return{text:pretty,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+
      '<pre class="adv-pre">'+esc(pretty.slice(0,4000))+'</pre>'};});}
ADV['css-minifier']=minifyAdvanced('css');
ADV['javascript-minifier']=minifyAdvanced('js');
ADV['regex-tester']={title:'Replace mode and capture groups',html:
  '<div class="cols"><div><label class="f">Replacement (use $1, $2 for groups)</label>'+
  '<input type="text" id="adv-rep" placeholder="[$1]"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Replace All</button>'+
  '<button class="btn ghost" id="adv-groups">Show Capture Groups</button></div>'+advOut('adv-out'),
  init:function(root){
    function build(){var pat=val('pat');if(!pat){toast('Enter a pattern above');return null;}
      var flags='g'+($('fg')&&$('fg').checked?'':'')+($('fi')&&$('fi').checked?'i':'')+($('fm')&&$('fm').checked?'m':'');
      try{return new RegExp(pat,flags);}catch(e){toast('Invalid regex: '+e.message);return null;}}
    on(root,'#adv-go','click',function(){var re=build();if(!re)return;
      var text=val('t');var count=(text.match(re)||[]).length;
      var out=text.replace(re,$('adv-rep').value);
      $('adv-out').innerHTML='<b>'+count+' replacement(s)</b><pre class="adv-pre">'+esc(out)+'</pre>'+
        '<button type="button" class="btn ghost" id="adv-cp">Copy Result</button>';
      $('adv-cp').onclick=function(){copyText(out);};});
    on(root,'#adv-groups','click',function(){var re=build();if(!re)return;
      var rows=[],m,text=val('t'),guard=0;
      while((m=re.exec(text))&&guard++<50){
        rows.push('<tr><td>'+esc(m[0])+'</td><td>'+m.slice(1).map(function(g,i){
          return '$'+(i+1)+' = '+esc(g==null?'(none)':g);}).join('<br>')+'</td><td>'+m.index+'</td></tr>');
        if(m.index===re.lastIndex)re.lastIndex++;}
      $('adv-out').innerHTML=rows.length?'<div class="adv-tablewrap"><table class="adv-table">'+
        '<tr><th>Match</th><th>Groups</th><th>Index</th></tr>'+rows.join('')+'</table></div>'
        :'<p class="muted">No matches.</p>';});}};
ADV['hash-generator']={title:'Hash a file and compare hashes',html:
  advFile('adv-file','File to hash','*/*')+
  '<div class="cols"><div><label class="f">Expected hash to compare</label>'+
  '<input type="text" id="adv-expected" placeholder="Paste a SHA-256 to verify"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Hash File (SHA-256)</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',async function(){
    var f=$('adv-file').files[0];if(!f){toast('Choose a file first');return;}
    if(!guardFiles([f]))return;
    $('adv-out').textContent='Hashing '+f.name+'...';
    var digest=await crypto.subtle.digest('SHA-256',await f.arrayBuffer());
    var hex=[].map.call(new Uint8Array(digest),function(b){
      return b.toString(16).padStart(2,'0');}).join('');
    var expected=$('adv-expected').value.trim().toLowerCase();
    var verdict=expected?(expected===hex
      ?'<div class="okbox">✓ Match. The file is identical to the expected hash.</div>'
      :'<div class="errbox">✗ No match. This file differs from the expected hash.</div>'):'';
    $('adv-out').innerHTML='<b>'+esc(f.name)+'</b> ('+fmtBytes(f.size)+')<br>SHA-256:<br>'+
      '<code class="adv-code">'+hex+'</code>'+verdict+
      '<div class="row"><button type="button" class="btn ghost" id="adv-cp">Copy Hash</button></div>';
    $('adv-cp').onclick=function(){copyText(hex);};});}};
ADV['uuid-generator']=textPanel('Validate and reformat UUIDs',
  '<div class="cols"><div><label class="f">UUID to check (blank uses main box)</label>'+
  '<input type="text" id="adv-check" placeholder="xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx"></div></div>',
  function(t,root){
    var v=(root.querySelector('#adv-check').value||t.split('\n')[0]||'').trim();
    if(!v){toast('Generate or paste a UUID first');return null;}
    var m=v.match(/^([0-9a-f]{8})-([0-9a-f]{4})-([0-9a-f]{4})-([0-9a-f]{4})-([0-9a-f]{12})$/i);
    if(!m)return{text:'Invalid UUID',html:'<div class="errbox">✗ Not a valid UUID format.</div>'};
    var version=parseInt(m[3][0],16);
    var variant='RFC 4122';var vb=parseInt(m[4][0],16);
    if(vb<8)variant='NCS (legacy)';else if(vb>11)variant='Microsoft / reserved';
    var report='Valid UUID ✓\nVersion: '+version+'\nVariant: '+variant+
      '\nUppercase: '+v.toUpperCase()+'\nNo dashes: '+v.replace(/-/g,'')+
      '\nBraces: {'+v+'}'+'\nURN: urn:uuid:'+v;
    return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'};});
ADV['timestamp-converter']=textPanel('Timezones, relative time and batch convert',
  '<div class="cols"><div><label class="f">Batch timestamps (one per line)</label>'+
  '<textarea id="adv-batch" rows="3" placeholder="1735689600"></textarea></div></div>',
  function(t,root){
    var ts=parseFloat(val('ts'));
    if(!ts){toast('Enter a timestamp above first');return null;}
    if(ts<1e12)ts*=1000;
    var d=new Date(ts);
    var zones=['Asia/Karachi','UTC','America/New_York','Europe/London','Asia/Dubai','Asia/Kolkata'];
    var rows=zones.map(function(z){return '<tr><td>'+z+'</td><td>'+
      d.toLocaleString('en-GB',{timeZone:z})+'</td></tr>';}).join('');
    var diff=Date.now()-ts,abs=Math.abs(diff);
    var rel=abs<6e4?'just now':abs<36e5?Math.round(abs/6e4)+' minutes'
      :abs<864e5?Math.round(abs/36e5)+' hours':Math.round(abs/864e5)+' days';
    var batch=root.querySelector('#adv-batch').value.split('\n').filter(Boolean).map(function(line){
      var n=parseFloat(line);if(!n)return line+' -> invalid';
      return line+' -> '+new Date(n<1e12?n*1000:n).toISOString();}).join('\n');
    var report=d.toISOString()+' ('+(diff>=0?rel+' ago':'in '+rel)+')'+(batch?'\n\n'+batch:'');
    return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+
      '<div class="adv-tablewrap"><table class="adv-table"><tr><th>Timezone</th><th>Local time</th></tr>'+rows+'</table></div>'};});
ADV['markdown-to-html']={title:'Full HTML file, contents list and stats',html:
  '<div class="row"><button class="btn" id="adv-dl">Download Full HTML Page</button>'+
  '<button class="btn ghost" id="adv-toc">Table of Contents</button></div>'+advOut('adv-out'),
  init:function(root){
    function render(){var t=mainText();
      if(window.marked)return marked.parse(t);
      return '<pre>'+esc(t)+'</pre>';}
    on(root,'#adv-dl','click',function(){var t=mainText();
      if(!t.trim()){toast('Write Markdown above first');return;}
      var title=(t.match(/^#\s+(.*)$/m)||[])[1]||'Document';
      var page='<!DOCTYPE html>\n<html lang="en"><head><meta charset="UTF-8">'+
        '<meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title>'+
        '<style>body{font-family:system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;line-height:1.7;color:#1b1533}'+
        'code{background:#f1efff;padding:2px 6px;border-radius:6px}pre{background:#17182b;color:#e8e6ff;padding:16px;border-radius:12px;overflow:auto}'+
        'img{max-width:100%}table{border-collapse:collapse}td,th{border:1px solid #ddd;padding:8px}</style></head><body>\n'+
        render()+'\n</body></html>';
      downloadBlob(new Blob([page],{type:'text/html'}),'document.html');});
    on(root,'#adv-toc','click',function(){var t=mainText();
      var heads=t.split('\n').filter(function(l){return /^#{1,3}\s/.test(l);});
      var s=stats(t);
      $('adv-out').innerHTML='<b>'+s.words+' words</b> · reading '+fmtTime(s.readingMin)+
        (heads.length?'<ul>'+heads.map(function(h){
          var lvl=h.match(/^#+/)[0].length;
          return '<li style="margin-left:'+(lvl-1)*18+'px">'+esc(h.replace(/^#+\s/,''))+'</li>';}).join('')+'</ul>'
          :'<p class="muted">No headings found. Start a line with # for a heading.</p>');});}};
ADV['meta-tag-generator']={title:'Google, Facebook and X previews',html:
  '<div class="row"><button class="btn" id="adv-go">Show Previews</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var title=val('title')||'Your Page Title',desc=val('desc')||'Your page description will appear here.';
    var url=val('url')||'https://example.com/page',img=val('img'),site=val('site')||'Your Site';
    var host=url;try{host=new URL(url).hostname;}catch(e){}
    $('adv-out').innerHTML=
      '<b>Google result</b><div class="adv-serp"><div class="adv-serp-site">'+esc(site)+' · '+esc(host)+'</div>'+
      '<div class="adv-serp-title">'+esc(title.slice(0,60))+'</div><div>'+esc(desc.slice(0,160))+'</div></div>'+
      '<b>Facebook / WhatsApp card</b><div class="adv-ogcard">'+
      (img?'<img src="'+esc(img)+'" alt="" onerror="this.remove()">':'<div class="adv-ogimg">1200 × 630 image</div>')+
      '<div><small>'+esc(host.toUpperCase())+'</small><b>'+esc(title)+'</b><span>'+esc(desc)+'</span></div></div>'+
      '<b>X (Twitter) card</b><div class="adv-ogcard adv-xcard">'+
      (img?'<img src="'+esc(img)+'" alt="" onerror="this.remove()">':'<div class="adv-ogimg">Summary large image</div>')+
      '<div><b>'+esc(title)+'</b><span>'+esc(host)+'</span></div></div>'+
      '<p class="muted">Title '+title.length+'/60 chars · Description '+desc.length+'/160 chars'+
      (title.length>60?' · <b style="color:#dc2626">Title may be cut in Google</b>':'')+
      (desc.length>160?' · <b style="color:#dc2626">Description may be cut</b>':'')+'</p>';});}};
ADV['gradient-generator']={title:'Presets, Tailwind and CSS variables',html:
  '<div class="adv-presets" id="adv-presets"></div>'+advOut('adv-out'),
  init:function(root){
    var presets=[['Sunset','#f97316','#ec4899'],['Ocean','#0ea5e9','#2563eb'],
      ['Forest','#059669','#84cc16'],['Royal','#5b21b6','#db2777'],
      ['Peach','#fdba74','#fda4af'],['Night','#0f172a','#334155'],
      ['Mint','#6ee7b7','#0ea5e9'],['Gold','#f59e0b','#b45309']];
    var wrap=$('adv-presets');
    presets.forEach(function(p){var b=el('<button type="button" class="adv-preset" title="'+p[0]+'"></button>');
      b.style.background='linear-gradient(135deg,'+p[1]+','+p[2]+')';
      b.innerHTML='<span>'+p[0]+'</span>';
      b.onclick=function(){if($('c1'))$('c1').value=p[1];if($('c2'))$('c2').value=p[2];
        ['c1','c2'].forEach(function(id){if($(id))$(id).dispatchEvent(new Event('input',{bubbles:true}));});
        var css='background: linear-gradient(135deg, '+p[1]+', '+p[2]+');';
        var tw='bg-gradient-to-br from-['+p[1]+'] to-['+p[2]+']';
        var vars=':root {\n  --gradient-from: '+p[1]+';\n  --gradient-to: '+p[2]+';\n}';
        $('adv-out').innerHTML='<pre class="adv-pre">'+esc(css+'\n\nTailwind:\n'+tw+'\n\nCSS variables:\n'+vars)+'</pre>'+
          '<button type="button" class="btn ghost" id="adv-cp">Copy CSS</button>';
        $('adv-cp').onclick=function(){copyText(css);};};
      wrap.appendChild(b);});}};
ADV['box-shadow-generator']={title:'Layered shadows and presets',html:
  '<div class="row"><button class="btn ghost" data-p="soft">Soft</button>'+
  '<button class="btn ghost" data-p="lifted">Lifted Card</button>'+
  '<button class="btn ghost" data-p="neumorph">Neumorphism</button>'+
  '<button class="btn ghost" data-p="glow">Glow</button>'+
  '<button class="btn ghost" data-p="hard">Hard / Retro</button></div>'+
  '<div class="adv-shadow-demo" id="adv-demo">Preview</div>'+advOut('adv-out'),
  init:function(root){
    var presets={
      soft:'0 4px 14px rgba(30,10,90,.12), 0 12px 34px rgba(30,10,90,.10)',
      lifted:'0 2px 4px rgba(0,0,0,.08), 0 10px 24px rgba(30,10,90,.16), 0 24px 54px rgba(30,10,90,.18)',
      neumorph:'8px 8px 16px #c9c9d6, -8px -8px 16px #ffffff',
      glow:'0 0 18px rgba(124,58,237,.55), 0 0 44px rgba(236,72,153,.35)',
      hard:'8px 8px 0 #17182b'};
    root.querySelectorAll('[data-p]').forEach(function(b){
      b.onclick=function(){var css='box-shadow: '+presets[b.dataset.p]+';';
        $('adv-demo').style.boxShadow=presets[b.dataset.p];
        $('adv-out').innerHTML='<pre class="adv-pre">'+esc(css)+'</pre>'+
          '<button type="button" class="btn ghost" id="adv-cp">Copy CSS</button>';
        $('adv-cp').onclick=function(){copyText(css);};};});}};
ADV['color-picker']={title:'Harmonies, conversions and contrast checker',html:
  '<div class="row"><button class="btn" id="adv-go">Analyze Current Color</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var hex=($('c')&&$('c').value)||'#5b4bdb';
    var r=parseInt(hex.slice(1,3),16),g=parseInt(hex.slice(3,5),16),b=parseInt(hex.slice(5,7),16);
    function lum(R,G,B){var f=function(v){v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4);};
      return 0.2126*f(R)+0.7152*f(G)+0.0722*f(B);}
    var L=lum(r,g,b);
    var vsWhite=(1.05)/(L+0.05),vsBlack=(L+0.05)/0.05;
    var mx=Math.max(r,g,b)/255,mn=Math.min(r,g,b)/255,l=(mx+mn)/2;
    var d=mx-mn,s=d===0?0:d/(1-Math.abs(2*l-1));
    var h=0;var R=r/255,G=g/255,B=b/255;
    if(d){if(mx===R)h=((G-B)/d)%6;else if(mx===G)h=(B-R)/d+2;else h=(R-G)/d+4;h*=60;if(h<0)h+=360;}
    function hslHex(hh,ss,ll){hh=((hh%360)+360)%360;ss/=100;ll/=100;
      var c=(1-Math.abs(2*ll-1))*ss,x=c*(1-Math.abs((hh/60)%2-1)),m=ll-c/2;
      var rgb=hh<60?[c,x,0]:hh<120?[x,c,0]:hh<180?[0,c,x]:hh<240?[0,x,c]:hh<300?[x,0,c]:[c,0,x];
      return '#'+rgb.map(function(v){return Math.round((v+m)*255).toString(16).padStart(2,'0');}).join('');}
    var harmonies=[['Complementary',h+180],['Analogous A',h+30],['Analogous B',h-30],
      ['Triadic A',h+120],['Triadic B',h+240]];
    var swatches=harmonies.map(function(x){var hx=hslHex(x[1],s*100,l*100);
      return '<button type="button" class="adv-swatch" data-v="'+hx+'" style="background:'+hx+'" title="'+x[0]+' '+hx+'"><span>'+x[0]+'<br>'+hx+'</span></button>';}).join('');
    var k=1-Math.max(R,G,B);
    var cmyk=k>=1?[0,0,0,100]:[Math.round((1-R-k)/(1-k)*100),Math.round((1-G-k)/(1-k)*100),
      Math.round((1-B-k)/(1-k)*100),Math.round(k*100)];
    $('adv-out').innerHTML='<pre class="adv-pre">'+esc(
      'HEX '+hex.toUpperCase()+'\nRGB rgb('+r+', '+g+', '+b+')\n'+
      'HSL hsl('+Math.round(h)+', '+Math.round(s*100)+'%, '+Math.round(l*100)+'%)\n'+
      'CMYK cmyk('+cmyk.join('%, ')+'%)\n'+
      'Contrast on white: '+vsWhite.toFixed(2)+':1 '+(vsWhite>=4.5?'(AA pass)':'(too light for body text)')+'\n'+
      'Contrast on black: '+vsBlack.toFixed(2)+':1 '+(vsBlack>=4.5?'(AA pass)':'(too dark for body text)'))+'</pre>'+
      '<b>Harmonies (click to copy)</b><div class="adv-swatches">'+swatches+'</div>';
    root.querySelectorAll('.adv-swatch').forEach(function(b2){
      b2.onclick=function(){copyText(b2.dataset.v);};});});}};

/* ===== Calculators ===== */
ADV['age-calculator']={title:'Next birthday, totals and zodiac',html:
  '<div class="row"><button class="btn" id="adv-go">Show Life Stats</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var v=val('dob');if(!v){toast('Pick a date of birth above');return;}
    var dob=new Date(v+'T00:00:00'),now=new Date();
    var days=Math.floor((now-dob)/864e5);
    var next=new Date(now.getFullYear(),dob.getMonth(),dob.getDate());
    if(next<new Date(now.getFullYear(),now.getMonth(),now.getDate()))
      next=new Date(now.getFullYear()+1,dob.getMonth(),dob.getDate());
    var toNext=Math.ceil((next-new Date(now.getFullYear(),now.getMonth(),now.getDate()))/864e5);
    var turning=next.getFullYear()-dob.getFullYear();
    var signs=[[1,19,'Capricorn'],[2,18,'Aquarius'],[3,20,'Pisces'],[4,19,'Aries'],[5,20,'Taurus'],
      [6,20,'Gemini'],[7,22,'Cancer'],[8,22,'Leo'],[9,22,'Virgo'],[10,22,'Libra'],
      [11,21,'Scorpio'],[12,21,'Sagittarius'],[12,31,'Capricorn']];
    var zodiac='Capricorn';
    for(var i=0;i<signs.length;i++){if(dob.getMonth()+1<signs[i][0]||
      (dob.getMonth()+1===signs[i][0]&&dob.getDate()<=signs[i][1])){zodiac=signs[i][2];break;}}
    var weeksLived=Math.floor(days/7),lifeWeeks=80*52;
    $('adv-out').innerHTML='<pre class="adv-pre">'+esc(
      'Total days lived: '+days.toLocaleString()+'\n'+
      'Total weeks: '+weeksLived.toLocaleString()+' · Total hours: '+(days*24).toLocaleString()+'\n'+
      'Next birthday: '+next.toDateString()+' (turning '+turning+') in '+toNext+' day(s)\n'+
      'Zodiac sign: '+zodiac+'\n'+
      'Day of birth: '+dob.toLocaleDateString('en-GB',{weekday:'long'}))+'</pre>'+
      '<b>Life in weeks (to age 80)</b><div class="adv-life"><i style="width:'+
      Math.min(100,weeksLived/lifeWeeks*100)+'%"></i></div>'+
      '<span class="muted">'+weeksLived.toLocaleString()+' of '+lifeWeeks.toLocaleString()+' weeks</span>';});}};
ADV['percentage-calculator']={title:'All percentage modes',html:
  '<div class="cols"><div><label class="f">Value A</label><input type="number" id="adv-a" value="80"></div>'+
  '<div><label class="f">Value B</label><input type="number" id="adv-b" value="100"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Calculate All Modes</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var a=parseFloat($('adv-a').value),b=parseFloat($('adv-b').value);
    if(isNaN(a)||isNaN(b)){toast('Enter both values');return;}
    var rows=[
      [a+'% of '+b,(a/100*b).toFixed(2)],
      [a+' is what % of '+b,b?(a/b*100).toFixed(2)+'%':'-'],
      ['Increase '+a+' by '+b+'%',(a*(1+b/100)).toFixed(2)],
      ['Decrease '+a+' by '+b+'%',(a*(1-b/100)).toFixed(2)],
      ['% change from '+a+' to '+b,a?((b-a)/Math.abs(a)*100).toFixed(2)+'%':'-'],
      ['% difference (average base)',((Math.abs(b-a)/((a+b)/2))*100).toFixed(2)+'%']];
    $('adv-out').innerHTML='<div class="adv-tablewrap"><table class="adv-table">'+
      rows.map(function(r){return '<tr><td>'+esc(r[0])+'</td><td><b>'+esc(r[1])+'</b></td></tr>';}).join('')+
      '</table></div>';});}};
ADV['bmi-calculator']={title:'Healthy range, imperial units and BMR',html:
  '<div class="cols"><div><label class="f">Height (feet)</label><input type="number" id="adv-ft" value="5" min="1"></div>'+
  '<div><label class="f">Height (inches)</label><input type="number" id="adv-in" value="8" min="0" max="11"></div>'+
  '<div><label class="f">Weight (lb)</label><input type="number" id="adv-lb" value="160" min="1"></div>'+
  '<div><label class="f">Age</label><input type="number" id="adv-age" value="30" min="1"></div>'+
  '<div><label class="f">Sex (for BMR)</label><select id="adv-sex"><option value="m">Male</option><option value="f">Female</option></select></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Calculate</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var cm=((+$('adv-ft').value||0)*12+(+$('adv-in').value||0))*2.54;
    var kg=(+$('adv-lb').value||0)*0.453592,age=+$('adv-age').value||30;
    if(!cm||!kg){toast('Enter height and weight');return;}
    var m=cm/100,bmi=kg/(m*m);
    var lo=18.5*m*m,hi=24.9*m*m;
    var bmr=10*kg+6.25*cm-5*age+($('adv-sex').value==='m'?5:-161);
    var cat=bmi<18.5?'Underweight':bmi<25?'Healthy':bmi<30?'Overweight':'Obese';
    var pct=Math.min(100,Math.max(0,(bmi-14)/(40-14)*100));
    $('adv-out').innerHTML='<pre class="adv-pre">'+esc(
      'BMI: '+bmi.toFixed(1)+' ('+cat+')\n'+
      'Healthy weight for your height: '+lo.toFixed(1)+' to '+hi.toFixed(1)+' kg ('+
      Math.round(lo*2.20462)+' to '+Math.round(hi*2.20462)+' lb)\n'+
      'BMR (calories at rest): '+Math.round(bmr)+' kcal/day\n'+
      'Light activity TDEE: '+Math.round(bmr*1.375)+' kcal/day · Moderate: '+Math.round(bmr*1.55)+' kcal/day')+'</pre>'+
      '<div class="adv-bmi-scale"><i style="left:'+pct+'%"></i></div>'+
      '<div class="adv-bmi-labels"><span>Under</span><span>Healthy</span><span>Over</span><span>Obese</span></div>';});}};
ADV['unit-converter']={title:'Temperature, data, speed, pressure and energy',html:
  '<div class="cols"><div><label class="f">Category</label><select id="adv-cat">'+
  '<option value="temp">Temperature</option><option value="data">Data storage</option>'+
  '<option value="speed">Speed</option><option value="pressure">Pressure</option>'+
  '<option value="energy">Energy</option><option value="area">Area</option></select></div>'+
  '<div><label class="f">Value</label><input type="number" id="adv-v" value="100"></div>'+
  '<div><label class="f">From</label><select id="adv-from"></select></div>'+
  '<div><label class="f">To</label><select id="adv-to"></select></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Convert</button>'+
  '<button class="btn ghost" id="adv-swap">Swap</button></div>'+advOut('adv-out'),
  init:function(root){
    var UNITS={
      temp:{'Celsius':null,'Fahrenheit':null,'Kelvin':null},
      data:{'Bytes':1,'KB':1e3,'MB':1e6,'GB':1e9,'TB':1e12,'KiB':1024,'MiB':1048576,'GiB':1073741824},
      speed:{'km/h':1,'mph':1.609344,'m/s':3.6,'knots':1.852,'Mach':1225.08},
      pressure:{'Pascal':1,'kPa':1e3,'bar':1e5,'psi':6894.76,'atm':101325,'mmHg':133.322},
      energy:{'Joule':1,'kJ':1e3,'calorie':4.184,'kcal':4184,'kWh':3.6e6,'BTU':1055.06},
      area:{'m²':1,'km²':1e6,'hectare':1e4,'acre':4046.86,'ft²':0.092903,'mile²':2589988.11}};
    function fill(){var cat=$('adv-cat').value;var names=Object.keys(UNITS[cat]);
      var opts=names.map(function(n){return '<option>'+n+'</option>';}).join('');
      $('adv-from').innerHTML=opts;$('adv-to').innerHTML=opts;
      if(names[1])$('adv-to').value=names[1];}
    function convert(){var cat=$('adv-cat').value,v=parseFloat($('adv-v').value);
      var from=$('adv-from').value,to=$('adv-to').value;
      if(isNaN(v)){toast('Enter a value');return;}
      var result;
      if(cat==='temp'){var c=from==='Celsius'?v:from==='Fahrenheit'?(v-32)*5/9:v-273.15;
        result=to==='Celsius'?c:to==='Fahrenheit'?c*9/5+32:c+273.15;}
      else result=v*UNITS[cat][from]/UNITS[cat][to];
      $('adv-out').innerHTML='<b style="font-size:20px">'+v+' '+esc(from)+' = '+
        (Math.abs(result)>=1e6||Math.abs(result)<0.001&&result!==0?result.toExponential(4):result.toLocaleString(undefined,{maximumFractionDigits:6}))+
        ' '+esc(to)+'</b>';}
    on(root,'#adv-cat','change',function(){fill();convert();});
    on(root,'#adv-go','click',convert);
    on(root,'#adv-swap','click',function(){var t=$('adv-from').value;
      $('adv-from').value=$('adv-to').value;$('adv-to').value=t;convert();});
    fill();convert();}};
ADV['gpa-calculator']={title:'Multi-semester CGPA and target planner',html:
  '<div class="cols"><div><label class="f">Semesters (GPA, credits per line)</label>'+
  '<textarea id="adv-sems" rows="4" placeholder="3.5, 15&#10;3.8, 16&#10;3.2, 14"></textarea></div>'+
  '<div><label class="f">Target CGPA</label><input type="number" id="adv-target" value="3.5" step="0.1" min="0" max="4">'+
  '<label class="f">Credits remaining</label><input type="number" id="adv-left" value="30" min="1"></div></div>'+
  '<div class="row"><button class="btn" id="adv-go">Calculate CGPA Plan</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var lines=$('adv-sems').value.split('\n').filter(function(l){return l.trim();});
    var points=0,credits=0;
    lines.forEach(function(l){var p=l.split(/[,\s]+/).map(Number);
      if(p[0]>=0&&p[1]>0){points+=p[0]*p[1];credits+=p[1];}});
    if(!credits){toast('Add semesters like: 3.5, 15');return;}
    var cgpa=points/credits,target=parseFloat($('adv-target').value),left=parseFloat($('adv-left').value);
    var needed=(target*(credits+left)-points)/left;
    var verdict=needed<=0?'Target already secured even with low grades.'
      :needed>4?'Target needs '+needed.toFixed(2)+' GPA, above 4.0, so it is not reachable in '+left+' credits. Add more credits or lower the target.'
      :'You need an average GPA of '+needed.toFixed(2)+' over the next '+left+' credits.';
    $('adv-out').innerHTML='<pre class="adv-pre">'+esc(
      'Current CGPA: '+cgpa.toFixed(2)+' over '+credits+' credits\n'+verdict)+'</pre>';});}};
ADV['date-difference-calculator']={title:'Business days and working-day planner',html:
  '<div class="row"><button class="btn" id="adv-go">Count Business Days Between Dates Above</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',function(){
    var a=val('d1'),b=val('d2');
    if(!a||!b){toast('Pick both dates above first');return;}
    var start=new Date(a+'T00:00:00'),end=new Date(b+'T00:00:00');
    if(end<start){var t=start;start=end;end=t;}
    var total=Math.round((end-start)/864e5)+1,biz=0,weekends=0;
    for(var d=new Date(start);d<=end;d.setDate(d.getDate()+1)){
      if(d.getDay()===0||d.getDay()===6)weekends++;else biz++;}
    $('adv-out').innerHTML='<pre class="adv-pre">'+esc(
      'Total days (inclusive): '+total+'\nBusiness days (Mon-Fri): '+biz+
      '\nWeekend days: '+weekends+'\nFull weeks: '+Math.floor(total/7)+
      '\nNote: public holidays are not subtracted.')+'</pre>';});}};
ADV['scientific-calculator']={title:'Graph f(x), constants and memory',html:
  '<div class="cols"><div><label class="f">Function f(x), e.g. sin(x), x^2-3x, sqrt(x)</label>'+
  '<input type="text" id="adv-fx" value="sin(x)"></div>'+
  '<div><label class="f">x from</label><input type="number" id="adv-xmin" value="-10"></div>'+
  '<div><label class="f">x to</label><input type="number" id="adv-xmax" value="10"></div></div>'+
  '<div class="row"><button class="btn" id="adv-plot">Plot Graph</button>'+
  '<button class="btn ghost" data-const="3.141592653589793">π</button>'+
  '<button class="btn ghost" data-const="2.718281828459045">e</button>'+
  '<button class="btn ghost" data-const="1.618033988749895">φ</button>'+
  '<button class="btn ghost" id="adv-mem">Memory: <span id="adv-memv">0</span></button></div>'+
  '<canvas id="adv-graph" width="720" height="420" class="preview-canvas" style="background:var(--surface)"></canvas>'+advOut('adv-out'),
  init:function(root){
    function compile(expr){
      if(!/^[0-9x+\-*/^().\s,a-z]*$/i.test(expr))throw new Error('Unsupported characters');
      var js=expr.replace(/\^/g,'**')
        .replace(/(\d)(x)/g,'$1*$2').replace(/(x)(\d)/g,'$1*$2')
        .replace(/\b(sin|cos|tan|asin|acos|atan|sinh|cosh|tanh|sqrt|abs|exp|floor|ceil|round)\b/g,'Math.$1')
        .replace(/\bln\b/g,'Math.log').replace(/\blog\b/g,'Math.log10')
        .replace(/\bpi\b/gi,'Math.PI');
      if(/[^0-9x+\-*/().\s,*MathPIa-z]/.test(js.replace(/Math\.\w+/g,'')))
        throw new Error('Unsupported function');
      return new Function('x','return ('+js+');');}
    on(root,'#adv-plot','click',function(){
      var expr=$('adv-fx').value.trim(),xmin=parseFloat($('adv-xmin').value),
          xmax=parseFloat($('adv-xmax').value);
      if(!expr||isNaN(xmin)||isNaN(xmax)||xmax<=xmin){toast('Check function and range');return;}
      var f;try{f=compile(expr);}catch(e){toast(e.message);return;}
      var c=$('adv-graph'),ctx=c.getContext('2d'),W=c.width,H=c.height;
      ctx.clearRect(0,0,W,H);
      var pts=[],ymin=Infinity,ymax=-Infinity;
      for(var i=0;i<=W;i++){var x=xmin+(xmax-xmin)*i/W;var y;
        try{y=f(x);}catch(e){y=NaN;}
        if(isFinite(y)){pts.push([x,y]);ymin=Math.min(ymin,y);ymax=Math.max(ymax,y);}
        else pts.push([x,NaN]);}
      if(!isFinite(ymin)){toast('Function has no plottable values in this range');return;}
      if(ymax===ymin){ymax+=1;ymin-=1;}
      var pad=(ymax-ymin)*0.12;ymax+=pad;ymin-=pad;
      var X=function(x){return (x-xmin)/(xmax-xmin)*W;};
      var Y=function(y){return H-(y-ymin)/(ymax-ymin)*H;};
      ctx.strokeStyle='rgba(120,110,180,.35)';ctx.lineWidth=1;
      ctx.beginPath();ctx.moveTo(X(0),0);ctx.lineTo(X(0),H);
      ctx.moveTo(0,Y(0));ctx.lineTo(W,Y(0));ctx.stroke();
      ctx.strokeStyle='#7c3aed';ctx.lineWidth=2.6;ctx.beginPath();var pen=false;
      pts.forEach(function(p){if(!isFinite(p[1])||p[1]<ymin||p[1]>ymax){pen=false;return;}
        if(!pen){ctx.moveTo(X(p[0]),Y(p[1]));pen=true;}else ctx.lineTo(X(p[0]),Y(p[1]));});
      ctx.stroke();
      $('adv-out').innerHTML='<b>f(x) = '+esc(expr)+'</b> · x from '+xmin+' to '+xmax+
        ' · y range '+ymin.toFixed(2)+' to '+ymax.toFixed(2);});
    root.querySelectorAll('[data-const]').forEach(function(b){
      b.onclick=function(){var d=$('disp');if(d){d.value=b.dataset.const;
        d.dispatchEvent(new Event('input',{bubbles:true}));}copyText(b.dataset.const);};});
    on(root,'#adv-mem','click',function(){
      var cur=parseFloat(localStorage.getItem('tn-calc-mem')||'0');
      var disp=parseFloat(($('disp')||{}).value);
      if(!isNaN(disp)&&disp!==cur){localStorage.setItem('tn-calc-mem',String(disp));
        $('adv-memv').textContent=disp;toast('Saved to memory');}
      else{var d=$('disp');if(d)d.value=cur;toast('Memory recalled');}});
    $('adv-memv').textContent=localStorage.getItem('tn-calc-mem')||'0';}};
ADV['currency-converter']={title:'Convert to many currencies at once',html:
  '<div class="row"><button class="btn" id="adv-go">Show Multi-Currency Table</button></div>'+advOut('adv-out'),
  init:function(root){on(root,'#adv-go','click',async function(){
    var amt=parseFloat(val('amt'))||1,from=val('from')||'USD';
    $('adv-out').textContent='Fetching live rates...';
    try{var res=await fetch('https://open.er-api.com/v6/latest/'+encodeURIComponent(from));
      var data=await res.json();
      if(!data.rates)throw new Error('No rates returned');
      var codes=['PKR','USD','EUR','GBP','AED','SAR','INR','CNY','JPY','CAD','AUD','TRY'];
      var rows=codes.filter(function(c){return data.rates[c];}).map(function(c){
        return '<tr><td>'+c+'</td><td><b>'+(amt*data.rates[c]).toLocaleString(undefined,{maximumFractionDigits:2})+
          '</b></td><td>1 '+from+' = '+data.rates[c].toLocaleString(undefined,{maximumFractionDigits:4})+' '+c+'</td></tr>';}).join('');
      $('adv-out').innerHTML='<b>'+amt+' '+esc(from)+'</b> converted · rates '+
        esc(data.time_last_update_utc||'today')+
        '<div class="adv-tablewrap"><table class="adv-table"><tr><th>Currency</th><th>You get</th><th>Rate</th></tr>'+rows+'</table></div>';
    }catch(e){$('adv-out').innerHTML='<div class="errbox">Could not fetch live rates: '+esc(e.message)+'</div>';}});}};

/* ===== Generators ===== */
ADV['password-generator']={title:'Passphrases, pronounceable and bulk passwords',html:
  '<div class="cols"><div><label class="f">Style</label><select id="adv-style">'+
  '<option value="passphrase">Passphrase (words)</option>'+
  '<option value="pronounceable">Pronounceable</option>'+
  '<option value="pin">Numeric PINs</option></select></div>'+
  '<div><label class="f">How many</label><input type="number" id="adv-count" value="10" min="1" max="50"></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="adv-ambig" checked> Exclude look-alike characters (0 O 1 l I)</label>'+
  '<div class="row"><button class="btn" id="adv-go">Generate Bulk</button>'+
  '<button class="btn ghost" id="adv-copy">Copy All</button></div>'+advOut('adv-out'),
  init:function(root){var last=[];
    var WORDS='apple river tiger mountain silver garden planet coffee window bridge harbor meadow thunder velvet crystal falcon jungle marble ocean pencil rocket saddle temple umbrella valley walnut yellow zephyr anchor beacon cactus dolphin ember forest glacier horizon island jasmine kettle lantern magnet nectar orchard pebble quartz rainbow sapphire tundra voyage willow'.split(' ');
    function rnd(n){var a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]%n;}
    on(root,'#adv-go','click',function(){
      var style=$('adv-style').value,count=Math.min(50,Math.max(1,+$('adv-count').value||10));
      last=[];
      for(var i=0;i<count;i++){
        if(style==='passphrase'){var w=[];
          for(var j=0;j<4;j++){var word=WORDS[rnd(WORDS.length)];
            w.push(word.charAt(0).toUpperCase()+word.slice(1));}
          last.push(w.join('-')+'-'+(10+rnd(90)));}
        else if(style==='pin'){var p='';for(var k=0;k<6;k++)p+=rnd(10);last.push(p);}
        else{var cons='bcdfghjkmnpqrstvwxz',vow='aeiou',s='';
          for(var m=0;m<5;m++)s+=cons[rnd(cons.length)]+vow[rnd(vow.length)];
          last.push(s.charAt(0).toUpperCase()+s.slice(1)+(10+rnd(90))+'!');}}
      $('adv-out').innerHTML=last.map(function(p){
        return '<div class="adv-hist-item"><code>'+esc(p)+'</code>'+
          '<button type="button" class="adv-mini" data-v="'+esc(p)+'">Copy</button></div>';}).join('');
      root.querySelectorAll('.adv-mini').forEach(function(b){
        b.onclick=function(){copyText(b.dataset.v);};});});
    on(root,'#adv-copy','click',function(){
      if(last.length)copyText(last.join('\n'));else toast('Generate first');});}};

/* ---------- Init ---------- */
document.addEventListener('DOMContentLoaded',function(){
  var panel=document.querySelector('.panel');if(!panel)return;
  var locked=false;
  try{if(window.TN_LAYERS&&window.TN_LAYERS.canUse)locked=!window.TN_LAYERS.canUse(slug).ok;}catch(e){}
  if(locked)return; /* layers overlay handles messaging; no advanced bypass */
  generalLayer(panel);
  var def=ADV[slug];
  if(!def)return;
  var section=el('<section class="panel adv-panel" aria-label="Advanced features"></section>');
  section.innerHTML='<div class="adv-head"><span class="adv-badge">ADVANCED</span><h2>'+esc(def.title)+'</h2></div>'+def.html;
  panel.parentNode.insertBefore(section,panel.nextSibling);
  try{def.init(section);}catch(e){
    section.insertAdjacentHTML('beforeend','<div class="errbox">Advanced tools could not start: '+esc(e.message)+'</div>');}
});
window.TN_ADVANCED={tools:Object.keys(ADV),stats:stats,rangeString:rangeString,parseRange:parseRange};
})();
