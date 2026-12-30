{
  const panel=document.querySelector('dialog'), image=panel.querySelector('img');
  if(typeof panel.showModal==='function'){
    document.querySelectorAll('.row a').forEach(link=>{
      link.addEventListener('click',event=>{
        if(event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
        event.preventDefault();
        image.alt=link.querySelector('img').alt;
        image.src=link.href;
        image.classList.remove('full');
        panel.showModal();
        panel.scrollTo(0,0);
      });
    });
    image.onclick=event=>{
      const point=event.clientX/innerWidth;
      image.style.setProperty('--w',Math.max(image.naturalWidth,innerWidth*1.5)+'px');
      image.classList.toggle('full');
      panel.scrollTo((panel.scrollWidth-innerWidth)*point,Math.max(0,(panel.scrollHeight-innerHeight)/2));
    };
    panel.querySelector('button').onclick=()=>panel.close();
  }
}
