/* ODIRAH concept site: shared behaviour for every page. */
(function(){
  var root=document.documentElement; root.classList.add('js');
  var B=root.getAttribute('data-base')||'';
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var okEmail=function(v){return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);};
  var esc=function(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');};
  var $=function(s,c){return (c||document).querySelector(s);};
  var $$=function(s,c){return [].slice.call((c||document).querySelectorAll(s));};

  var ARCH=[
    {id:'silk-and-ashes',n:'I',arch:'The Maiden',name:'Silk & Ashes',story:'Silver morning light on silk. The self before the world arrived.',tone:'#EDE5E1'},
    {id:'skin-and-shadow',n:'II',arch:'The Lover',name:'Skin & Shadow',story:'Warm skin, a shadow on the wall, the hour no one else sees.',tone:'#E8DCD2'},
    {id:'ember-and-desire',n:'III',arch:'The Seductress',name:'Ember & Desire',story:'Velvet, ember and a mirror that keeps your secret.',tone:'#EBD9D3'},
    {id:'stars-and-whisper',n:'IV',arch:'The Wanderer',name:'Stars & Whisper',story:'A tent of light under the open sky. Home is where you breathe.',tone:'#E4E0E2'},
    {id:'velvet-and-poise',n:'V',arch:'The Queen',name:'Velvet & Poise',story:'Stillness, gold, and a key she has always held.',tone:'#E9E0DD'},
    {id:'rain-and-solace',n:'VI',arch:'The Healer',name:'Rain & Solace',story:'Rain on old stone. The quiet that puts you back together.',tone:'#E5E4DA'}
  ];
  var PRODUCTS={kit:{name:'Discovery Kit',meta:'6 × 7/10 ml · all six',img:B+'assets/img/discovery-kit-800.webp',script:false}};
  ARCH.forEach(function(a){PRODUCTS[a.id]={name:a.name,meta:'100 ml · '+a.arch,img:B+'assets/img/'+a.id+'-640.webp',script:true};});

  /* ---------- product tiles ---------- */
  function tile(a,sizes,variant){
    var media = '<a class="shot pack" href="'+B+'fragrances/'+a.id+'.html" aria-label="'+esc(a.name)+', '+a.arch+'"><img src="'+B+'assets/img/bottles/'+a.id+'.webp" width="478" height="665" loading="lazy" decoding="async" alt="The '+esc(a.name)+' bottle, its name in gold on the glass."></a>';
    return '<article class="panel tile" data-type="fragrance">'+
      media+'<div class="tile-body"><div class="tile-top"><span class="label">'+a.n+'</span></div>'+
      '<div class="tile-name"><h3><a href="'+B+'fragrances/'+a.id+'.html" style="text-decoration:none">'+esc(a.name)+'</a></h3><span class="vol">100 ml</span></div>'+
      '<p class="arch-name label">'+a.arch+'</p>'+
      '<p class="story">'+a.story+'</p>'+
      '<button type="button" class="add" data-add="'+a.id+'">Add to bag</button></div></article>';
  }
  function kitTile(){
    return '<article class="panel tile span2 kit-card" data-type="kit">'+
      '<a class="shot pack" href="'+B+'discovery-kit.html" aria-label="Discovery Kit"><img src="'+B+'assets/img/bottles/discovery-kit.webp" width="835" height="764" loading="lazy" decoding="async" alt="The Discovery Kit: an open box holding six vials."></a>'+
      '<div class="tile-body"><div class="tile-top"><span class="label">I–VI</span></div>'+
      '<div class="tile-name"><h3><a href="'+B+'discovery-kit.html" style="text-decoration:none;font-family:var(--f-serif);font-weight:500">Discovery Kit</a></h3><span class="vol">6 × 7/10 ml</span></div>'+
      '<p class="arch-name label">All six archetypes</p>'+
      '<p class="story">Meet all six before you choose a full size.</p>'+
      '<button type="button" class="add" data-add="kit">Add to bag</button></div></article>';
  }
  /* ---------- shop: filter from the URL (?filter=fragrance|kit) ---------- */
  var wantFilter=new URLSearchParams(location.search).get('filter');
  $$('[data-tiles]').forEach(function(el){
    var ex=el.getAttribute('data-exclude'), sizes=el.getAttribute('data-sizes');
    var variant=el.getAttribute('data-variant');
    var html=ARCH.filter(function(a){return a.id!==ex;}).map(function(a){return tile(a,sizes,variant);}).join('');
    if(el.hasAttribute('data-with-kit')) html+=kitTile();
    el.innerHTML=html;
  });

  /* ---------- shop filters ---------- */
  var chips=$$('[data-filter]');
  chips.forEach(function(c){c.addEventListener('click',function(){
    var f=c.getAttribute('data-filter');
    chips.forEach(function(x){x.setAttribute('aria-pressed',x===c);});
    $$('.tile,.shop-card').forEach(function(t){t.hidden=!(f==='all'||t.getAttribute('data-type')===f);});
  });});
  if(wantFilter){var wc=$('[data-filter="'+wantFilter+'"]');if(wc)wc.click();}

  /* ---------- product image carousel: swipe on touch, arrows on desktop ---------- */
  $$('[data-carousel]').forEach(function(car){
    var track=$('[data-track]',car),slides=$$('.slide',track),dots=$$('[data-dots] button',car),cur=0;
    function go(i){i=Math.max(0,Math.min(slides.length-1,i));track.scrollTo({left:slides[i].offsetLeft,behavior:reduce?'auto':'smooth'});}
    function sync(){var i=Math.round(track.scrollLeft/Math.max(1,track.clientWidth));if(i===cur)return;cur=i;
      dots.forEach(function(d,k){if(k===i)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current');});
      $('[data-prev]',car).disabled=i===0;$('[data-next]',car).disabled=i===slides.length-1;}
    $('[data-prev]',car).disabled=true;
    $('[data-prev]',car).addEventListener('click',function(){go(cur-1);});
    $('[data-next]',car).addEventListener('click',function(){go(cur+1);});
    dots.forEach(function(d,k){d.addEventListener('click',function(){go(k);});});
    track.addEventListener('scroll',function(){window.requestAnimationFrame(sync);},{passive:true});
    track.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();e.stopPropagation();go(cur+1);}if(e.key==='ArrowLeft'){e.preventDefault();e.stopPropagation();go(cur-1);}});
  });

  /* ---------- header ---------- */
  var header=$('.site-header'), hero=$('.hero');
  if(hero){
    var onScroll=function(){header.classList.toggle('is-solid',window.scrollY>=hero.offsetHeight-90);};
    onScroll(); window.addEventListener('scroll',onScroll,{passive:true});
  }

  /* ---------- hero film ---------- */
  var film=$('[data-film]'), ft=$('[data-film-toggle]');
  var saveData=navigator.connection&&navigator.connection.saveData;
  if(film&&!reduce&&!saveData){
    if(window.matchMedia('(max-width: 900px)').matches&&film.dataset.srcSmall){film.innerHTML='<source src="'+film.dataset.srcSmall+'" type="video/mp4">';}
    film.preload='auto'; film.load();
    film.addEventListener('playing',function(){film.classList.add('is-playing');if(ft)ft.hidden=false;},{once:true});
    var pr=film.play(); if(pr&&pr.catch)pr.catch(function(){});
    if(ft)ft.addEventListener('click',function(){
      var paused=!film.paused; if(paused)film.pause(); else film.play();
      ft.setAttribute('aria-pressed',paused);
      $('[data-film-label]').textContent=paused?'Play film':'Pause film';
      $('[data-icon]',ft).setAttribute('d',paused?'M1 0l7 4-7 4z':'M1 0h2v8H1zM5 0h2v8H5z');
    });
  } else if(film){film.remove();}

  /* ---------- reveal ---------- */
  var els=$$('.reveal');
  if(reduce||!('IntersectionObserver' in window)){els.forEach(function(el){el.classList.add('in');});}
  else{
    var io=new IntersectionObserver(function(entries){entries.forEach(function(en){if(en.isIntersecting){var el=en.target;var sib=[].slice.call(el.parentNode.children).filter(function(x){return x.classList.contains('reveal');});el.style.transitionDelay=Math.min(sib.indexOf(el),4)*110+'ms';el.classList.add('in');io.unobserve(el);}});},{rootMargin:'0px 0px -6% 0px',threshold:.06});
    els.forEach(function(el){io.observe(el);});
    setTimeout(function(){els.forEach(function(el){el.classList.add('in');});},4000);
  }

  /* ---------- menu ---------- */
  var menu=$('#menu'), menuBtn=$('[data-open-menu]');
  var scrimEl=$('[data-scrim]');
  function setMenu(open){if(!menu)return;if(!open&&!menu.classList.contains('is-open'))return;menu.classList.toggle('is-open',open);menuBtn.setAttribute('aria-expanded',open);scrimEl.classList.toggle('is-open',open);document.body.style.overflow=open?'hidden':'';if(open)$('[data-close-menu]',menu).focus();}
  if(menuBtn)menuBtn.addEventListener('click',function(){setMenu(true);});
  if(scrimEl)scrimEl.addEventListener('click',function(){setMenu(false);});
  if(menu)menu.addEventListener('click',function(e){if(e.target.closest('[data-close-menu]'))setMenu(false);});

  /* ---------- toast ---------- */
  var toastEl=document.createElement('div'); toastEl.className='toast'; toastEl.setAttribute('role','status'); document.body.appendChild(toastEl);
  var tt; function toast(msg){toastEl.textContent=msg;toastEl.classList.add('is-on');clearTimeout(tt);tt=setTimeout(function(){toastEl.classList.remove('is-on');},2600);}

  /* ---------- bag (kept in this browser across pages) ---------- */
  var KEY='odirah-bag', cart={};
  try{cart=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){cart={};}
  Object.keys(cart).forEach(function(k){if(!PRODUCTS[k]||!(cart[k]>0))delete cart[k];});
  function save(){try{localStorage.setItem(KEY,JSON.stringify(cart));}catch(e){}}
  var bag=$('#bag'), scrim=$('[data-scrim]'), itemsEl=$('[data-items]'), lastFocus=null;
  function render(){
    var ids=Object.keys(cart), total=ids.reduce(function(s,k){return s+cart[k];},0);
    $$('[data-count]').forEach(function(c){c.textContent=total;});
    if(!itemsEl)return;
    itemsEl.innerHTML=ids.length?ids.map(function(id){var p=PRODUCTS[id];return '<div class="line-item"><img src="'+p.img+'" alt=""><div><div class="'+(p.script?'script':'label')+'">'+esc(p.name)+'</div><div class="qty"><button type="button" aria-label="Remove one '+esc(p.name)+'" data-dec="'+id+'">−</button><span>'+cart[id]+'</span><button type="button" aria-label="Add one '+esc(p.name)+'" data-inc="'+id+'">+</button></div><div style="font-size:.9rem;color:var(--brown)">'+p.meta+'</div></div><button type="button" class="remove" data-remove="'+id+'">Remove</button></div>';}).join(''):'<p class="empty">Your bag is empty. Begin with the archetype you recognise.</p>';
  }
  function setBag(open){if(!bag)return;bag.classList.toggle('is-open',open);scrim.classList.toggle('is-open',open);document.body.style.overflow=open?'hidden':'';if(open){lastFocus=document.activeElement;$('[data-close-bag]',bag).focus();}else if(lastFocus){lastFocus.focus();}}
  document.addEventListener('click',function(e){
    var t=e.target;
    var add=t.closest('[data-add]');
    if(add){var id=add.getAttribute('data-add');cart[id]=(cart[id]||0)+1;save();render();setMenu(false);setBag(true);return;}
    if(t.closest('[data-open-bag]')){e.preventDefault();setMenu(false);setBag(true);return;}
    if(t.closest('[data-close-bag]')||t===scrim){setBag(false);return;}
    var x;
    if((x=t.closest('[data-inc]'))){cart[x.getAttribute('data-inc')]++;save();render();return;}
    if((x=t.closest('[data-dec]'))){var k=x.getAttribute('data-dec');cart[k]--;if(cart[k]<=0)delete cart[k];save();render();return;}
    if((x=t.closest('[data-remove]'))){delete cart[x.getAttribute('data-remove')];save();render();return;}
    if(t.closest('[data-checkout]')){$('[data-checkout-msg]').textContent='In the live site this opens Shopify checkout.';return;}
    if((x=t.closest('[data-soon]'))){e.preventDefault();toast(x.getAttribute('data-soon'));return;}
    if((x=t.closest('[data-copy]'))){var v=x.getAttribute('data-copy');
      var done=function(){toast('Copied '+v);};
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(v).then(done,function(){toast(v);});}else{toast(v);}
    }
  });
  /* ---------- first-order offer: shown once per browser, a few seconds in ---------- */
  var offer=$('[data-offer-box]'),OKEY='odirah-offer';
  function seen(){try{return localStorage.getItem(OKEY);}catch(e){return '1';}}
  function setOffer(open){if(!offer)return;offer.classList.toggle('is-open',open);document.body.style.overflow=open?'hidden':'';
    if(open){$('input',offer).focus({preventScroll:true});}else{try{localStorage.setItem(OKEY,'1');}catch(e){}}}
  if(offer){
    if(!seen())setTimeout(function(){if(!document.querySelector('.bag.is-open,.menu.is-open'))setOffer(true);},6000);
    offer.addEventListener('click',function(e){if(e.target===offer||e.target.closest('[data-offer-close]'))setOffer(false);});
    $('[data-offer]',offer).addEventListener('submit',function(e){e.preventDefault();var v=$('input',offer).value.trim(),m=$('[data-offer-msg]',offer);
      if(!okEmail(v)){m.textContent='Please enter a valid email address.';return;}
      m.textContent='Welcome to the house. In the live site your 10% code arrives by email.';try{localStorage.setItem(OKEY,'1');}catch(e2){}
      setTimeout(function(){setOffer(false);},2600);});
  }
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){setBag(false);setMenu(false);if(offer&&offer.classList.contains('is-open'))setOffer(false);}});
  render();

  /* ---------- sticky add bar on product pages ---------- */
  var sticky=$('[data-sticky-buy]'), mainAdd=$('[data-main-add]');
  if(sticky&&mainAdd){
    var checkSticky=function(){sticky.classList.toggle('is-on',mainAdd.getBoundingClientRect().bottom<0);};
    checkSticky(); window.addEventListener('scroll',checkSticky,{passive:true});
  }

  /* ---------- forms (concept: nothing is sent) ---------- */
  $$('[data-news]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var v=$('input[type=email]',f).value.trim();var m=f.parentNode.querySelector('[data-news-msg]');m.textContent=okEmail(v)?'Thank you. The first letter will find you soon.':'Please enter a valid email address.';});});
  var cf=$('[data-contact]');
  if(cf)cf.addEventListener('submit',function(e){e.preventDefault();var m=$('[data-contact-msg]',cf);var em=$('#c-email',cf).value.trim(), msg=$('#c-message',cf).value.trim();
    if(!okEmail(em)){m.textContent='Please enter a valid email address so we can reply.';return;}
    if(!msg){m.textContent='Please write a short message.';return;}
    m.textContent='Thank you. In the live site this message goes to the house; this preview does not send it.';cf.reset();});
})();

