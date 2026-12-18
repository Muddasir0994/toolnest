/* ToolNest Spec layer: feature-specification extras per tool.
   Renders a second options panel under the Advanced panel.
   Respects Layers locking the same way advanced.js does. */
(function(){
'use strict';
var slug=document.body&&document.body.dataset?document.body.dataset.tool:'';
if(!slug)return;
function $(id){return document.getElementById(id);}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function el(h){var d=document.createElement('div');d.innerHTML=h;return d.firstElementChild;}
function on(root,sel,ev,fn){var n=root.querySelector(sel);if(n)n.addEventListener(ev,fn);return n;}
function val(id){var n=$(id);return n?n.value:'';}
function mainText(){var t=document.querySelector('.panel textarea');return t?t.value:'';}
function setMainText(v){var t=document.querySelector('.panel textarea');
  if(t){t.value=v;t.dispatchEvent(new Event('input',{bubbles:true}));}}
function dlText(t,name){downloadBlob(new Blob([t],{type:'text/plain;charset=utf-8'}),name||(slug+'-result.txt'));}
function canvasBlob(c,type,q){return new Promise(function(r){c.toBlob(r,type,q);});}
function loadImg(file){return new Promise(function(res,rej){var i=new Image();
  i.onload=function(){res(i);};i.onerror=function(){rej(new Error('Could not read image. HEIC is only supported in some browsers (Safari). Convert HEIC to JPG first if this fails.'));};
  i.src=URL.createObjectURL(file);});}
async function zip(items,name){
  if(typeof JSZip==='undefined'){toast('ZIP library still loading, retry in a moment');return;}
  var z=new JSZip();items.forEach(function(it){z.file(it.name,it.blob);});
  downloadBlob(await z.generateAsync({type:'blob'}),name);}
function out(id){return '<div class="result" id="'+id+'" aria-live="polite"></div>';}
function fileIn(id,label,accept,multiple){
  return '<label class="f">'+label+'</label><input type="file" id="'+id+'" accept="'+accept+'"'+(multiple?' multiple':'')+'>';}
var SPEC={};

/* ===== PDF spec extras ===== */
SPEC['pdf-merge']={title:'Merge with custom name and clear list',html:
  fileIn('sp-files','PDFs in merge order','application/pdf',true)+
  '<div class="cols"><div><label class="f">Output file name</label><input type="text" id="sp-name" value="merged-document"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Merge and Download</button>'+
  '<button class="btn ghost" id="sp-clear">Clear Selection</button></div>'+out('sp-out')+
  '<p class="muted">Password-protected PDFs show a clear error and are skipped from editing. Processing is local; very large files can use a lot of device memory.</p>',
  init:function(root){
    on(root,'#sp-clear','click',function(){$('sp-files').value='';$('sp-out').textContent='Selection cleared.';});
    on(root,'#sp-go','click',async function(){
      var files=[].slice.call($('sp-files').files);
      if(files.length<2){toast('Choose at least 2 PDFs');return;}
      var doc=await PDFLib.PDFDocument.create(),total=0,skipped=[];
      for(var i=0;i<files.length;i++){
        tnProgress($('sp-out'),i/files.length*100,'Merging '+files[i].name+'...');
        try{var src=await PDFLib.PDFDocument.load(await files[i].arrayBuffer());
          var pages=await doc.copyPages(src,src.getPageIndices());
          pages.forEach(function(p){doc.addPage(p);});total+=src.getPageCount();}
        catch(e){skipped.push(files[i].name+' (password-protected or damaged)');}}
      if(!total){$('sp-out').innerHTML='<div class="errbox">No PDF could be merged. '+esc(skipped.join(', '))+'</div>';return;}
      var name=($('sp-name').value.trim()||'merged-document').replace(/\.pdf$/i,'')+'.pdf';
      $('sp-out').innerHTML='<b>'+total+' pages merged</b>'+(skipped.length?'<br>Skipped: '+esc(skipped.join(', ')):'');
      downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),name);});}};
SPEC['pdf-split']={title:'Split every page or every N pages (ZIP)',html:
  fileIn('sp-file','PDF file','application/pdf')+
  '<div class="cols"><div><label class="f">Mode</label><select id="sp-mode">'+
  '<option value="1">Every page separate</option><option value="n">Every N pages</option>'+
  '<option value="half">Two halves</option></select></div>'+
  '<div><label class="f">N pages per file</label><input type="number" id="sp-n" value="2" min="1"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Split and Download ZIP</button></div>'+out('sp-out'),
  init:function(root){on(root,'#sp-go','click',async function(){
    var f=$('sp-file').files[0];if(!f){toast('Choose a PDF first');return;}
    try{var src=await PDFLib.PDFDocument.load(await f.arrayBuffer());
      var total=src.getPageCount(),mode=$('sp-mode').value;
      var chunk=mode==='1'?1:mode==='half'?Math.ceil(total/2):Math.max(1,+$('sp-n').value||1);
      var items=[];
      for(var start=0;start<total;start+=chunk){
        tnProgress($('sp-out'),start/total*100,'Creating part '+(items.length+1)+'...');
        var doc=await PDFLib.PDFDocument.create();
        var idx=[];for(var i=start;i<Math.min(total,start+chunk);i++)idx.push(i);
        var pages=await doc.copyPages(src,idx);
        pages.forEach(function(p){doc.addPage(p);});
        items.push({name:'pages-'+(start+1)+'-'+(start+idx.length)+'.pdf',
          blob:new Blob([await doc.save()],{type:'application/pdf'})});}
      $('sp-out').innerHTML='<b>'+items.length+' file(s)</b> from '+total+' pages.';
      if(items.length===1)downloadBlob(items[0].blob,items[0].name);
      else await zip(items,'split-pages.zip');
    }catch(e){$('sp-out').innerHTML='<div class="errbox">Could not split: '+esc(e.message)+'</div>';}});}};
SPEC['pdf-to-images']={title:'DPI presets and quality',html:
  fileIn('sp-file','PDF file','application/pdf')+
  '<div class="cols"><div><label class="f">DPI</label><select id="sp-dpi">'+
  '<option value="72">72 DPI screen</option><option value="150" selected>150 DPI balanced</option>'+
  '<option value="300">300 DPI print</option></select></div>'+
  '<div><label class="f">Format</label><select id="sp-fmt"><option value="image/jpeg">JPG</option>'+
  '<option value="image/png">PNG</option><option value="image/webp">WebP</option></select></div>'+
  '<div><label class="f">Quality: <span id="sp-qv">90</span>%</label><input type="range" id="sp-q" min="30" max="100" value="90"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Convert at Chosen DPI (ZIP)</button></div>'+out('sp-out'),
  init:function(root){
    on(root,'#sp-q','input',function(){$('sp-qv').textContent=this.value;});
    on(root,'#sp-go','click',async function(){
      var f=$('sp-file').files[0];if(!f){toast('Choose a PDF first');return;}
      if(!window.pdfjsLib){toast('PDF library loading, retry');return;}
      pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
      var pdf=await pdfjsLib.getDocument({data:await f.arrayBuffer()}).promise;
      var scale=+$('sp-dpi').value/72,fmt=$('sp-fmt').value;
      var ext=fmt.split('/')[1].replace('jpeg','jpg'),items=[],totalSize=0;
      for(var i=1;i<=pdf.numPages;i++){
        tnProgress($('sp-out'),i/pdf.numPages*100,'Page '+i+' of '+pdf.numPages+' at '+$('sp-dpi').value+' DPI...');
        var page=await pdf.getPage(i),vp=page.getViewport({scale:scale});
        var c=document.createElement('canvas');c.width=vp.width;c.height=vp.height;
        var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,c.width,c.height);
        await page.render({canvasContext:ctx,viewport:vp}).promise;
        var blob=await canvasBlob(c,fmt,+$('sp-q').value/100);totalSize+=blob.size;
        items.push({name:'page-'+i+'.'+ext,blob:blob});}
      $('sp-out').innerHTML='<b>'+items.length+' pages</b> at '+$('sp-dpi').value+' DPI, about '+fmtBytes(totalSize)+' total.';
      await zip(items,'pdf-images-'+$('sp-dpi').value+'dpi.zip');});}};
