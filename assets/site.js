
(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],still=matchMedia('(prefers-reduced-motion: reduce)').matches;
// headlines rise word by word
$$('[data-split]').forEach(h=>{let i=0;const wrap=node=>{[...node.childNodes].forEach(n=>{if(n.nodeType===3){const f=document.createDocumentFragment();n.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(' ');return}const w=document.createElement('span'),x=document.createElement('span');w.className='w';x.textContent=t;x.style.setProperty('--i',i++);w.append(x);f.append(w)});n.replaceWith(f)}else if(n.nodeType===1)wrap(n)})};wrap(h);h.classList.add('sp')});
// reading progress and the current section
const top=$('.top'),links=$$('.top nav a');
const prog=()=>top.style.setProperty('--p',Math.min(1,scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight)));
addEventListener('scroll',prog,{passive:true});prog();
const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.dataset.k===e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});
$$('[data-spy]').forEach(s=>spy.observe(s));
// things arrive once, quietly
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px',threshold:.06});
const late=$$('.rv,.chart,.draw,[data-split],.ph');late.forEach(x=>io.observe(x));
setTimeout(()=>late.forEach(x=>{const r=x.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)x.classList.add('in')}),3500);
addEventListener('scroll',()=>{if(scrollY+innerHeight>=document.documentElement.scrollHeight-6)late.forEach(x=>{if(x.offsetParent)x.classList.add('in')})},{passive:true});
// the pictures on the first screen
(()=>{if(!$('.reel'))return;const fr=$$('.fr'),tk=$$('.ticks i'),cap=$('#rcap'),cnt=$('#rcnt'),pb=$('#rpause');let i=0,paused=still,t;
const pad=n=>String(n).padStart(2,'0');
const show=n=>{i=(n+fr.length)%fr.length;fr.forEach((f,k)=>f.classList.toggle('on',k===i));tk.forEach((x,k)=>x.classList.toggle('on',k===i));cap.textContent=fr[i].dataset.cap;cnt.textContent=pad(i+1)+' / '+pad(fr.length)};
const run=()=>{clearInterval(t);if(!paused)t=setInterval(()=>{if(!document.hidden)show(i+1)},6500)};
const mark=()=>{pb.setAttribute('aria-pressed',paused);pb.setAttribute('aria-label',paused?'Play the pictures':'Pause the pictures');pb.classList.toggle('off',paused);pb.parentNode.classList.toggle('off',paused)};
pb.onclick=()=>{paused=!paused;mark();run()};$('#rprev').onclick=()=>{show(i-1);run()};$('#rnext').onclick=()=>{show(i+1);run()};mark();run()})();
// sliders: arrows, a counter, and plain sideways scrolling
$$('[data-film]').forEach(box=>{const film=$('.film',box),items=[...film.children],cnt=$('.cnt',box),pad=n=>String(n).padStart(2,'0'),sel=box.hasAttribute('data-select');let cur=0;
const step=()=>items.length>1?items[1].offsetLeft-items[0].offsetLeft:film.clientWidth;
const say=n=>{if(cnt)cnt.textContent=pad(n+1)+' / '+pad(items.length);if(sel)box.style.setProperty('--fp',n/Math.max(1,items.length-1))};
const pick=(n,move)=>{cur=Math.max(0,Math.min(items.length-1,n));say(cur);
 if(sel){items.forEach((b,k)=>{b.setAttribute('aria-selected',k===cur);b.tabIndex=k===cur?0:-1});$$('.st',box).forEach((a,k)=>a.classList.toggle('on',k===cur))}
 if(move){const b=items[cur],l=b.offsetLeft-items[0].offsetLeft;if(l<film.scrollLeft||l+b.offsetWidth>film.scrollLeft+film.clientWidth||!sel)film.scrollTo({left:l,behavior:still?'auto':'smooth'})}};
$('[data-prev]',box).onclick=()=>pick(cur-1,true);$('[data-next]',box).onclick=()=>pick(cur+1,true);
if(sel){items.forEach((b,k)=>{b.onclick=()=>pick(k,true);b.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();pick(cur+(e.key==='ArrowRight'?1:-1),true);items[cur].focus()}}})}
else{let raf;film.addEventListener('scroll',()=>{cancelAnimationFrame(raf);raf=requestAnimationFrame(()=>{const end=film.scrollLeft+film.clientWidth>=film.scrollWidth-4;cur=end?items.length-1:Math.round(film.scrollLeft/step());box.style.setProperty('--fp',film.scrollLeft/Math.max(1,film.scrollWidth-film.clientWidth));say(cur)})},{passive:true})}
say(0)});
// the fields of work
$$('.tabs').forEach(list=>{const tabs=$$('[role=tab]',list);const go=n=>{tabs.forEach((t,k)=>{const on=k===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById(t.getAttribute('aria-controls')).classList.toggle('on',on)})};
tabs.forEach((t,k)=>{t.onclick=()=>go(k);t.onkeydown=e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const n=(k+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length;go(n);tabs[n].focus()}}})});
// the library filter
const chips=$$('.chip');chips.forEach(c=>c.onclick=()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));$$('#lib>*').forEach(r=>r.hidden=c.dataset.k!=='all'&&r.dataset.k!==c.dataset.k)});
// copy the short bio
const cb=$('#copybio');if(cb)cb.onclick=async()=>{try{await navigator.clipboard.writeText($('#biotext').textContent.trim());cb.firstChild.textContent='Copied'}catch(e){cb.firstChild.textContent='Select the text and copy'}setTimeout(()=>cb.firstChild.textContent='Copy bio',2600)};
// menu on small screens
const menu=$('#menu');$('.mb').onclick=()=>menu.showModal();$$('#menu a,#menu [data-close]').forEach(a=>a.addEventListener('click',()=>menu.close()));
// writing to Samina. The address is not in this page: a small mail service on her own Google account receives the message and sends it on.
const EP="https://script.google.com/macros/s/AKfycby_uCVBkaeW1DfKFkYtk1KwP7yWU-4i0KBJNoN_9T7ebulLRxBm3lzR6V0DtS7qGy0X/exec",FAIL="I could not confirm that your message was delivered. It is still here. Please try again in a minute.",
ERR={invalid:"Please check your name, your email address and your message.",limited:"There are too many messages at the moment. Please try again later.",busy:"Your message may still be on its way. Please wait a minute before trying again.",unavailable:"Email is not available right now. Please try again later."};
let last={k:'',id:''};
const rid=()=>Array.from(crypto.getRandomValues(new Uint8Array(16)),b=>b.toString(16).padStart(2,'0')).join('');
async function deliver(d){const k=JSON.stringify(d);if(last.k!==k)last={k,id:rid()};const body=Object.assign({},d,{id:last.id}),c=new AbortController(),t=setTimeout(()=>c.abort(),22000);
 try{const r=await fetch(EP,{method:'POST',credentials:'omit',referrerPolicy:'no-referrer',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(body),signal:c.signal});
  if(!r.ok)throw 0;const j=await r.json();if(j.status==='sent'&&j.id===body.id){last={k:'',id:''};return''}return ERR[j.status]||FAIL}catch(e){return FAIL}finally{clearTimeout(t)}}
