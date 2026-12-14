const els=[...document.querySelectorAll('.anim')];
const st=document.getElementById('stage'),sub=document.getElementById('sub'),tit=document.querySelector('.titel');
const ease=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
window.setT=function(t){
  for(const e of els){const s=+e.dataset.t+0.1,p=ease((t-s)/0.7);
    const isCover=e.classList.contains('cover');
    e.style.opacity=p;e.style.transform=isCover?`scale(${0.92+0.08*p})`:`translateY(${(1-p)*26}px)`;
    const k=+e.dataset.k,b=D.beats[k];
    if(e.classList.contains('card')||e.classList.contains('row')||e.classList.contains('tr')){
      const act=t>=b.t&&t<b.e+0.45; e.classList.toggle('on-beat',act&&p>0.9);}
  }
  if(tit){const p=ease(t/0.8);tit.style.opacity=p;tit.style.transform=`translateX(${(1-p)*-30}px)`;}
  let txt='';for(const s of D.subs){if(t>=s.a&&t<s.e+0.25){txt=s.text;}}
  if(sub.textContent!==txt)sub.textContent=txt;
  const fi=Math.min(1,t/0.4),fo=Math.min(1,(D.len-t)/0.5);st.style.opacity=Math.max(0,Math.min(fi,fo));
};
setT(0);
