// The Slides view. Data: slides.js (styles) and talks.js (slide types, plans, prompts, sources). Called by index.html with its helpers.
function slidesView({$,esc,copy,DL}){
const RAW="https://github.com/BZBarrett/grind-graphics/raw/main/",by=Object.fromEntries(SLIDES.map(s=>[s.id,s])),TALK=Object.fromEntries(PLANS.map(p=>[p[0],p[1]]));
const hl=t=>esc(t).replace(/\[[^\]]+\]/g,'<span class="slot">$&</span>').replace(/^(STYLE|Feel|Color|Type|Layout|Figures|Avoid|How to work|Rules)(:|$)/gm,"<b>$1$2</b>");
const spec=s=>"STYLE: "+s.n+"\n"+Object.entries(s.w).map(([k,v])=>k+": "+v).join("\n");
let cur="evidence",n=1,mode=0,talk="",show=1;
const TOP=["Make slides from the material I attached, in the style below. Each slide has one message, written as a full-sentence title, and a chart, map, figure or diagram that proves it. At most 40 words on a slide.\nUse only facts and numbers from my material. If something is missing, say so and leave a marked gap.\nGive me an editable 16:9 PowerPoint file with real text and native charts, and put what I will say in the speaker notes.\n\n",
"Restyle the deck I attached in the style below. Keep every fact, number, figure, note and the order of the slides. Change only colors, type, spacing and layout. Set colors and fonts in the slide master and keep text, tables and charts editable.\nList the slides that have too much text, but do not cut anything without asking.\n\n",""];
const prompt=s=>TOP[mode]+spec(s);
const kind=k=>KINDS[k-1];
// One file per slide on the website. With SLIDE_SHEETS (the artifact copy) the same pictures come from a few large sheets: cells have a 4 px border, so neighbors never show.
const cell=(u,cols,rows,i,w,h)=>{const W=cols*(w+8),H=rows*(h+8),x=(i%cols*(w+8)+4)/(W-w)*100,y=(Math.floor(i/cols)*(h+8)+4)/(H-h)*100;return{src:"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='960' height='540'/%3E",style:`background:url(${u}) ${x}% ${y}%/${W/w*100}% ${H/h*100}%`}};
const file=(id,k,all)=>!window.SLIDE_SHEETS?{src:`img/sl-${id}-${k}.webp`,style:""}:all?cell(`img/slk-${k}.webp`,6,4,SLIDES.findIndex(s=>s.id===id),480,270):cell(`img/sls-${id}.webp`,4,4,k-1,960,540);
const src=(id,k,all)=>{const f=file(id,k,all);return f.src+(f.style?`" style="${f.style}`:"")};
// viewer
function slide(k,focus){n=(k-1+KINDS.length)%KINDS.length+1;const s=by[cur];{const f=file(cur,n);$("sbig").src=f.src;$("sbig").style.cssText=f.style}$("sbig").alt=`${s.n} style, slide ${n}: ${kind(n)[1]}`;$("scap").textContent=`${n} of ${KINDS.length}: ${kind(n)[1]}`;
 [...$("sth").children].forEach((b,i)=>b.setAttribute("aria-pressed",i+1===n));const b=$("sth").children[n-1];if(b&&focus!==0)$("sth").scrollTo({left:b.offsetLeft-$("sth").clientWidth/2+b.clientWidth/2,behavior:matchMedia("(prefers-reduced-motion:reduce)").matches?"auto":"smooth"})}
