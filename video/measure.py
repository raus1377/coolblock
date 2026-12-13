import json
from playwright.sync_api import sync_playwright
from serve import start
start()
JS=r"""async()=>{
const E=(s)=>eval(s);
const R={};
const lot=[];for(let i=0;i<N;i++)if(S.grid[i]===PARK)lot.push(i);
const mean=(r,cells,fn)=>cells.reduce((a,i)=>a+fn(r,i),0)/cells.length;
const lotExp=r=>mean(r,lot,(r,i)=>r.cellExp[i]);
const base=S.res; const g0=Uint8Array.from(S.grid);
R.blockExp=base.exposure; R.peak=base.peak; R.peakSlot=base.peakSlot;
const f15=base.frames[60];
R.road=[9*W+5, f15.feel[9*W+5], f15.Ts[9*W+5]];
R.tree=[23*W+3, f15.feel[23*W+3]];
R.parkMid=[14*W+21,f15.feel[14*W+21],f15.Ts[14*W+21]];
R.night={roadTs:base.frames[16].Ts[9*W+5],grassTs:base.frames[16].Ts[22*W+1],Ta:base.frames[16].Ta};
R.lotExp0=lotExp(base); R.lotTs15=mean(base,lot,(r,i)=>r.frames[60].Ts[i]); R.lotFeel15=mean(base,lot,(r,i)=>r.frames[60].feel[i]);
// trees in lot: checker every 2
const treeCells=lot.filter(i=>{const x=i%W,y=(i/W)|0;return x%3===1&&y%3===0;});
R.nTrees=treeCells.length;
treeCells.forEach(i=>S.grid[i]=TREE); let r=simulate(S.grid,S.hgt,S.city,0);
R.lotExpTrees=lotExp(r); R.blockExpTrees=r.exposure; R.lotFeel15Trees=mean(r,lot,(r,i)=>r.frames[60].feel[i]);
S.grid.set(g0);
lot.forEach(i=>S.grid[i]=COOLPAVE); r=simulate(S.grid,S.hgt,S.city,0);
R.lotExpCP=lotExp(r); R.lotTs15CP=mean(r,lot,(r,i)=>r.frames[60].Ts[i]); R.lotFeel15CP=mean(r,lot,(r,i)=>r.frames[60].feel[i]); R.blockExpCP=r.exposure;
S.grid.set(g0);
// +2C
r=simulate(S.grid,S.hgt,S.city,2); R.exp2C=r.exposure; R.peak2C=r.peak;
// green preset
preset('green'); const gg=Uint8Array.from(S.grid); let nt=0; for(let i=0;i<N;i++)if(gg[i]===TREE&&g0[i]!==TREE)nt++;
r=simulate(S.grid,S.hgt,S.city,0); R.greenExp=r.exposure; R.greenTrees=nt;
S.grid.set(g0); S.hgt.set(S.baseHgt); run(); setBaseline();
// optimizer
await optimize();
const placed=[];for(let i=0;i<N;i++)if(S.grid[i]!==g0[i])placed.push([i,S.grid[i]]);
R.opt={placed,exp:S.res.exposure,log:document.getElementById('log').innerText};
// local effect within 2 cells of placements
const near=new Set();placed.forEach(([i])=>{const x=i%W,y=(i/W)|0;for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++){const xx=x+dx,yy=y+dy;if(xx>=0&&yy>=0&&xx<W&&yy<H)near.add(yy*W+xx);}});
const nc=[...near].filter(i=>MAT[g0[i]].walk);
R.opt.localBefore=nc.reduce((a,i)=>a+base.cellExp[i],0)/nc.length; R.opt.localAfter=nc.reduce((a,i)=>a+S.res.cellExp[i],0)/nc.length;
return R;}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge'); pg=b.new_page(viewport={'width':1536,'height':864})
    pg.goto('http://127.0.0.1:8771/index.html'); pg.wait_for_timeout(1500)
    print(json.dumps(pg.evaluate(JS),indent=1))
    b.close()
