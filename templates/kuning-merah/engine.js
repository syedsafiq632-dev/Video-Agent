// Enjin bersama: latar (sinar + zarah), helper animasi, window.__seek / __dur.
(function(){
  const st=document.getElementById('stage');
  const bg=document.createElement('div');bg.innerHTML='<div id="rays"></div><div id="parts"></div>';
  st.prepend(...bg.childNodes);
  const vig=document.createElement('div');vig.id='vig';st.appendChild(vig);
  let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
  const P=[],pc=document.getElementById('parts');
  for(let i=0;i<34;i++){const d=document.createElement('div');d.className='p';const s=3+rnd()*8;
    d.style.width=d.style.height=s+'px';pc.appendChild(d);
    P.push({d,x:rnd()*1080,y:rnd()*1920,v:15+rnd()*35,ph:rnd()*6.28,a:.3+rnd()*.6});}
  window.drawBg=t=>{
    P.forEach(p=>{const y=((p.y-p.v*t)%1920+1920)%1920,x=p.x+Math.sin(t*.7+p.ph)*25;
      p.d.style.transform=`translate(${x}px,${y}px)`;p.d.style.opacity=p.a*(.55+.45*Math.sin(t*2.2+p.ph));});
    document.getElementById('rays').style.transform=`rotate(${t*4}deg)`;
  };
  window.tl=gsap.timeline({paused:true,onUpdate:()=>drawBg(tl.time())});
  window.show=(id,at,dur,last)=>{tl.to(id,{opacity:1,duration:.25},at);if(!last)tl.to(id,{opacity:0,duration:.25},at+dur-.25);};
  window.POP={scale:.3,opacity:0,duration:.5,ease:'back.out(2.2)'};
  window.UP={y:70,opacity:0,duration:.45,ease:'power3.out'};
  window.SLAM={scale:2.2,opacity:0,duration:.4,ease:'power4.out'};
  window.LEFT={x:-200,opacity:0,duration:.45,ease:'power3.out'};
  window.RIGHT={x:200,opacity:0,duration:.45,ease:'power3.out'};
  window.strike=(sel,at)=>tl.to(sel+' i',{scaleX:1,duration:.3,ease:'power2.out'},at);
  window.pulse=(sel,at,n=3)=>tl.to(sel,{scale:1.07,yoyo:true,repeat:n,duration:.3,ease:'sine.inOut'},at);
  window.finish=D=>{tl.set({},{},D);
    window.__seek=t=>{tl.seek(t,false);drawBg(t);};window.__dur=D;window.__seek(0);
    if(!navigator.webdriver)tl.play();};
})();
