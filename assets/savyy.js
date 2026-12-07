/* Shared behaviour for the design options (design-a/b/c.html):
   hero reel (pause/play, reduced motion, reliable loop), header on scroll, reveals, mobile menu, brief form. */
{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* header turns solid after a little scroll */
const top_=$('#top');
if(top_){const f=()=>top_.classList.toggle('solid',scrollY>40);addEventListener('scroll',f,{passive:true});f()}

/* mobile menu */
const mb=$('#menuBtn'),menu=$('#menu');
if(mb&&menu){
  const setMenu=o=>{menu.hidden=!o;mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu';document.body.classList.toggle('open',o)};
  mb.onclick=()=>setMenu(menu.hidden);
  $$('a',menu).forEach(a=>a.onclick=()=>setMenu(false));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!menu.hidden){setMenu(false);mb.focus()}});
}

/* reveal on scroll */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px'});
$$('.rv').forEach((el,i)=>{el.style.transitionDelay=(i%4)*90+'ms';io.observe(el)});

/* hero reel */
const reel=$('#reel'),rb=$('#reelBtn');
if(reel){
  const icons={pause:'<path d="M3 2h3.5v12H3zM9.5 2H13v12H9.5z"/>',play:'<path d="M4 2l10 6-10 6z"/>'};
  const setReel=play=>{if(play){const p=reel.play();if(p)p.catch(()=>{})}else reel.pause();
    if(rb){rb.setAttribute('aria-label',play?'Pause background video':'Play background video');const s=$('svg',rb);if(s)s.innerHTML=play?icons.pause:icons.play}};
  if(rb)rb.onclick=()=>setReel(reel.paused);
  if(still)setReel(false);else{reel.muted=true;const p=reel.play();if(p)p.catch(()=>setReel(false))}
  reel.addEventListener('ended',()=>{reel.currentTime=0;const p=reel.play();if(p)p.catch(()=>{})});
  const pick=[...reel.querySelectorAll('source')].find(x=>reel.canPlayType(x.type));
  if(pick&&location.protocol!=='file:'&&window.fetch&&window.URL)fetch(pick.getAttribute('src')).then(r=>r.ok?r.blob():Promise.reject()).then(b=>{
    const t=reel.currentTime,was=!reel.paused;reel.src=URL.createObjectURL(b);
    reel.addEventListener('loadedmetadata',()=>{try{reel.currentTime=t}catch(e){}if(was){const p=reel.play();if(p)p.catch(()=>{})}},{once:true});
  }).catch(()=>{});
}

/* service links tick the matching need in the form */
document.addEventListener('click',e=>{const a=e.target.closest('[data-pick]');if(!a)return;const c=$$('#needs input').find(i=>i.value===a.dataset.pick);if(c)c.checked=true});

/* brief form: opens the visitor's email app with the brief filled in */
const form=$('#brief'),done=$('#done');let text='';
if(form&&done){
  form.addEventListener('submit',e=>{
    e.preventDefault();
    const v=id=>$('#'+id).value.trim(),err=(id,m)=>{$('#e-'+id).textContent=m;return !m};
    const needs=$$('input[name=need]:checked').map(i=>i.value);
    const ok=[err('name',v('f-name')?'':'Please add your name.'),
      err('email',/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('f-email'))?'':'Please add an email we can reply to.'),
      err('need',needs.length?'':'Pick at least one.')].every(Boolean);
    if(!ok){const f=$('.err:not(:empty)');if(f)f.closest('.f,fieldset').querySelector('input').focus();return}
    const b=$('input[name=budget]:checked');
    text=`Name: ${v('f-name')}\nEmail: ${v('f-email')}\nBrand: ${v('f-brand')||'-'}\nNeeds: ${needs.join(', ')}\nBudget: ${b?b.value:'-'}\n\n${v('f-msg')}`;
    location.href='mailto:hello.savyy@gmail.com?subject='+encodeURIComponent('New brief from '+v('f-name'))+'&body='+encodeURIComponent(text);
    form.hidden=true;done.hidden=false;$('h4',done).focus();
  });
  $('#copy').onclick=async e=>{try{await navigator.clipboard.writeText(text);e.target.textContent='Copied'}catch{e.target.textContent='Copy failed'}};
  $('#again').onclick=()=>{done.hidden=true;form.hidden=false;$('#f-name').focus()};
}
}