/* ---------- manifesto written by a quill, scrubbed by scroll (desktop) ---------- */
(function(){
  var panel=document.querySelector('.manifesto-panel');
  if(!panel||!window.gsap||!window.ScrollTrigger)return;
  if(!window.matchMedia('(min-width: 861px) and (prefers-reduced-motion: no-preference)').matches)return;
  gsap.registerPlugin(ScrollTrigger);
  var lines=[].slice.call(panel.querySelectorAll('.ink-t'));
  if(!lines.length)return;
  panel.classList.add('ink-on');
  var base=document.documentElement.getAttribute('data-base')||'';
  var quill=document.createElement('img');quill.className='quill';quill.alt='';quill.src=base+'assets/illustrations/quill.png';panel.appendChild(quill);
  var lens=lines.map(function(l){return l.textContent.length;}),total=lens.reduce(function(a,b){return a+b;},0);
  function render(p){
    var chars=p*total,acc=0,active=null,frac=0;
    lines.forEach(function(l,k){
      var f=Math.max(0,Math.min(1,(chars-acc)/lens[k]));acc+=lens[k];
      l.style.clipPath='inset(-20% '+((1-f)*100).toFixed(2)+'% -20% 0)';
      if(f>0&&f<1){active=l;frac=f;}
    });
    if(active){
      var pr=panel.getBoundingClientRect(),r=active.getBoundingClientRect();
      var x=r.left-pr.left+r.width*frac, y=r.top-pr.top+r.height*.78;
      var wob=Math.sin(chars*1.7)*3;
      gsap.set(quill,{x:x,y:y-quill.offsetHeight+wob,rotation:Math.sin(chars*.9)*4});
      quill.classList.add('is-on');
    } else quill.classList.remove('is-on');
  }
  var st=ScrollTrigger.create({
    trigger:panel,start:function(){return 'top top+='+document.querySelector('.site-header').offsetHeight;},
    end:function(){return '+='+Math.round(window.innerHeight*2.6);},
    pin:true,pinSpacing:true,scrub:.4,
    onUpdate:function(self){render(self.progress);},
    onRefresh:function(self){window.__inkZone={start:self.start,end:self.end};render(self.progress);}
  });
  window.__inkZone={start:st.start,end:st.end};
  render(0);
  window.addEventListener('load',function(){ScrollTrigger.refresh();});
})();