const mailish=v=>/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(v);
const dlg=$('#enq'),form=$('#enqf'),ok=$('#ok'),er=$('#er'),sb=$('#es'),f={n:$('#en'),e:$('#ee'),o:$('#eo'),t:$('#et'),w:$('#ew')};
const SUBJ={Speaking:'Speaking enquiry',Media:'Media enquiry',Partnership:'Partnership enquiry',Other:'Message'},TOPIC={Speaking:'speaking',Media:'speaking',Partnership:'collaboration',Other:'general'},
HINT={Speaking:'For keynotes, panels and interviews, send the date, the topic and the audience.',Media:'Tell me your publication or programme, the subject and your deadline.',
Partnership:'Working on a public policy question? Tell me what you have tried, and what you are still trying to understand.',Other:'A question, a story from your work, or a different view on something I have written. I would like to hear it.'};
const topic=()=>($('input[name=topic]:checked',form)||{}).value||'Other';
const hint=()=>$('#eh').textContent=HINT[topic()];
$$('input[name=topic]',form).forEach(r=>r.onchange=hint);
const fresh=()=>{form.hidden=false;ok.hidden=true;er.hidden=true;$('#eh').hidden=false;sb.disabled=false;sb.firstChild.textContent='Send message'};
$$('[data-enq]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();if(menu.open)menu.close();const v=b.dataset.enq,r=v&&$('input[name=topic][value="'+v+'"]',form);if(r)r.checked=true;if(!ok.hidden)fresh();hint();dlg.showModal();f.n.focus()}));
$$('#enq [data-close]').forEach(b=>b.onclick=()=>dlg.close());
dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
const fail=(m,el)=>{er.textContent=m;er.hidden=false;if(el){el.setAttribute('aria-invalid','true');el.focus()}};
form.addEventListener('input',e=>{e.target.removeAttribute('aria-invalid');er.hidden=true});
form.addEventListener('submit',async e=>{e.preventDefault();if(sb.disabled)return;const n=f.n.value.trim(),m=f.e.value.trim(),o=f.o.value.trim(),t=f.t.value.trim();
 if(!n)return fail('Enter your name.',f.n);if(!mailish(m))return fail('That does not look like an email address.',f.e);if(!t)return fail('Write your message.',f.t);
 const subject=('[saminabano.com] '+SUBJ[topic()]+' from '+n).slice(0,120);
 sb.disabled=true;sb.firstChild.textContent='Sending';er.hidden=true;
 const bad=await deliver({name:n,email:m,subject,message:(o?'Organisation: '+o+'\n\n':'')+t,website:f.w.value,topic:TOPIC[topic()]});
 sb.disabled=false;sb.firstChild.textContent='Send message';
 if(bad)return fail(bad);
 form.reset();form.hidden=true;$('#eh').hidden=true;ok.hidden=false;$('#oks').textContent='Sent with the subject line: '+subject;$('#okh').focus()});
// follow my work: her address stays hidden here too
const fol=$('#fol');if(fol)fol.addEventListener('submit',async e=>{e.preventDefault();const i=$('#fe'),s=$('#fs'),b=$('button',fol),m=i.value.trim();s.hidden=false;
 if(!mailish(m)){s.textContent='That does not look like an email address.';i.focus();return}
 b.disabled=true;s.textContent='Sending';
 const bad=await deliver({name:'A reader',email:m,subject:'[saminabano.com] Follow my work',message:'Please add me to your list. I would like to hear when you publish something new.',website:'',topic:'general'});
 b.disabled=false;s.textContent=bad||'Thank you. I will write to you when I publish something new.';if(!bad)fol.reset()});
// the figures count up once
const cu=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;cu.unobserve(en.target);$$('[data-val]',en.target).forEach((el,k)=>{const v=+el.dataset.val,d=+el.dataset.dec||0,f=x=>x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
 if(still){el.textContent=f(v);return}const t0=performance.now()+k*150,T=1500;el.textContent=f(0);const step=t=>{const q=Math.min(1,Math.max(0,(t-t0)/T));el.textContent=f(v*(1-Math.pow(1-q,3)));if(q<1)requestAnimationFrame(step);else el.textContent=f(v)};requestAnimationFrame(step)})}),{threshold:.3});