SPEC['pdf-rotate']={title:'Rotate all, odd or even pages',html:
  fileIn('sp-file','PDF file','application/pdf')+
  '<div class="cols"><div><label class="f">Apply to</label><select id="sp-which">'+
  '<option value="all">All pages</option><option value="odd">Odd pages</option><option value="even">Even pages</option></select></div>'+
  '<div><label class="f">Degrees</label><select id="sp-deg"><option>90</option><option>180</option><option>270</option></select></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Rotate and Download</button></div>'+out('sp-out'),
  init:function(root){on(root,'#sp-go','click',async function(){
    var f=$('sp-file').files[0];if(!f){toast('Choose a PDF first');return;}
    try{var doc=await PDFLib.PDFDocument.load(await f.arrayBuffer());
      var which=$('sp-which').value,deg=+$('sp-deg').value,n=0;
      doc.getPages().forEach(function(page,i){
        var pageNo=i+1;
        if(which==='all'||(which==='odd'&&pageNo%2===1)||(which==='even'&&pageNo%2===0)){
          page.setRotation(PDFLib.degrees((page.getRotation().angle+deg)%360));n++;}});
      $('sp-out').innerHTML='<b>'+n+' page(s)</b> rotated '+deg+' degrees.';
      downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'rotated-'+f.name);
    }catch(e){$('sp-out').innerHTML='<div class="errbox">'+esc(e.message)+'</div>';}});}};
SPEC['image-to-pdf']={title:'A3, Legal, custom size, multiple per page',html:
  fileIn('sp-files','Images','image/*',true)+
  '<div class="cols"><div><label class="f">Page size</label><select id="sp-size">'+
  '<option value="595x842">A4</option><option value="842x1191">A3</option>'+
  '<option value="612x792">Letter</option><option value="612x1008">Legal</option></select></div>'+
  '<div><label class="f">Images per page</label><select id="sp-per"><option>1</option><option>2</option><option>4</option><option>6</option></select></div>'+
  '<div><label class="f">Background</label><input type="color" id="sp-bg" value="#ffffff" style="height:50px"></div>'+
  '<div><label class="f">Image quality: <span id="sp-qv">90</span>%</label><input type="range" id="sp-q" min="40" max="100" value="90"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Build PDF</button></div>'+out('sp-out'),
  init:function(root){
    on(root,'#sp-q','input',function(){$('sp-qv').textContent=this.value;});
    on(root,'#sp-go','click',async function(){
      var files=[].slice.call($('sp-files').files);
      if(!files.length){toast('Choose images first');return;}
      var doc=await PDFLib.PDFDocument.create();
      var dims=$('sp-size').value.split('x').map(Number),per=+$('sp-per').value;
      var cols=per===1?1:per===2?1:2,rows=Math.ceil(per/cols);
      var bg=$('sp-bg').value;
      var rgb=PDFLib.rgb(parseInt(bg.slice(1,3),16)/255,parseInt(bg.slice(3,5),16)/255,parseInt(bg.slice(5,7),16)/255);
      for(var start=0;start<files.length;start+=per){
        var page=doc.addPage(dims);
        page.drawRectangle({x:0,y:0,width:dims[0],height:dims[1],color:rgb});
        var cw=dims[0]/cols,ch=dims[1]/rows;
        for(var k=0;k<per&&start+k<files.length;k++){
          tnProgress($('sp-out'),(start+k)/files.length*100,'Adding '+files[start+k].name+'...');
          var imgEl=await loadImg(files[start+k]);
          var c=document.createElement('canvas');c.width=imgEl.naturalWidth;c.height=imgEl.naturalHeight;
          c.getContext('2d').drawImage(imgEl,0,0);
          var jpg=await canvasBlob(c,'image/jpeg',+$('sp-q').value/100);
          var img=await doc.embedJpg(await jpg.arrayBuffer());
          var scale=Math.min((cw-36)/img.width,(ch-36)/img.height);
          var w=img.width*scale,h=img.height*scale;
          var col=k%cols,row=Math.floor(k/cols);
          page.drawImage(img,{x:col*cw+(cw-w)/2,y:dims[1]-(row+1)*ch+(ch-h)/2,width:w,height:h});}}
      $('sp-out').innerHTML='<b>'+files.length+' images</b> on '+Math.ceil(files.length/per)+' page(s).';
      downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'images-grid.pdf');});}};
SPEC['pdf-compressor']={title:'Compression presets explained',html:
  '<div class="adv-tablewrap"><table class="adv-table"><tr><th>Preset</th><th>Best for</th><th>Text selectable</th></tr>'+
  '<tr><td>Lossless</td><td>Office documents, small saving</td><td>Yes</td></tr>'+
  '<tr><td>Balanced 150 DPI</td><td>Most scans, good quality</td><td>No, pages become images</td></tr>'+
  '<tr><td>Small 110 DPI</td><td>Email limits</td><td>No</td></tr>'+
  '<tr><td>Tiny 85 DPI</td><td>WhatsApp / strict limits, visible quality loss</td><td>No</td></tr></table></div>'+
  '<p class="muted">Warning: raster modes trade quality and selectable text for size. Keep your original PDF. Very large PDFs can use a lot of device memory; temporary data is discarded when you leave the page.</p>',
  init:function(){}};

/* ===== Image spec extras ===== */
SPEC['image-compressor']={title:'Before / after comparison slider',html:
  fileIn('sp-file','Image to compare','image/*')+
  '<div class="cols"><div><label class="f">Quality: <span id="sp-qv">60</span>%</label>'+
  '<input type="range" id="sp-q" min="10" max="100" value="60"></div></div>'+
  '<div id="sp-compare"></div>'+out('sp-out'),
  init:function(root){var img=null,file=null;
    async function render(){if(!img)return;
      var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;
      c.getContext('2d').drawImage(img,0,0);
      var blob=await canvasBlob(c,'image/jpeg',+$('sp-q').value/100);
      var before=URL.createObjectURL(file),after=URL.createObjectURL(blob);
      $('sp-compare').innerHTML='<div class="sp-compare"><img src="'+before+'" alt="Before">'+
        '<div class="sp-compare-after" style="width:50%"><img src="'+after+'" alt="After"></div>'+
        '<input type="range" id="sp-slider" min="0" max="100" value="50" aria-label="Comparison slider"></div>';
      var wrap=$('sp-compare').querySelector('.sp-compare');
      var afterBox=wrap.querySelector('.sp-compare-after');
      var afterImg=afterBox.querySelector('img');
      function sync(){afterImg.style.width=wrap.clientWidth+'px';}
      sync();window.addEventListener('resize',sync);
      $('sp-slider').oninput=function(){afterBox.style.width=this.value+'%';};
      $('sp-out').innerHTML='Before: '+fmtBytes(file.size)+' · After: <b>'+fmtBytes(blob.size)+'</b> ('+
        Math.max(0,Math.round((1-blob.size/file.size)*100))+'% smaller). Drag the slider to compare.';}
    on(root,'#sp-file','change',async function(){file=this.files[0];
      if(file){img=await loadImg(file);render();}});
    on(root,'#sp-q','input',function(){$('sp-qv').textContent=this.value;render();});}};
SPEC['image-resizer']={title:'Interpolation and background control',html:
  fileIn('sp-file','Image','image/*')+
  '<div class="cols"><div><label class="f">Max width (px)</label><input type="number" id="sp-maxw" value="1200" min="50"></div>'+
  '<div><label class="f">Smoothing</label><select id="sp-smooth"><option value="high">High quality</option>'+
  '<option value="medium">Medium</option><option value="low">Low / pixel sharp</option></select></div>'+
  '<div><label class="f">Background</label><input type="color" id="sp-bg" value="#ffffff" style="height:50px"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Resize and Download</button></div>'+out('sp-out'),
  init:function(root){on(root,'#sp-go','click',async function(){
    var f=$('sp-file').files[0];if(!f){toast('Choose an image first');return;}
    var img=await loadImg(f),maxw=+$('sp-maxw').value||1200;
    var scale=Math.min(1,maxw/img.naturalWidth);
    var c=document.createElement('canvas');
    c.width=Math.round(img.naturalWidth*scale);c.height=Math.round(img.naturalHeight*scale);
    var ctx=c.getContext('2d');ctx.fillStyle=$('sp-bg').value;ctx.fillRect(0,0,c.width,c.height);
    ctx.imageSmoothingEnabled=$('sp-smooth').value!=='low';
    ctx.imageSmoothingQuality=$('sp-smooth').value;
    ctx.drawImage(img,0,0,c.width,c.height);
    $('sp-out').innerHTML='<b>'+img.naturalWidth+'x'+img.naturalHeight+'</b> → <b>'+c.width+'x'+c.height+'</b>';
    downloadBlob(await canvasBlob(c,'image/jpeg',0.92),'resized-'+c.width+'x'+c.height+'.jpg');});}};