/* ---------- section-to-section scrolling (GSAP ScrollTo), desktop only ----------
   One wheel / trackpad gesture, arrow key or Page Up/Down moves exactly one section.
   Inside the manifesto the page scrolls normally so the quill can write. */
(function(){
  if(!window.gsap||!window.ScrollToPlugin)return;
  if(!window.matchMedia('(min-width: 861px) and (prefers-reduced-motion: no-preference)').matches)return;
  gsap.registerPlugin(ScrollToPlugin);
  var points=[],busy=false,lastEnd=0;
  function headerH(){var h=document.querySelector('.site-header');return h?h.offsetHeight:0;}
  function docTop(el){return el.getBoundingClientRect().top+window.scrollY;}
  function maxScroll(){return document.documentElement.scrollHeight-window.innerHeight;}
  function zone(){return window.__inkZone||null;}
  function build(){
    var hh=headerH(),vh=window.innerHeight,avail=vh-hh,max=maxScroll(),set={},z=zone();
    var add=function(y){y=Math.round(Math.max(0,Math.min(max,y)));if(z&&y>z.start+2&&y<z.end-2)return;set[y]=1;};
    [].slice.call(document.querySelectorAll('main > section, main > .hero, footer.footer')).forEach(function(el){
      var top=docTop(el),h=el.offsetHeight;
      add(el.classList.contains('hero')?0:top-hh);
      if(el.querySelector('.ink-on')){if(z){add(z.start);add(z.end);}return;}
      if(h>avail+8){
        var rows={};[].slice.call(el.querySelectorAll('.tile,.shop-card:not([hidden])')).forEach(function(t){rows[Math.round(docTop(t))]=1;});
        var ys=Object.keys(rows).map(Number);
        if(ys.length>1){ys.forEach(function(y){add(y-hh);});}
        else{for(var y=top-hh+avail;y<top+h-vh;y+=avail)add(y);add(top+h-vh);}
      }
    });
    add(max);
    points=Object.keys(set).map(Number).sort(function(a,b){return a-b;});
  }
  function go(dir){
    if(busy||Date.now()-lastEnd<380)return;
    build();
    var y=window.scrollY,target=null;
    if(dir>0){for(var i=0;i<points.length;i++){if(points[i]>y+4){target=points[i];break;}}}
    else{for(var j=points.length-1;j>=0;j--){if(points[j]<y-4){target=points[j];break;}}}
    if(target===null)return;
    busy=true;
    gsap.to(window,{scrollTo:{y:target,autoKill:false},duration:.9,ease:'power3.inOut',onComplete:function(){busy=false;lastEnd=Date.now();}});
  }
  function inZone(dir){
    var z=zone(),y=window.scrollY;if(!z)return false;
    return dir>0?(y>=z.start-2&&y<z.end-2):(y>z.start+2&&y<=z.end+2);
  }
  window.addEventListener('wheel',function(e){
    if(e.ctrlKey)return;
    if(e.target.closest&&e.target.closest('.bag,.menu,.offer'))return;
    var dir=e.deltaY>0?1:-1;
    if(Math.abs(e.deltaY)<2)return;
    if(!busy&&inZone(dir))return;
    e.preventDefault();go(dir);
  },{passive:false});
  window.addEventListener('keydown',function(e){
    if(e.target.closest('input,textarea,select,[contenteditable]'))return;
    if(document.querySelector('.bag.is-open,.menu.is-open,.offer.is-open'))return;
    var k=e.key,dir=0;
    if(k==='ArrowDown'||k==='PageDown'||(k===' '&&!e.shiftKey))dir=1;
    else if(k==='ArrowUp'||k==='PageUp'||(k===' '&&e.shiftKey))dir=-1;
    if(!dir||inZone(dir))return;
    e.preventDefault();go(dir);
  });
  window.addEventListener('resize',build);window.addEventListener('load',build);build();
})();
