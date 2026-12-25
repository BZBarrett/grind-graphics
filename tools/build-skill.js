// Builds skills/grind-graphics/references, assets and downloads/grind-graphics.zip from the website data. Run in the main folder: node tools/build-skill.js
const fs=require('fs'),vm=require('vm'),{execFileSync}=require('child_process');const c={};vm.createContext(c);
vm.runInContext(['data.js','more.js','style.js','geo.js','maps.js','icons.js'].map(f=>fs.readFileSync(f,'utf8')).join('\n')+'\n;globalThis.X={LOOKS,DIAGRAMS,CONCEPTS,ICONCEPTS,ICONSTYLES,GEOFIGS,MAPS_AREA,MAPS_NET,MAPS_POINT,MAPLOOKS,PLOTS,CHARTS,STYLE,OWN,FIXES,ICONS,OWN_ICONS}',c);const X=c.X;
const S='skills/grind-graphics',plain=p=>p.replace(/\{([^|{}]*)\|([^|{}]*)\}/g,'$2');
const K={s:["Feel","Color","Shapes","Lines and arrows","Text","Avoid"],p:["Feel","Color","Frame and grid","Marks","Text and legend","Avoid"],t:["Feel","Color","Basemap","Data layers","Labels and legend","Avoid"],i:["Feel","Color","Shapes","Lines","Size and padding","Avoid"]};
const DG="studyarea hillshade spectral ndvi landcover lisa kde hexrate gwrmap kriging odmatrix isochrone centrality cartogram city3d timeslices".split(" ").map(x=>"g-"+x);
const F=[["maps","types-maps","Area maps",X.MAPS_AREA],["maps","types-maps","Network and flow maps",X.MAPS_NET],["maps","types-maps","Point, surface and context maps",X.MAPS_POINT],["charts","types-charts","Charts",X.CHARTS],["diagrams","types-diagrams","Schematics",X.DIAGRAMS],["diagrams","types-diagrams","Conceptual diagrams",X.CONCEPTS],["diagrams","types-diagrams","Conceptual diagrams with icons",X.ICONCEPTS],["diagrams","types-diagrams","Geography and GIS diagrams",X.GEOFIGS],["looks-illustration","looks-illustration","Illustration looks",X.LOOKS],["looks-plots","looks-plots","Plot looks",X.PLOTS],["looks-maps","looks-maps","Map looks",X.MAPLOOKS],["icon-styles","icons","Icon styles",X.ICONSTYLES]];
const entries=[];for(const [group,,family,l] of F)for(const e of l){const k=e[0][0],s=X.STYLE[e[0]],o=X.OWN[e[0]],r={id:e[0],name:e[1],group,family,use:e[3]};if(s)r.style=Object.fromEntries(s.map((v,i)=>[K[k][i],v]));else{r.find=o[0];r.arrange=o[1]}r.watch=e[5];r.example=plain(e[4]);r.data=group==="maps"||group==="charts"||DG.includes(e[0]);entries.push(r)}
const TITLE={"types-maps":"Map types","types-charts":"Chart types","types-diagrams":"Diagram types","looks-illustration":"Illustration looks","looks-plots":"Plot looks","looks-maps":"Map looks","icons":"Icon styles and icons"};
for(const file of Object.keys(TITLE)){let t=`# ${TITLE[file]}\n\nExamples describe demos with invented content. Take their structure, never their content.\n\n## Contents\n\n`;const fam=F.filter(f=>f[1]===file);
 for(const [,,n,l] of fam)t+=`**${n}:** ${l.map(e=>`${e[1]} (${e[0]})`).join(", ")}\n\n`;
 for(const [,,n] of fam){t+=`## ${n}\n\n`;for(const e of entries.filter(e=>e.family===n))t+=`### ${e.name} \`${e.id}\`\n- Use: ${e.use}\n${e.style?Object.entries(e.style).map(([a,b])=>`- ${a}: ${b}`).join("\n"):`- Find: ${e.find}\n- Arrange: ${e.arrange}`}\n- Watch: ${e.watch}\n- Example: ${e.example}\n\n`}
 if(file==="icons"){t+="## Icon files\n\nAll in `assets/icons/`, 24 by 24, stroke 1.7, `currentColor`, no fill. To change the style, change stroke width, color or background for all icons at once.\n\n";for(const [cat,l] of Object.entries(X.ICONS))t+=`**${cat}:** ${l.map(q=>q[0]).join(", ")}\n\n`;t+="To draw a missing icon, keep the same grid, stroke, round ends and level of detail, and place it beside two existing icons to compare.\n"}
 fs.writeFileSync(`${S}/references/${file}.md`,t)}
fs.rmSync(`${S}/assets`,{recursive:true,force:true});fs.mkdirSync(`${S}/assets/icons`,{recursive:true});const icons=[];
for(const [cat,l] of Object.entries(X.ICONS)){const d=cat.toLowerCase().replace(/ and /g,'-').replace(/ /g,'-');fs.mkdirSync(`${S}/assets/icons/${d}`);for(const [k] of l){fs.copyFileSync(`icons/${d}/${k}.svg`,`${S}/assets/icons/${d}/${k}.svg`);icons.push({name:k,category:cat,file:`assets/icons/${d}/${k}.svg`})}}
fs.copyFileSync('icons/TABLER-LICENSE.txt',`${S}/assets/icons/TABLER-LICENSE.txt`);fs.copyFileSync('LICENSE',`${S}/LICENSE.txt`);
fs.writeFileSync(`${S}/assets/catalog.json`,JSON.stringify({entries,icons}));
fs.mkdirSync('downloads',{recursive:true});fs.rmSync('downloads/grind-graphics.zip',{force:true});
execFileSync('python3',['-c',`import zipfile,os
z=zipfile.ZipFile('downloads/grind-graphics.zip','w',zipfile.ZIP_DEFLATED)
for d,ds,fs in sorted(os.walk('skills/grind-graphics')):
    ds[:]=sorted(x for x in ds if x not in('__pycache__','evals'))
    for f in sorted(fs):
        p=os.path.join(d,f);i=zipfile.ZipInfo(os.path.relpath(p,'skills'),(2026,1,1,0,0,0));i.compress_type=zipfile.ZIP_DEFLATED;i.external_attr=(0o755 if f.endswith('.py') else 0o644)<<16;z.writestr(i,open(p,'rb').read())
z.close()`]);
const n=g=>entries.filter(e=>g(e)).length;console.log('types',n(e=>e.find),'looks',n(e=>e.group.startsWith('looks')),'icon styles',n(e=>e.group==='icon-styles'),'icons',icons.length,'zip KB',Math.round(fs.statSync('downloads/grind-graphics.zip').size/1024));