SPEC['image-converter']={title:'Format support check including AVIF',html:
  '<div class="row"><button class="btn ghost" id="sp-check">Check This Browser</button></div>'+out('sp-out')+
  '<p class="muted">HEIC photos open only in browsers with HEIC support (mainly Safari). If a HEIC file fails here, convert it to JPG on your phone first. AVIF saving depends on browser support and is checked honestly below.</p>',
  init:function(root){on(root,'#sp-check','click',async function(){
    var c=document.createElement('canvas');c.width=c.height=8;
    var formats=['image/jpeg','image/png','image/webp','image/avif'];
    var rows=[];
    for(var i=0;i<formats.length;i++){
      var blob=await canvasBlob(c,formats[i],0.9);
      rows.push('<tr><td>'+formats[i].split('/')[1].toUpperCase()+'</td><td>'+
        (blob&&blob.type===formats[i]?'✓ Supported':'✗ Not supported in this browser')+'</td></tr>');}
    $('sp-out').innerHTML='<div class="adv-tablewrap"><table class="adv-table">'+rows.join('')+'</table></div>';});}};
SPEC['image-cropper']={title:'Output format and exact dimensions',html:
  '<div class="cols"><div><label class="f">Download format</label><select id="sp-fmt">'+
  '<option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WebP</option></select></div>'+
  '<div><label class="f">Quality: <span id="sp-qv">92</span>%</label><input type="range" id="sp-q" min="40" max="100" value="92"></div></div>'+
  '<p class="muted">Ratios 1:1, 4:3, 16:9 and 9:16 are in the main cropper. Use Advanced above for rotate, flip and circular crop, then download here in your chosen format.</p>'+
  '<div class="row"><button class="btn" id="sp-go">Download Advanced Canvas</button></div>'+out('sp-out'),
  init:function(root){
    on(root,'#sp-q','input',function(){$('sp-qv').textContent=this.value;});
    on(root,'#sp-go','click',async function(){
      var c=document.getElementById('adv-canvas');
      if(!c){toast('Load an image in Advanced first');return;}
      var fmt=$('sp-fmt').value,ext=fmt.split('/')[1].replace('jpeg','jpg');
      $('sp-out').textContent='Output: '+c.width+' x '+c.height+' px '+ext.toUpperCase();
      downloadBlob(await canvasBlob(c,fmt,+$('sp-q').value/100),'cropped.'+ext);});}};
SPEC['passport-photo-maker']={title:'A4 sheet, PDF output and requirements note',html:
  '<div class="row"><button class="btn" id="sp-a4">Download A4 Sheet (8 copies)</button>'+
  '<button class="btn ghost" id="sp-pdf">Download Sheet as PDF</button></div>'+out('sp-out')+
  '<p class="muted">Background removal is not faked here: choose the background color above only if your photo already has a plain background, or take the photo against a white/blue wall. Always confirm size and background rules with the issuing authority (NADRA, passport office or embassy) before printing.</p>',
  init:function(root){
    async function sheetCanvas(){
      var imgEl=$('img');
      if(!imgEl||!imgEl.src){toast('Add your photo above first');return null;}
      var preset=$('preset'),pw=413,ph=531;
      if(preset){var m=preset.value.match(/(\d+)[x,](\d+)/);
        if(m){pw=Math.round(+m[1]*300/25.4);ph=Math.round(+m[2]*300/25.4);}}
      var W=2480,H=3508,c=document.createElement('canvas');c.width=W;c.height=H;
      var ctx=c.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,W,H);
      var img=new Image();img.src=imgEl.src;await img.decode().catch(function(){});
      var cols=2,rows=4,cw=W/cols,ch=H/rows;
      var scale=Math.min(cw/pw,ch/ph)*0.92,w=pw*scale,h=ph*scale,n=0;
      for(var r=0;r<rows;r++)for(var col=0;col<cols;col++,n++){
        var x=col*cw+(cw-w)/2,y=r*ch+(ch-h)/2;
        var sa=img.naturalWidth/img.naturalHeight,ta=pw/ph,sw,sh,sx,sy;
        if(sa>ta){sh=img.naturalHeight;sw=sh*ta;sx=(img.naturalWidth-sw)/2;sy=0;}
        else{sw=img.naturalWidth;sh=sw/ta;sx=0;sy=(img.naturalHeight-sh)/2;}
        ctx.drawImage(img,sx,sy,sw,sh,x,y,w,h);
        ctx.strokeStyle='rgba(0,0,0,.3)';ctx.setLineDash([8,8]);ctx.strokeRect(x,y,w,h);ctx.setLineDash([]);}
      return c;}
    on(root,'#sp-a4','click',async function(){var c=await sheetCanvas();if(!c)return;
      $('sp-out').innerHTML='<b>A4 sheet ready:</b> 8 copies at 300 DPI. Print at 100% scale.';
      downloadBlob(await canvasBlob(c,'image/jpeg',0.95),'passport-a4-sheet.jpg');});
    on(root,'#sp-pdf','click',async function(){var c=await sheetCanvas();if(!c)return;
      if(typeof PDFLib==='undefined'){toast('PDF library loading, retry');return;}
      var doc=await PDFLib.PDFDocument.create();
      var jpg=await canvasBlob(c,'image/jpeg',0.92);
      var img=await doc.embedJpg(await jpg.arrayBuffer());
      var page=doc.addPage([595,842]);
      page.drawImage(img,{x:0,y:0,width:595,height:842});
      downloadBlob(new Blob([await doc.save()],{type:'application/pdf'}),'passport-a4-sheet.pdf');});}};
SPEC['image-watermark']={title:'Nine positions, font and saved preset',html:
  fileIn('sp-files','Images (batch)','image/*',true)+
  '<div class="cols"><div><label class="f">Text</label><input type="text" id="sp-txt" value="© ToolNest"></div>'+
  '<div><label class="f">Position</label><select id="sp-pos">'+
  '<option value="br">Bottom right</option><option value="bc">Bottom center</option><option value="bl">Bottom left</option>'+
  '<option value="mr">Middle right</option><option value="mc">Center</option><option value="ml">Middle left</option>'+
  '<option value="tr">Top right</option><option value="tc">Top center</option><option value="tl">Top left</option></select></div>'+
  '<div><label class="f">Font</label><select id="sp-font"><option>Arial</option><option>Georgia</option><option>Verdana</option><option>Courier New</option></select></div>'+
  '<div><label class="f">Color</label><input type="color" id="sp-color" value="#ffffff" style="height:50px"></div>'+
  '<div><label class="f">Rotation (degrees)</label><input type="number" id="sp-rot" value="0" min="-90" max="90"></div>'+
  '<div><label class="f">Opacity: <span id="sp-ov">60</span>%</label><input type="range" id="sp-op" min="10" max="100" value="60"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Apply to Batch</button>'+
  '<button class="btn ghost" id="sp-save">Save Preset</button>'+
  '<button class="btn ghost" id="sp-load">Load Preset</button></div>'+out('sp-out'),
  init:function(root){
    on(root,'#sp-op','input',function(){$('sp-ov').textContent=this.value;});
    on(root,'#sp-save','click',function(){
      localStorage.setItem('tn-wm-preset',JSON.stringify({
        txt:$('sp-txt').value,pos:$('sp-pos').value,font:$('sp-font').value,
        color:$('sp-color').value,rot:$('sp-rot').value,op:$('sp-op').value}));
      toast('Watermark preset saved');});
    on(root,'#sp-load','click',function(){
      try{var p=JSON.parse(localStorage.getItem('tn-wm-preset')||'null');
        if(!p){toast('No preset saved yet');return;}
        $('sp-txt').value=p.txt;$('sp-pos').value=p.pos;$('sp-font').value=p.font;
        $('sp-color').value=p.color;$('sp-rot').value=p.rot;$('sp-op').value=p.op;
        $('sp-ov').textContent=p.op;toast('Preset loaded');}catch(e){toast('Preset could not load');}});
    on(root,'#sp-go','click',async function(){
      var files=[].slice.call($('sp-files').files);
      if(!files.length){toast('Choose images first');return;}
      var items=[];
      for(var i=0;i<files.length;i++){
        var img=await loadImg(files[i]);
        var c=document.createElement('canvas');c.width=img.naturalWidth;c.height=img.naturalHeight;
        var ctx=c.getContext('2d');ctx.drawImage(img,0,0);
        var size=Math.max(18,Math.round(c.width/18));
        ctx.font='700 '+size+'px '+$('sp-font').value;
        ctx.globalAlpha=+$('sp-op').value/100;ctx.fillStyle=$('sp-color').value;
        ctx.shadowColor='rgba(0,0,0,.5)';ctx.shadowBlur=6;
        var txt=$('sp-txt').value,tw=ctx.measureText(txt).width,pad=size*0.8;
        var pos=$('sp-pos').value;
        var x=pos[1]==='l'?pad:pos[1]==='c'?(c.width-tw)/2:c.width-tw-pad;
        var y=pos[0]==='t'?pad+size:pos[0]==='m'?c.height/2:c.height-pad;
        ctx.save();ctx.translate(x+tw/2,y-size/2);
        ctx.rotate((+$('sp-rot').value||0)*Math.PI/180);
        ctx.fillText(txt,-tw/2,size/2);ctx.restore();ctx.globalAlpha=1;
        items.push({name:files[i].name.replace(/\.[^.]+$/,'')+'-watermarked.jpg',
          blob:await canvasBlob(c,'image/jpeg',0.92)});}
      $('sp-out').innerHTML='<b>'+items.length+' image(s)</b> watermarked.';
      if(items.length===1)downloadBlob(items[0].blob,items[0].name);
      else await zip(items,'watermarked.zip');});}};
