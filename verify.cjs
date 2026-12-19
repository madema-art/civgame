const assert=require('assert'),fs=require('fs')
let mock=new Proxy({selectedIndex:0,querySelectorAll:()=>Array(4).fill({}),getContext:()=>mock},{get:(o,k)=>o[k]??(()=>{})})
global.document={getElementById:()=>mock};global.Image=class{naturalWidth=1};global.innerWidth=1920;global.innerHeight=1080;global.devicePixelRatio=1;global.localStorage={};global.setTimeout=()=>0
eval(fs.readFileSync('Hearth.html','utf8').split('<script>')[1].split('</script>')[0]+`
for(let id of [337,137]){
start(id);pies();adjust('main',0,74);assert.equal(sum(s.main),100);advance();let copy=JSON.stringify(s);advance();let ref=JSON.stringify(s);restore(copy);advance();assert.equal(JSON.stringify(s),ref)
for(let i=0;i<60;i++){advance();if(i%10==0)console.log(id,s.turn,s.pop,s.food,s.known.length,s.flint,s.tower);if(known(1))s.share=50}
town();stores();dip();advice();ideas(0);assert(s.pop>1&&s.food>0&&s.tower===100&&s.known.length===8);act(233,0);act(233,1);act(233,2);assert(s.neighbors[0].active);start(id);s.work=[0,60,0,40];advance();assert(s.left>0&&s.emergency);s.work=[80,10,0,10];advance();assert(!s.emergency)
}`)