$$('.nums').forEach(n=>cu.observe(n));
// the statement lights up as it is read
const lit=$('.lit');if(lit){const ws=$$('.lw',lit),upd=()=>{const r=lit.getBoundingClientRect(),vh=innerHeight,q=Math.min(1,Math.max(0,(vh*.92-r.top)/(r.height+vh*.42))),n=Math.round(q*ws.length*1.1);ws.forEach((w,k)=>w.classList.toggle('on',k<n))};
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);upd()}
// Chatur: a conversation to try. An illustration, in English or Hindi. Nothing leaves the page.
(()=>{const box=$('#demo');if(!box)return;const chat=$('#dchat'),rep=$('#drep'),T={
en:{b:['Hello. What would you like to do?','Send me a photo of your ID card. I will fill in your profile.','Your profile is ready. Which trade, and which district?','I found openings that match. Shall I apply for you?','Applied. Ask me any time to see your applications.'],
u:['Find an apprenticeship','Photo sent','Electrician, Latur district','Yes, apply','Start again']},
hi:{b:['नमस्ते! आप क्या करना चाहेंगे?','अपने पहचान पत्र की फ़ोटो भेजिए। उसी से आपकी प्रोफ़ाइल भर जाएगी।','आपकी प्रोफ़ाइल तैयार है। किस काम में और किस ज़िले में रुचि है?','आपसे मेल खाती जगहें मिली हैं। क्या आपकी ओर से आवेदन कर दूँ?','आवेदन हो गया। अपने आवेदन देखने के लिए कभी भी पूछिए।'],
u:['अप्रेंटिसशिप ढूँढनी है','फ़ोटो भेज दी','इलेक्ट्रीशियन, लातूर ज़िला','हाँ, आवेदन कर दीजिए','फिर से शुरू करें']}};
let step=0,lang='en',timer;
const bub=(t,me)=>{const p=document.createElement('p');p.className=me?'u':'c';p.textContent=t;chat.append(p);chat.scrollTop=chat.scrollHeight};
const bot=()=>{rep.replaceChildren();const d=document.createElement('p');d.className='c typing';d.innerHTML='<i></i><i></i><i></i>';chat.append(d);chat.scrollTop=chat.scrollHeight;
 timer=setTimeout(()=>{d.remove();bub(T[lang].b[step]);const b=document.createElement('button');b.type='button';b.className='chip2';b.textContent=T[lang].u[step];
  b.onclick=()=>{if(step===T[lang].b.length-1)return start();bub(T[lang].u[step],true);step++;bot()};rep.append(b)},still?0:800)};
const start=()=>{clearTimeout(timer);step=0;chat.replaceChildren();chat.lang=rep.lang=lang;bot()};
$$('[data-lang]',box).forEach(b=>b.onclick=()=>{lang=b.dataset.lang;$$('[data-lang]',box).forEach(x=>x.setAttribute('aria-pressed',x===b));start()});
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting){o.disconnect();start()}},{threshold:.3}).observe(box)})();
// the paintings: a wall of frames, and one painting at a time when a frame is opened
(()=>{const g=$('#gal');if(!g)return;const items=$$('.pt',g),v=$('#view'),img=$('#vimg'),cnt=$('#vcnt'),pad=n=>String(n).padStart(2,'0');let k=0;
const show=n=>{k=(n+items.length)%items.length;const t=$('img',items[k]);img.src=t.src;img.alt=t.alt;cnt.textContent=pad(k+1)+' / '+pad(items.length);$('#vmed').textContent=items[k].dataset.m};
items.forEach((b,i)=>b.onclick=()=>{show(i);v.showModal()});
$('#vprev').onclick=()=>show(k-1);$('#vnext').onclick=()=>show(k+1);$('#vx').onclick=()=>v.close();
v.addEventListener('click',e=>{if(e.target===v||e.target.classList.contains('vw'))v.close()});
v.addEventListener('keydown',e=>{if(e.key==='ArrowRight')show(k+1);if(e.key==='ArrowLeft')show(k-1)});
let x0=null;v.addEventListener('touchstart',e=>{x0=e.touches[0].clientX},{passive:true});v.addEventListener('touchend',e=>{if(x0===null)return;const dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)show(k+(dx<0?1:-1))},{passive:true});
const more=$('#galmore');if(more)more.onclick=()=>{$$('.pt[hidden]',g).forEach(b=>b.hidden=false);more.parentNode.hidden=true}})();
})();