SPEC['favicon-generator']={title:'Text favicon, ICO, SVG and tab preview',html:
  '<div class="cols"><div><label class="f">Letter or emoji</label><input type="text" id="sp-letter" value="T" maxlength="2"></div>'+
  '<div><label class="f">Background</label><input type="color" id="sp-bg" value="#5b21b6" style="height:50px"></div>'+
  '<div><label class="f">Text color</label><input type="color" id="sp-fg" value="#ffffff" style="height:50px"></div>'+
  '<div><label class="f">Shape</label><select id="sp-shape"><option value="rounded">Rounded square</option>'+
  '<option value="circle">Circle</option><option value="square">Square</option></select></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Download Text Favicon Pack</button></div>'+out('sp-out'),
  init:function(root){on(root,'#sp-go','click',async function(){
    var letter=$('sp-letter').value||'T',bg=$('sp-bg').value,fg=$('sp-fg').value,shape=$('sp-shape').value;
    function draw(s){var c=document.createElement('canvas');c.width=c.height=s;
      var ctx=c.getContext('2d');ctx.fillStyle=bg;
      if(shape==='circle'){ctx.beginPath();ctx.arc(s/2,s/2,s/2,0,Math.PI*2);ctx.fill();}
      else if(shape==='rounded'&&ctx.roundRect){ctx.beginPath();ctx.roundRect(0,0,s,s,s*0.22);ctx.fill();}
      else ctx.fillRect(0,0,s,s);
      ctx.fillStyle=fg;ctx.font='800 '+Math.round(s*0.58)+'px Arial';
      ctx.textAlign='center';ctx.textBaseline='middle';
      ctx.fillText(letter,s/2,s/2+s*0.03);return c;}
    var sizes=[16,32,48,180,192,512],items=[],png32=null;
    for(var i=0;i<sizes.length;i++){var s=sizes[i];
      var blob=await canvasBlob(draw(s),'image/png');
      if(s===32)png32=blob;
      items.push({name:s===180?'apple-touch-icon.png':'favicon-'+s+'x'+s+'.png',blob:blob});}
    /* ICO container embedding the 32px PNG */
    var pngBytes=new Uint8Array(await png32.arrayBuffer());
    var ico=new Uint8Array(6+16+pngBytes.length);
    var dv=new DataView(ico.buffer);
    dv.setUint16(0,0,true);dv.setUint16(2,1,true);dv.setUint16(4,1,true);
    ico[6]=32;ico[7]=32;ico[8]=0;ico[9]=0;
    dv.setUint16(10,1,true);dv.setUint16(12,32,true);
    dv.setUint32(14,pngBytes.length,true);dv.setUint32(18,22,true);
    ico.set(pngBytes,22);
    items.push({name:'favicon.ico',blob:new Blob([ico],{type:'image/x-icon'})});
    var svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'+
      (shape==='circle'?'<circle cx="32" cy="32" r="32" fill="'+bg+'"/>'
        :'<rect width="64" height="64" rx="'+(shape==='rounded'?14:0)+'" fill="'+bg+'"/>')+
      '<text x="32" y="44" font-family="Arial" font-weight="800" font-size="36" fill="'+fg+'" text-anchor="middle">'+
      esc(letter)+'</text></svg>';
    items.push({name:'favicon.svg',blob:new Blob([svg],{type:'image/svg+xml'})});
    var preview=URL.createObjectURL(await canvasBlob(draw(64),'image/png'));
    $('sp-out').innerHTML='<b>Tab preview</b><div class="sp-tab sp-tab-light"><img src="'+preview+'" alt=""> Your Site Title ×</div>'+
      '<div class="sp-tab sp-tab-dark"><img src="'+preview+'" alt=""> Your Site Title ×</div>'+
      '<p class="muted">Pack: PNG 16/32/48/180/192/512, favicon.ico and favicon.svg.</p>';
    await zip(items,'text-favicon-pack.zip');});}};

/* ===== Text spec extras ===== */
function specText(title,extra,fn){
  return{title:title,html:extra+'<div class="row"><button class="btn" id="sp-go">Run</button>'+
    '<button class="btn ghost" id="sp-copy">Copy</button><button class="btn ghost" id="sp-dl">Download</button></div>'+out('sp-out'),
  init:function(root){var last='';
    on(root,'#sp-go','click',function(){var r=fn(mainText(),root);if(r==null)return;
      last=typeof r==='string'?r:r.text;
      $('sp-out').innerHTML=typeof r==='string'?'<pre class="adv-pre">'+esc(r)+'</pre>':r.html;});
    on(root,'#sp-copy','click',function(){if(last)copyText(last);else toast('Run it first');});
    on(root,'#sp-dl','click',function(){if(last)dlText(last);else toast('Run it first');});}};}

SPEC['word-counter']=specText('Longest, shortest and sentence length','',function(t){
  var words=t.match(/\S+/g)||[];
  if(!words.length){toast('Add text above first');return null;}
  var sorted=words.slice().sort(function(a,b){return b.length-a.length;});
  var sents=t.split(/[.!?]+/).filter(function(s){return s.trim();});
  var report='Longest word: '+sorted[0]+' ('+sorted[0].length+' letters)\n'+
    'Shortest word: '+sorted[sorted.length-1]+' ('+sorted[sorted.length-1].length+' letters)\n'+
    'Average sentence length: '+(sents.length?(words.length/sents.length).toFixed(1):0)+' words\n'+
    'Unique words: '+new Set(words.map(function(w){return w.toLowerCase();})).size;
  return report;});
SPEC['character-counter']=specText('Character breakdown','',function(t){
  var count=function(re){return (t.match(re)||[]).length;};
  var report='Letters: '+count(/[A-Za-z]/g)+'\nUppercase: '+count(/[A-Z]/g)+
    '\nLowercase: '+count(/[a-z]/g)+'\nNumbers: '+count(/[0-9]/g)+
    '\nSpaces: '+count(/ /g)+'\nTabs: '+count(/\t/g)+'\nNew lines: '+count(/\n/g)+
    '\nSymbols: '+count(/[^A-Za-z0-9\s]/g)+
    '\nEmoji / pictographs: '+count(/\p{Extended_Pictographic}/gu)+
    '\nUnicode code points: '+[...t].length;
  return report;});
SPEC['case-converter']=specText('Capitalize and toggle case','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var cap=t.toLowerCase().replace(/\b\w/g,function(c){return c.toUpperCase();});
  var toggle=t.split('').map(function(c){
    return c===c.toUpperCase()?c.toLowerCase():c.toUpperCase();}).join('');
  return 'Capitalize Each Word:\n'+cap+'\n\ntOGGLE cASE:\n'+toggle;});
