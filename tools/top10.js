// Every week: keeps the list of the ten companies with the best accounts, so that the page can show what changed.
const fs=require('fs'),R=n=>JSON.parse(fs.readFileSync(__dirname+'/../data/'+n+'.json')),s=fs.readFileSync(__dirname+'/../app.js','utf8');
const pick=(a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<0)throw Error(a);return s.slice(i,j)};
const{ten,PR}=new Function(pick('const TS=','const RK=')+pick('function ten(',"P['top-10']")+';return{ten,PR}')();
const C=R('companies'),A=R('accounts'),f=__dirname+'/../data/top10.json';let o;try{o=JSON.parse(fs.readFileSync(f))}catch(e){o={w:[]}}
const d=new Date().toISOString().slice(0,10),t=new Date(d+'T12:00Z'),m=new Date(t);m.setUTCDate(t.getUTCDate()-(t.getUTCDay()+6)%7);const wk=m.toISOString().slice(0,10),e={k:wk,d};
for(const p in PR){const L=ten(C,A,PR[p][1]).o.map(r=>r.x.i);if(L.length!==10)throw Error('only '+L.length);e[p]=L}
if(!o.w.length||o.w.at(-1).k!==wk){o.w.push(e);o.w=o.w.slice(-120);fs.writeFileSync(f,JSON.stringify(o))}console.log('top 10, weeks',o.w.length);