function pick(id){cur=id;const s=by[id];$("sname").textContent=s.n;$("suse").textContent=s.u;$("sfit").textContent="Good for: "+s.k.map(t=>TALK[t].toLowerCase()).join(", ")+".";
 $("ssw").innerHTML=["Page","Text","Panel","Accent","Second"].map((l,i)=>`<li><i style="background:#${s.c[i]}"></i><span>${l}<br><code>#${s.c[i]}</code></span></li>`).join("");
 $("sfont").innerHTML=s.f[0]===s.f[1]?`<b>Font:</b> ${s.f[0]}`:`<b>Fonts:</b> ${s.f[0]} for titles, ${s.f[1]} for text`;$("swatch").innerHTML="<b>Watch:</b> "+esc(s.t);
 $("sth").innerHTML=KINDS.map((k,i)=>`<button data-n="${i+1}" aria-label="Slide ${i+1}: ${k[1]}" aria-pressed="false"><img src="${src(id,i+1)}" alt="" width="960" height="540" loading="lazy"></button>`).join("");
 $("szip").href=`downloads/slides-${id}.zip`;$("szip").download=`slides-${id}.zip`;$("sppt").href=`skills/slides-${id}/assets/demo.pptx`;$("sppt").download=`${id}-demo.pptx`;$("sread").href=`https://github.com/BZBarrett/grind-graphics/blob/main/skills/slides-${id}/SKILL.md`;$("smsg").textContent="";
 document.querySelectorAll("#schips button,#sgal button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.i===id));$("sprompt").innerHTML=hl(prompt(s));if($("bs").value!==id){$("bs").value=id}build();kinds();slide(n,0)}
const list=()=>SLIDES.filter(s=>!talk||s.k.includes(talk));
function styles(){const l=list();$("schips").innerHTML=l.map(s=>`<button data-i="${s.id}" aria-pressed="${s.id===cur}">${s.n}</button>`).join("");
 $("sgal").innerHTML=l.map(s=>`<button data-i="${s.id}" aria-pressed="${s.id===cur}"><img src="${src(s.id,show,1)}" alt="" width="960" height="540" loading="lazy"><b>${s.n}</b><span>${esc(s.w.Feel)}</span></button>`).join("");$("scount").textContent=talk?`${l.length} of ${SLIDES.length} styles suit this kind of talk.`:`All ${SLIDES.length} styles.`}
$("stalk").innerHTML='<option value="">Any talk</option>'+PLANS.map(p=>`<option value="${p[0]}">${p[1]}</option>`).join("");
$("stalk").onchange=()=>{talk=$("stalk").value;styles();if(!list().some(s=>s.id===cur))pick(list()[0].id)};
$("schips").onclick=e=>{const b=e.target.closest("button");if(b)pick(b.dataset.i)};
$("sgal").onclick=e=>{const b=e.target.closest("button");if(b){n=show;pick(b.dataset.i);$("styles").scrollIntoView()}};
$("sth").onclick=e=>{const b=e.target.closest("button");if(b)slide(+b.dataset.n)};$("sprev").onclick=()=>slide(n-1);$("snext").onclick=()=>slide(n+1);
$("sview").onkeydown=e=>{const d={ArrowLeft:-1,ArrowRight:1}[e.key];if(d&&!/^(SELECT|INPUT|TEXTAREA)$/.test(e.target.tagName)){e.preventDefault();slide(n+d)}};
let tx=null;$("sbig").addEventListener("touchstart",e=>tx=e.touches[0].clientX,{passive:true});$("sbig").addEventListener("touchend",e=>{const d=e.changedTouches[0].clientX-tx;if(tx!==null&&Math.abs(d)>40)slide(n+(d<0?1:-1));tx=null},{passive:true});
$("sshow").innerHTML=[1,2,4,6,7,9,10,15].map(k=>`<option value="${k}">${kind(k)[1]}</option>`).join("");$("sshow").onchange=()=>{show=+$("sshow").value;styles()};
[0,1,2].forEach(i=>$("sm"+i).onclick=()=>{mode=i;[0,1,2].forEach(j=>$("sm"+j).setAttribute("aria-pressed",i===j));$("sprompt").innerHTML=hl(prompt(by[cur]))});
$("scopy").onclick=e=>copy(prompt(by[cur]),e.target);$("scopy2").onclick=e=>copy(prompt(by[cur]),e.target);
// slide types
function kinds(){$("kinds").innerHTML=KINDS.map((k,i)=>`<article><button class="pic wide" data-n="${i+1}" aria-label="Show ${k[1]} in the viewer"><img src="${src(cur,k[2])}" alt="${esc(k[1])} in the ${by[cur].n} style" width="960" height="540" loading="lazy"></button><h3>${k[1]}</h3><p class="use">${esc(k[3])}</p><p class="pt">${hl(k[4])}</p><button data-k="${i}">Copy prompt</button></article>`).join("");$("kstyle").textContent=by[cur].n}
$("kinds").onclick=e=>{const p=e.target.closest("[data-n]"),c=e.target.closest("[data-k]");if(p){slide(+p.dataset.n);$("styles").scrollIntoView()}if(c)copy(KINDS[c.dataset.k][4]+($("kadd").checked?"\n\n"+spec(by[cur]):""),c)};
$("kmore").innerHTML=MOREKINDS.map((k,i)=>`<div><h3>${k[0]}</h3><p class="pt">${hl(k[1])}</p><button data-k="${i}">Copy prompt</button></div>`).join("");$("kmore").onclick=e=>{const c=e.target.closest("[data-k]");if(c)copy(MOREKINDS[c.dataset.k][1]+($("kadd").checked?"\n\n"+spec(by[cur]):""),c)};
// builder and plans
const OUT=[["An editable PowerPoint file","an editable 16:9 PowerPoint file with real text, native charts and the colors and fonts set in the slide master"],["PowerPoint file for Google Slides","a .pptx file that opens cleanly in Google Slides: real text, native charts, only fonts that Google Slides has"],["LaTeX Beamer","a Beamer source file at 16:9 that compiles without overfull boxes, with colors and fonts defined once at the top"],["Quarto or Marp","a Quarto revealjs or Marp file with the colors and fonts in one theme block"],["One HTML page","one self-contained HTML file with 16:9 slides, arrow-key navigation and a print layout"],["Outline only","an outline only: for each slide the title, the evidence, the slide type and the notes. No design yet"]];
$("bt").innerHTML=PLANS.map(p=>`<option value="${p[0]}">${p[1]} (${p[2]})</option>`).join("");$("bs").innerHTML=SLIDES.map(s=>`<option value="${s.id}">${s.n}</option>`).join("");$("bo").innerHTML=OUT.map((o,i)=>`<option value="${i}">${o[0]}</option>`).join("");
const MIN={conference:12,lightning:4,seminar:45,defense:40,job:45,lecture:50,grant:8,lab:20,public:18,workshop:75,keynote:40};
function text(){const p=PLANS.find(p=>p[0]===$("bt").value),m=Math.max(1,+$("bm").value||MIN[p[0]]),q=m<=15?m:Math.round(m*.75),name=p[1].toLowerCase(),msg=$("bk").value.trim().replace(/\.$/,""),au=$("ba").value.trim();
 return `Make ${/^[aeiou]/.test(name)?"an":"a"} ${name} from the material I attached: ${m} minutes, about ${q} slides, for ${au||"[audience]"}.\nThe audience should remember this: ${msg||"[one sentence]"}.\nOrder: ${p[4].charAt(0).toLowerCase()+p[4].slice(1)}. ${p[5]}\n\nHow to work\n1. Read my material. Ask me at most four questions if something important is unclear.\n2. Send me the list of slide titles first. Each title is a full sentence with one message, and the titles tell the story when read in order. Wait for my changes.\n3. Then make ${OUT[$("bo").value][1]}.${$("bo").value==="5"?"":"\n4. Prove each title with a chart, map, figure, diagram or number. At most 40 words on a slide. Write the spoken text in the notes, about 130 words a minute.\n5. Look at every slide as a picture and fix overlaps, small text and anything that runs off the edge."}\n\nRules\nUse only facts and numbers from my material. Put n, units and intervals next to estimates. Mark placeholders as simulated. Never draw boundaries or streets from memory. Keep photographs and scans unaltered.${$("bo").value==="5"?"":"\n\n"+spec(by[$("bs").value])}`}
function build(){$("bout").innerHTML=hl(text())}
$("bt").onchange=()=>{$("bm").value=MIN[$("bt").value];build()};["bm","ba","bk","bo"].forEach(i=>$(i).oninput=build);$("bs").onchange=()=>pick($("bs").value);$("bcopy").onclick=e=>copy(text(),e.target);$("bm").value=12;
$("plans").innerHTML=PLANS.map(p=>`<tr><td>${p[1]}<br><button class="lk" data-p="${p[0]}">Use in the builder</button></td><td>${p[2]}, ${p[3]} slides</td><td>${p[4]}</td><td>${p[5]}</td></tr>`).join("");
$("plans").onclick=e=>{const b=e.target.closest("[data-p]");if(b){$("bt").value=b.dataset.p;$("bt").onchange();$("sbuild").scrollIntoView()}};
$("swork").innerHTML=SWORK.map((w,i)=>`<div><h3>${w[0]}</h3><p class="pt">${hl(w[1])}</p><button data-w="${i}">Copy prompt</button></div>`).join("");
$("swork").onclick=e=>{const b=e.target.closest("[data-w]");if(b)copy(SWORK[b.dataset.w][1].replace("[paste a style]",spec(by[cur])),b)};
$("srules").innerHTML=SRULES.map(r=>`<div><h3>${r[0]}</h3><p>${r[1]}${r[2]?` <a href="${r[2]}">${r[3]}</a>`:""}</p></div>`).join("");
$("stools").innerHTML=STOOLS.map(t=>t[1]?`<tr><td><a href="${t[1]}">${t[0]}</a></td><td>${t[2]}</td><td>${t[3]}</td><td>${t[4]}</td></tr>`:`<tr class="gr"><th colspan="4" scope="colgroup">${t[0]}</th></tr>`).join("");
// downloads: plain links on the website, a save prompt inside an artifact viewer
const wire=(a,msg)=>{a.onclick=async e=>{if(!DL)return;e.preventDefault();const path=a.getAttribute("href"),fn=a.download,fail=()=>{$(msg).innerHTML=`This view cannot save files. <a href="${RAW+path}" target="_blank" rel="noopener">Get it from GitHub</a>`};$(msg).textContent="Preparing the file";
 const d=await Promise.race([DL,new Promise(r=>setTimeout(()=>r(null),8000))]);if(!d)return fail();try{const r=await fetch(path);if(!r.ok)throw r.status;await d.save({filename:fn,data:await r.blob()});$(msg).textContent=""}catch(x){if(x&&(x.name==="AbortError"||/declin|cancel|dismiss/i.test(x.message||x.code||"")))$(msg).textContent="";else fail()}}};
wire($("szip"),"smsg");wire($("sppt"),"smsg");wire($("sall"),"sallmsg");$("sallcp").onclick=e=>copy($("sallcmd").textContent,e.target);
styles();pick(cur);
}