SPEC['remove-duplicate-lines']=specText('Which lines were duplicated','',function(t){
  var counts={},order=[];
  t.split('\n').forEach(function(l){var k=l.trim().toLowerCase();
    if(!k)return;if(!counts[k]){counts[k]={line:l,n:0};order.push(k);}counts[k].n++;});
  var dups=order.filter(function(k){return counts[k].n>1;});
  if(!dups.length)return 'No duplicate lines found. Every line is unique.';
  return dups.map(function(k){return counts[k].n+'x  '+counts[k].line;}).join('\n')+
    '\n\n'+dups.length+' duplicated line(s), '+
    dups.reduce(function(a,k){return a+counts[k].n-1;},0)+' extra copies.';});
SPEC['online-notepad']={title:'Search, rename, duplicate and print notes',html:
  '<div class="cols"><div><label class="f">Search saved notes</label><input type="text" id="sp-search" placeholder="Type to filter"></div></div>'+
  '<div class="row"><button class="btn ghost" id="sp-rename">Rename Selected</button>'+
  '<button class="btn ghost" id="sp-dup">Duplicate Selected</button>'+
  '<button class="btn ghost" id="sp-print">Print Current Note</button>'+
  '<button class="btn ghost" id="sp-md">Export Markdown</button>'+
  '<button class="btn ghost" id="sp-html">Export HTML</button></div>'+out('sp-out')+
  '<p class="muted">Notes are stored only in this browser (local storage). Clearing browser data deletes them, so export important notes.</p>',
  init:function(root){
    function notes(){try{return JSON.parse(localStorage.getItem('tn-notes')||'[]');}catch(e){return[];}}
    function save(n){localStorage.setItem('tn-notes',JSON.stringify(n));}
    function selected(){var sel=$('adv-notes');return sel?+sel.value:0;}
    on(root,'#sp-search','input',function(){
      var q=this.value.toLowerCase(),n=notes();
      var hits=n.filter(function(x){return (x.title+' '+x.text).toLowerCase().indexOf(q)>-1;});
      $('sp-out').innerHTML=q?'<b>'+hits.length+' note(s)</b> match "'+esc(q)+'": '+
        hits.map(function(x){return esc(x.title||'Untitled');}).join(', '):'';});
    on(root,'#sp-rename','click',function(){var n=notes(),i=selected();
      if(!n[i]){toast('Save and select a note in Advanced first');return;}
      var name=prompt('New note name',n[i].title||'');
      if(name){n[i].title=name;save(n);toast('Renamed. Reload the list above by refreshing.');}});
    on(root,'#sp-dup','click',function(){var n=notes(),i=selected();
      if(!n[i]){toast('Save and select a note in Advanced first');return;}
      n.splice(i+1,0,{title:(n[i].title||'Note')+' copy',text:n[i].text,at:Date.now()});
      save(n);toast('Note duplicated');});
    on(root,'#sp-print','click',function(){
      var w=window.open('','_blank');
      if(!w){toast('Pop-up blocked, allow pop-ups to print');return;}
      w.document.write('<title>'+esc(val('title')||'Note')+'</title>'+
        '<pre style="font-family:Georgia,serif;font-size:16px;line-height:1.7;white-space:pre-wrap">'+
        esc(mainText())+'</pre>');
      w.document.close();w.focus();w.print();});
    on(root,'#sp-md','click',function(){
      dlText('# '+(val('title')||'Note')+'\n\n'+mainText(),'note.md');});
    on(root,'#sp-html','click',function(){
      var html='<!DOCTYPE html><html><head><meta charset="UTF-8"><title>'+
        esc(val('title')||'Note')+'</title></head><body><pre style="font-family:Georgia,serif;white-space:pre-wrap">'+
        esc(mainText())+'</pre></body></html>';
      downloadBlob(new Blob([html],{type:'text/html'}),'note.html');});}};
SPEC['lorem-ipsum-generator']=specText('English filler and structured output',
  '<div class="cols"><div><label class="f">Style</label><select id="sp-style">'+
  '<option value="latin">Standard Latin</option><option value="english">English filler</option>'+
  '<option value="random">Random Latin words</option></select></div>'+
  '<div><label class="f">Structure</label><select id="sp-struct">'+
  '<option value="p">Paragraphs</option><option value="list">Bullet list (HTML)</option>'+
  '<option value="quote">Blockquote (HTML)</option><option value="headings">Headings + paragraphs (HTML)</option></select></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="sp-start" checked> Start with "Lorem ipsum"</label>',
  function(t,root){
    var latin='lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt labore dolore magna aliqua'.split(' ');
    var english='the quick brown fox jumps over a lazy dog while bright ideas turn into useful products for people everywhere every single day'.split(' ');
    var style=root.querySelector('#sp-style').value;
    var bank=style==='english'?english:latin;
    var count=Math.max(1,Math.min(20,+$('n').value||3));
    function sentence(){var w=[];for(var i=0;i<11;i++)w.push(bank[Math.floor(Math.random()*bank.length)]);
      var s=w.join(' ');return s.charAt(0).toUpperCase()+s.slice(1)+'.';}
    var paras=[];
    for(var p=0;p<count;p++){var ss=[];for(var s=0;s<4;s++)ss.push(sentence());paras.push(ss.join(' '));}
    if(root.querySelector('#sp-start').checked&&style!=='english')
      paras[0]='Lorem ipsum dolor sit amet, '+paras[0].charAt(0).toLowerCase()+paras[0].slice(1);
    var struct=root.querySelector('#sp-struct').value;
    if(struct==='list')return '<ul>\n'+paras.map(function(p){return '  <li>'+p+'</li>';}).join('\n')+'\n</ul>';
    if(struct==='quote')return paras.map(function(p){return '<blockquote>'+p+'</blockquote>';}).join('\n');
    if(struct==='headings')return paras.map(function(p,i){
      return '<h2>Section '+(i+1)+'</h2>\n<p>'+p+'</p>';}).join('\n');
    return paras.join('\n\n');});
SPEC['diff-checker']=specText('Ignore case/whitespace and unified diff',
  '<label class="adv-check"><input type="checkbox" id="sp-case"> Ignore case</label>'+
  '<label class="adv-check"><input type="checkbox" id="sp-ws"> Ignore whitespace differences</label>',
  function(t,root){
    var a=val('a'),b=val('b');
    if(!a&&!b){toast('Fill both boxes above first');return null;}
    var norm=function(s){if(root.querySelector('#sp-case').checked)s=s.toLowerCase();
      if(root.querySelector('#sp-ws').checked)s=s.replace(/\s+/g,' ').trim();return s;};
    var A=a.split('\n'),B=b.split('\n');
    var setA={},setB={};
    A.forEach(function(l){setA[norm(l)]=1;});B.forEach(function(l){setB[norm(l)]=1;});
    var out=['--- Original','+++ Changed'];
    var added=0,removed=0;
    A.forEach(function(l){if(!setB[norm(l)]){out.push('- '+l);removed++;}});
    B.forEach(function(l){if(!setA[norm(l)]){out.push('+ '+l);added++;}});
    if(!added&&!removed)out.push('(no differences with these settings)');
    return out.join('\n')+'\n\n'+added+' line(s) added, '+removed+' removed.';});
SPEC['slug-generator']=specText('Urdu slug, transliteration and SEO preview','',function(t){
  if(!t.trim()){toast('Add a title above first');return null;}
  var line=t.split('\n')[0];
  var urduSlug=line.trim().replace(/\s+/g,'-').replace(/[^\p{L}\p{N}-]/gu,'');
  var map={'ا':'a','آ':'aa','ب':'b','پ':'p','ت':'t','ٹ':'t','ث':'s','ج':'j','چ':'ch',
    'ح':'h','خ':'kh','د':'d','ڈ':'d','ذ':'z','ر':'r','ڑ':'r','ز':'z','ژ':'zh','س':'s',
    'ش':'sh','ص':'s','ض':'z','ط':'t','ظ':'z','ع':'a','غ':'gh','ف':'f','ق':'q','ک':'k',
    'گ':'g','ل':'l','م':'m','ن':'n','ں':'n','و':'o','ہ':'h','ھ':'h','ء':'','ی':'i','ے':'e'};
  var translit=line.split('').map(function(c){return map[c]!==undefined?map[c]:c;}).join('')
    .toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').replace(/-+/g,'-');
  var report='Urdu/Arabic slug: '+urduSlug+'\nTransliterated slug: '+translit+
    '\nNote: transliteration is basic and approximate, check spelling before publishing.';
  return{text:report,html:'<pre class="adv-pre">'+esc(report)+'</pre>'+
    '<b>SEO URL preview</b><div class="adv-serp"><div class="adv-serp-site">example.com › '+esc(translit)+'</div>'+
    '<div class="adv-serp-title">'+esc(line)+'</div></div>'};});
SPEC['word-frequency']=specText('Top N, minimum length and sorting',
  '<div class="cols"><div><label class="f">Show top</label><select id="sp-top">'+
  '<option>10</option><option>20</option><option>50</option><option value="0">All</option></select></div>'+
  '<div><label class="f">Minimum word length</label><input type="number" id="sp-min" value="3" min="1"></div>'+
  '<div><label class="f">Sort by</label><select id="sp-sort"><option value="freq">Frequency</option>'+
  '<option value="alpha">Alphabetical</option></select></div></div>',
  function(t,root){
    var min=+root.querySelector('#sp-min').value||1;
    var words=(t.toLowerCase().match(/[a-z0-9']+/g)||[]).filter(function(w){return w.length>=min;});
    var freq={};words.forEach(function(w){freq[w]=(freq[w]||0)+1;});
    var keys=Object.keys(freq);
    keys.sort(root.querySelector('#sp-sort').value==='alpha'
      ?function(a,b){return a.localeCompare(b);}
      :function(a,b){return freq[b]-freq[a];});
    var top=+root.querySelector('#sp-top').value;
    if(top)keys=keys.slice(0,top);
    var csv='word,count\n'+keys.map(function(k){return k+','+freq[k];}).join('\n');
    var max=keys.length?Math.max.apply(null,keys.map(function(k){return freq[k];})):1;
    var rows=keys.map(function(k){
      return '<div class="adv-bar-row"><span>'+esc(k)+'</span><i style="width:'+
        Math.round(freq[k]/max*100)+'%"></i><b>'+freq[k]+'</b></div>';}).join('');
    return{text:csv,html:'<b>'+words.length+' words, '+Object.keys(freq).length+' unique</b>'+rows};});
SPEC['find-and-replace']={title:'Undo last replace',html:
  '<div class="row"><button class="btn ghost" id="sp-undo">Undo (restore text before last advanced replace)</button></div>'+out('sp-out'),
  init:function(root){
    var snapshot='';
    document.addEventListener('click',function(e){
      if(e.target&&e.target.id==='adv-go')snapshot=mainText();});
    on(root,'#sp-undo','click',function(){
      if(!snapshot){toast('Nothing to undo yet. Run the Advanced replace first.');return;}
      setMainText(snapshot);snapshot='';
      $('sp-out').textContent='Restored the text from before the last advanced replace.';});}};
SPEC['sort-lines']=specText('Clean numbers, symbols and count report',
  '<label class="adv-check"><input type="checkbox" id="sp-nums"> Remove leading numbers (1. 2) etc)</label>'+
  '<label class="adv-check"><input type="checkbox" id="sp-symbols"> Remove special characters</label>'+
  '<label class="adv-check"><input type="checkbox" id="sp-spaces" checked> Collapse extra spaces and tabs</label>',
  function(t,root){
    var before=t.split('\n').length;
    var lines=t.split('\n').map(function(l){
      if(root.querySelector('#sp-nums').checked)l=l.replace(/^\s*\d+[\).\]:-]?\s*/,'');
      if(root.querySelector('#sp-symbols').checked)l=l.replace(/[^\p{L}\p{N}\s]/gu,'');
      if(root.querySelector('#sp-spaces').checked)l=l.replace(/[\t ]+/g,' ').trim();
      return l;}).filter(Boolean);
    lines.sort(function(a,b){return a.localeCompare(b,undefined,{numeric:true,sensitivity:'base'});});
    return{text:lines.join('\n'),html:'<b>'+before+' lines → '+lines.length+' lines</b> after cleaning and sorting.'+
      '<pre class="adv-pre">'+esc(lines.join('\n'))+'</pre>'};});
SPEC['text-reverser']=specText('Emoji-safe and RTL aware reverse','',function(t){
  if(!t){toast('Add text above first');return null;}
  var graphemes;
  if(window.Intl&&Intl.Segmenter){
    graphemes=[...new Intl.Segmenter(undefined,{granularity:'grapheme'}).segment(t)]
      .map(function(s){return s.segment;});}
  else graphemes=[...t];
  var reversed=graphemes.reverse().join('');
  var rtl=/[\u0600-\u06FF]/.test(t);
  return{text:reversed,html:'<pre class="adv-pre" dir="'+(rtl?'rtl':'ltr')+'">'+esc(reversed)+'</pre>'+
    '<p class="muted">Emoji and combined characters stay intact.'+
    (rtl?' Urdu/Arabic (RTL) text detected and shown right-to-left.':'')+'</p>'};});
SPEC['fancy-text-generator']=specText('Small caps, bubble and square styles','',function(t){
  var text=(val('t')||t||'ToolNest').trim();
  var small={'a':'ᴀ','b':'ʙ','c':'ᴄ','d':'ᴅ','e':'ᴇ','f':'ꜰ','g':'ɢ','h':'ʜ','i':'ɪ',
    'j':'ᴊ','k':'ᴋ','l':'ʟ','m':'ᴍ','n':'ɴ','o':'ᴏ','p':'ᴘ','q':'ǫ','r':'ʀ','s':'ꜱ',
    't':'ᴛ','u':'ᴜ','v':'ᴠ','w':'ᴡ','x':'x','y':'ʏ','z':'ᴢ'};
  function mapRange(base){return text.split('').map(function(c){
    var code=c.toLowerCase().charCodeAt(0);
    return code>=97&&code<=122?String.fromCodePoint(base+code-97):c;}).join('');}
  var styles={
    'Small caps':text.toLowerCase().split('').map(function(c){return small[c]||c;}).join(''),
    'Bubble':mapRange(0x24D0),
    'Square':mapRange(0x1F130),
    'Fullwidth':text.split('').map(function(c){
      var code=c.charCodeAt(0);
      return code>=33&&code<=126?String.fromCharCode(code+0xFEE0):c===' '?'\u3000':c;}).join('')};
  var out=Object.keys(styles).map(function(k){return k+': '+styles[k];}).join('\n');
  return{text:out,html:Object.keys(styles).map(function(k){
    return '<div class="adv-hist-item"><span><b>'+k+':</b> '+esc(styles[k])+'</span>'+
      '<button type="button" class="adv-mini" data-v="'+esc(styles[k])+'">Copy</button></div>';}).join('')+
      '<p class="muted">Fancy Unicode can look broken on some old devices and screen readers. Use it for display names, not important information.</p>'};});
SPEC['basic-grammar-checker']=specText('Common typos and British/American spelling','',function(t){
  if(!t.trim()){toast('Add text above first');return null;}
  var typos={teh:'the',recieve:'receive',adress:'address',seperate:'separate',
    occured:'occurred',definately:'definitely',goverment:'government',enviroment:'environment',
    accross:'across',untill:'until',withing:'within',langauge:'language',writen:'written',
    grammer:'grammar',publich:'publish',tommorrow:'tomorrow',becuase:'because',thier:'their',
    freind:'friend',libary:'library',neccessary:'necessary',accomodate:'accommodate'};
  var british={color:'colour',organize:'organise',center:'centre',program:'programme (non-computing)',
    traveled:'travelled',check:'cheque (banking)'};
  var fixed=t,found=[];
  Object.keys(typos).forEach(function(w){
    var re=new RegExp('\\b'+w+'\\b','gi');
    if(re.test(fixed)){found.push(w+' → '+typos[w]);
      fixed=fixed.replace(re,typos[w]);}});
  var ukHints=Object.keys(british).filter(function(w){
    return new RegExp('\\b'+w+'\\b','i').test(t);})
    .map(function(w){return w+' → British: '+british[w];});
  var report=(found.length?'Typos fixed:\n'+found.join('\n'):'No common typos found.')+
    (ukHints.length?'\n\nSpelling variants:\n'+ukHints.join('\n'):'')+
    '\n\nCorrected text:\n'+fixed+
    '\n\nNote: this is a rule-based checker, not AI. It catches common patterns only.';
  return report;});
SPEC['markdown-to-html']={title:'Insert table, task list and code block',html:
  '<div class="row"><button class="btn ghost" data-ins="table">Insert Table</button>'+
  '<button class="btn ghost" data-ins="task">Insert Task List</button>'+
  '<button class="btn ghost" data-ins="code">Insert Code Block</button>'+
  '<button class="btn ghost" data-ins="quote">Insert Quote</button></div>'+out('sp-out')+
  '<p class="muted">Preview uses the Marked library with GitHub-flavored Markdown. Treat pasted Markdown from strangers as untrusted: raw HTML inside it can run in a page that renders it without sanitization.</p>',
  init:function(root){
    var snippets={
      table:'\n| Name | Value |\n| --- | --- |\n| Example | 123 |\n',
      task:'\n- [x] Done task\n- [ ] Pending task\n',
      code:'\n```js\nconsole.log("Hello");\n```\n',
      quote:'\n> A wise quote goes here.\n'};
    root.querySelectorAll('[data-ins]').forEach(function(b){
      b.onclick=function(){setMainText(mainText()+snippets[b.dataset.ins]);
        $('sp-out').textContent='Inserted. The live preview above updates automatically.';};});}};

/* ===== Developer spec extras ===== */
SPEC['json-formatter']=specText('Indent choice and escape / unescape',
  '<div class="cols"><div><label class="f">Indent</label><select id="sp-indent">'+
  '<option value="2">2 spaces</option><option value="4">4 spaces</option><option value="tab">Tabs</option></select></div>'+
  '<div><label class="f">Mode</label><select id="sp-mode"><option value="pretty">Beautify</option>'+
  '<option value="escape">Escape as JSON string</option><option value="unescape">Unescape JSON string</option></select></div></div>',
  function(t,root){
    var mode=root.querySelector('#sp-mode').value;
    if(mode==='escape')return JSON.stringify(t);
    if(mode==='unescape'){try{return JSON.parse(t);}catch(e){
      toast('Not a valid JSON string: '+e.message);return null;}}
    var v;try{v=JSON.parse(t);}catch(e){toast('Invalid JSON: '+e.message);return null;}
    var ind=root.querySelector('#sp-indent').value;
    return JSON.stringify(v,null,ind==='tab'?'\t':+ind);});
SPEC['json-validator']=specText('Schema check: required fields and types',
  '<div class="cols"><div><label class="f">Required fields (comma separated)</label>'+
  '<input type="text" id="sp-req" placeholder="name, email, age"></div>'+
  '<div><label class="f">Expected types (field:type)</label>'+
  '<input type="text" id="sp-types" placeholder="name:string, age:number"></div></div>',
  function(t,root){
    var v;try{v=JSON.parse(t);}catch(e){
      return{text:'Invalid JSON',html:'<div class="errbox">✗ '+esc(e.message)+
        '<br>Hints: check for a missing comma, unquoted key, trailing comma, or unclosed bracket/quote.</div>'};}
    var rootType=Array.isArray(v)?'array':v===null?'null':typeof v;
    var problems=[];
    var req=root.querySelector('#sp-req').value.split(',').map(function(s){return s.trim();}).filter(Boolean);
    req.forEach(function(f){if(!v||typeof v!=='object'||!(f in v))problems.push('Missing required field: '+f);});
    root.querySelector('#sp-types').value.split(',').forEach(function(pair){
      var p=pair.split(':').map(function(s){return s.trim();});
      if(p.length===2&&v&&p[0]in v){
        var actual=Array.isArray(v[p[0]])?'array':v[p[0]]===null?'null':typeof v[p[0]];
        if(actual!==p[1])problems.push('Type mismatch: '+p[0]+' is '+actual+', expected '+p[1]);}});
    var report='Valid JSON ✓\nRoot type: '+rootType+
      (problems.length?'\nSchema problems:\n'+problems.join('\n'):'\nSchema check passed.');
    return{text:report,html:problems.length
      ?'<div class="errbox">'+esc(report).replace(/\n/g,'<br>')+'</div>'
      :'<div class="okbox">'+esc(report).replace(/\n/g,'<br>')+'</div>'};});
SPEC['json-to-csv']=specText('Column order, missing value and header toggle',
  '<div class="cols"><div><label class="f">Columns in order (blank = all)</label>'+
  '<input type="text" id="sp-cols" placeholder="name, email, city"></div>'+
  '<div><label class="f">Missing value text</label><input type="text" id="sp-missing" value=""></div></div>'+
  '<label class="adv-check"><input type="checkbox" id="sp-header" checked> Include header row</label>',
  function(t,root){
    var v;try{v=JSON.parse(t);}catch(e){toast('Main box must contain JSON');return null;}
    var arr=Array.isArray(v)?v:[v];
    var cols=root.querySelector('#sp-cols').value.split(',').map(function(s){return s.trim();}).filter(Boolean);
    if(!cols.length){arr.forEach(function(row){Object.keys(row||{}).forEach(function(k){
      if(cols.indexOf(k)<0)cols.push(k);});});}
    var missing=root.querySelector('#sp-missing').value;
    var cell=function(x){x=x==null?missing:String(x);
      return /[",\n]/.test(x)?'"'+x.replace(/"/g,'""')+'"':x;};
    var lines=[];
    if(root.querySelector('#sp-header').checked)lines.push(cols.join(','));
    arr.forEach(function(row){lines.push(cols.map(function(c){return cell(row?row[c]:null);}).join(','));});
    return lines.join('\n');});
SPEC['base64-encode-decode']={title:'Decode Base64 back to a file',html:
  '<div class="cols"><div><label class="f">File name for decoded download</label>'+
  '<input type="text" id="sp-name" value="decoded-file.bin"></div></div>'+
  '<div class="row"><button class="btn" id="sp-go">Validate and Download File</button></div>'+out('sp-out'),
  init:function(root){on(root,'#sp-go','click',function(){
    var t=mainText().trim().replace(/\s/g,'').replace(/-/g,'+').replace(/_/g,'/');
    if(!t){toast('Paste Base64 in the main box first');return;}
    if(/[^A-Za-z0-9+/=]/.test(t)){
      $('sp-out').innerHTML='<div class="errbox">Invalid Base64 characters found. Only A-Z, a-z, 0-9, +, / and = padding are allowed.</div>';return;}
    try{var bin=atob(t);var bytes=new Uint8Array(bin.length);
      for(var i=0;i<bin.length;i++)bytes[i]=bin.charCodeAt(i);
      $('sp-out').innerHTML='<b>Valid Base64</b> · '+fmtBytes(bytes.length)+' decoded.';
      downloadBlob(new Blob([bytes]),$('sp-name').value||'decoded-file.bin');
    }catch(e){$('sp-out').innerHTML='<div class="errbox">Invalid Base64: check padding (=) at the end.</div>';}});}};
SPEC['url-encode-decode']=specText('Component vs full URL and plus mode',
  '<div class="cols"><div><label class="f">Mode</label><select id="sp-mode">'+
  '<option value="component">Component (encodeURIComponent)</option>'+
  '<option value="full">Full URL (keep : / ? &amp; =)</option>'+
  '<option value="plus">Query style (space as +)</option>'+
  '<option value="decode">Decode</option></select></div></div>',
  function(t,root){
    var mode=root.querySelector('#sp-mode').value;
    if(mode==='decode'){
      if(/%(?![0-9A-Fa-f]{2})/.test(t))
        return{text:t,html:'<div class="errbox">Invalid percent-encoding: every % must be followed by two hex digits.</div>'};
      try{return decodeURIComponent(t.replace(/\+/g,' '));}
      catch(e){toast('Decode failed: '+e.message);return null;}}
    if(mode==='full')return encodeURI(t);
    if(mode==='plus')return encodeURIComponent(t).replace(/%20/g,'+');
    return encodeURIComponent(t);});
SPEC['html-entity-converter']=specText('Preserve existing entities','',function(t){
  if(!t){toast('Add text above first');return null;}
  var preserved=t.replace(/&(?!(amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)/g,'&amp;')
    .replace(/</g,'&lt;').replace(/>/g,'&gt;');
  return 'Existing entities kept, new specials escaped:\n'+preserved;});
SPEC['css-minifier']=specText('Shorten colors and zero units (safe rules)','',function(t){
  if(!t.trim()){toast('Paste CSS above first');return null;}
  var out=t.replace(/\/\*[\s\S]*?\*\//g,'')
    .replace(/#([0-9a-fA-F])\1([0-9a-fA-F])\2([0-9a-fA-F])\3\b/g,'#$1$2$3')
    .replace(/\b0(px|em|rem|%|vh|vw)\b/g,'0')
    .replace(/\s*([{}:;,>])\s*/g,'$1').replace(/;}/g,'}')
    .replace(/\s+/g,' ').trim();
  var pct=Math.round((1-out.length/t.length)*100);
  return{text:out,html:'<b>'+t.length+' → '+out.length+' chars ('+pct+'% smaller)</b>'+
    '<pre class="adv-pre">'+esc(out)+'</pre>'};});
SPEC['javascript-minifier']=specText('Syntax check and size report','',function(t){
  if(!t.trim()){toast('Paste JavaScript above first');return null;}
  try{new Function(t);}catch(e){
    return{text:'Syntax error',html:'<div class="errbox">Syntax error: '+esc(e.message)+'</div>'};}
  var lines=t.split('\n').length;
  var report='Syntax: valid ✓\nSize: '+t.length+' chars, '+lines+' lines\n'+
    'Note: this tool minifies whitespace and comments safely. It does not rename variables (mangling) or obfuscate, because unsafe renaming can break code.';
  return report;});
SPEC['regex-tester']={title:'Explain pattern and safety guard',html:
  '<div class="row"><button class="btn ghost" id="sp-explain">Explain Pattern</button>'+
  '<button class="btn ghost" data-preset="email">Email preset</button>'+
  '<button class="btn ghost" data-preset="url">URL preset</button>'+
  '<button class="btn ghost" data-preset="phone">Phone preset</button></div>'+out('sp-out'),
  init:function(root){
    var presets={email:'[\\w.+-]+@[\\w-]+\\.[\\w.]+',
      url:'https?:\\/\\/[^\\s]+',phone:'\\+?\\d[\\d\\s-]{7,}\\d'};
    root.querySelectorAll('[data-preset]').forEach(function(b){
      b.onclick=function(){var pat=$('pat');
        if(pat){pat.value=presets[b.dataset.preset];
          pat.dispatchEvent(new Event('input',{bubbles:true}));}};});
    on(root,'#sp-explain','click',function(){
      var pat=val('pat'),text=val('t');
      if(!pat){toast('Enter a pattern above');return;}
      if(pat.length>500||text.length>50000){
        $('sp-out').innerHTML='<div class="errbox">Safety guard: pattern or text too long for live testing (ReDoS protection).</div>';return;}
      var tokens=[
        [/\\d/g,'\\d = any digit'],[/\\w/g,'\\w = word character'],[/\\s/g,'\\s = whitespace'],
        [/\./g,'. = any character'],[/\*/g,'* = zero or more'],[/\+/g,'+ = one or more'],
        [/\?/g,'? = optional'],[/\^/g,'^ = start'],[/\$/g,'$ = end'],
        [/\[[^\]]+\]/g,'[...] = character class'],[/\([^)]*\)/g,'(...) = capture group'],
        [/\|/g,'| = OR'],[/\{(\d+),?(\d*)\}/g,'{n,m} = repeat range']];
      var found=[];
      tokens.forEach(function(tk){if(tk[0].test(pat))found.push(tk[1]);});
      var named=[...pat.matchAll(/\(\?<([A-Za-z_]\w*)>/g)].map(function(m){return m[1];});
      $('sp-out').innerHTML='<b>Pattern breakdown</b><ul>'+
        (found.length?found.map(function(f){return '<li>'+esc(f)+'</li>';}).join('')
          :'<li>Plain literal text match</li>')+'</ul>'+
        (named.length?'<p>Named groups: '+esc(named.join(', '))+'</p>':'')+
        '<p class="muted">Runs on the JavaScript RegExp engine. Flags g i m s u are controlled above.</p>';});}};
/* MD5 (RFC 1321) compact implementation, tested against known vectors */
function md5(input){
  var bytes=new TextEncoder().encode(input);
  var S=[7,12,17,22,7,12,17,22,7,12,17,22,7,12,17,22,5,9,14,20,5,9,14,20,5,9,14,20,5,9,14,20,
    4,11,16,23,4,11,16,23,4,11,16,23,4,11,16,23,6,10,15,21,6,10,15,21,6,10,15,21,6,10,15,21];
  var K=[];for(var i=0;i<64;i++)K[i]=Math.floor(Math.abs(Math.sin(i+1))*4294967296);
  var origLen=bytes.length;
  var paddedLen=Math.floor((origLen+9+63)/64)*64;
  var msg=new Uint8Array(paddedLen);msg.set(bytes);msg[origLen]=0x80;
  var dv=new DataView(msg.buffer);
  dv.setUint32(paddedLen-8,(origLen*8)>>>0,true);
  dv.setUint32(paddedLen-4,Math.floor(origLen/536870912),true);
  var a0=0x67452301,b0=0xefcdab89,c0=0x98badcfe,d0=0x10325476;
  function rotl(x,c){return (x<<c)|(x>>>(32-c));}
  for(var off=0;off<paddedLen;off+=64){
    var M=[];for(i=0;i<16;i++)M[i]=dv.getUint32(off+i*4,true);
    var A=a0,B=b0,C=c0,D=d0;
    for(i=0;i<64;i++){
      var F,g;
      if(i<16){F=(B&C)|(~B&D);g=i;}
      else if(i<32){F=(D&B)|(~D&C);g=(5*i+1)%16;}
      else if(i<48){F=B^C^D;g=(3*i+5)%16;}
      else{F=C^(B|~D);g=(7*i)%16;}
      F=(F+A+K[i]+M[g])>>>0;A=D;D=C;C=B;
      B=(B+rotl(F,S[i]))>>>0;}
    a0=(a0+A)>>>0;b0=(b0+B)>>>0;c0=(c0+C)>>>0;d0=(d0+D)>>>0;}
  return [a0,b0,c0,d0].map(function(n){
    var s='';for(var j=0;j<4;j++)s+=((n>>(j*8))&255).toString(16).padStart(2,'0');
    return s;}).join('');}
SPEC['hash-generator']={title:'All hashes together including MD5',html:
  '<div class="row"><button class="btn" id="sp-go">Hash Text Above (MD5, SHA-1/256/384/512)</button></div>'+out('sp-out')+
  '<p class="muted">MD5 and SHA-1 are broken for security use. Use SHA-256 or stronger for passwords and integrity checks.</p>',
  init:function(root){on(root,'#sp-go','click',async function(){
    var t=mainText();
    if(!t){toast('Enter text above first');return;}
    var rows=[['MD5',md5(t)]];
    var algos=['SHA-1','SHA-256','SHA-384','SHA-512'];
    for(var i=0;i<algos.length;i++){
      var digest=await crypto.subtle.digest(algos[i],new TextEncoder().encode(t));
      rows.push([algos[i],[].map.call(new Uint8Array(digest),function(b){
        return b.toString(16).padStart(2,'0');}).join('')]);}
    $('sp-out').innerHTML=rows.map(function(r){
      return '<div class="adv-hist-item"><span><b>'+r[0]+'</b><br><code class="adv-code">'+r[1]+'</code></span>'+
        '<button type="button" class="adv-mini" data-v="'+r[1]+'">Copy</button></div>';}).join('');
    root.querySelectorAll('.adv-mini').forEach(function(b){
      b.onclick=function(){copyText(b.dataset.v);};});});}};

/* ---------- Init ---------- */
document.addEventListener('DOMContentLoaded',function(){
  var def=SPEC[slug];if(!def)return;
  var locked=false;
  try{if(window.TN_LAYERS&&window.TN_LAYERS.canUse)locked=!window.TN_LAYERS.canUse(slug).ok;}catch(e){}
  if(locked)return;
  var adv=document.querySelector('.adv-panel');
  var panel=document.querySelector('.panel');
  var anchor=adv||panel;if(!anchor)return;
  var section=el('<section class="panel adv-panel" aria-label="More options"></section>');
  section.innerHTML='<div class="adv-head"><span class="adv-badge">MORE</span><h2>'+esc(def.title)+'</h2></div>'+def.html;
  anchor.parentNode.insertBefore(section,anchor.nextSibling);
  section.querySelectorAll('input,textarea,select').forEach(function(n){
    if(!n.getAttribute('aria-label')&&n.id)n.setAttribute('aria-label',n.id.replace(/[-_]/g,' '));});
  try{def.init(section);}catch(e){
    section.insertAdjacentHTML('beforeend','<div class="errbox">Options could not start: '+esc(e.message)+'</div>');}
});
window.TN_SPEC={tools:Object.keys(SPEC),md5:md5};
})();
