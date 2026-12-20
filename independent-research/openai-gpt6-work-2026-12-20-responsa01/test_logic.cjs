// Run the preview's actual script with a small in-memory DOM substitute.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element {
 constructor(){this.children=[];this.dataset={};this.selectedIndex=0}
 append(el){this.children.push(el)}
 add(el){this.append(el)}
 get value(){return this.children[this.selectedIndex].value}
 get length(){return this.children.length}
 get firstChild(){return this.children[0]}
 get lastChild(){return this.children.at(-1)}
 replaceChildren(){this.children=[];this.selectedIndex=0}
 set innerHTML(v){this.children=[new Element(),new Element()]}
 setAttribute(k,v){this[k]=v}
}
const nodes={},el=id=>nodes[id]??=new Element();
const document={getElementById:el,querySelector:el,createElement:()=>new Element(),querySelectorAll:()=>el('nav').children};
class Option{constructor(text,value){this.text=text;this.value=value}}
const html=fs.readFileSync(__dirname+'/Responsacapades.html','utf8');
const script=html.split('<script>')[1].split('</script>')[0];
vm.runInNewContext(script+`
for(const c of keys){
 select(c);
 for(let i=0;i<menu.length;i++){
  menu.selectedIndex=i;draw();assert.equal(blocks.length,2);
  for(const article of blocks.children){
   for(const label of article.children.slice(2,4)){
    const s=label.lastChild;s.selectedIndex=3;s.onchange();assert.match($('brief').textContent,/preferences/);
    s.selectedIndex=0;s.onchange()
   }
  }
  assert.equal(states.size,0)
 }
}
function goto(c){select(c);menu.selectedIndex=menu.children.findIndex(o=>o.value==='xra0019');draw()}
function rate(n){let s=blocks.firstChild.children[2].lastChild;s.selectedIndex=n;s.onchange()}
goto('research');rate(5);goto('counseling');assert.match($('brief').textContent,/No positions/);
rate(3);assert.match($('brief').textContent,/Neutral/);$('override').onclick();assert.match($('brief').textContent,/set aside/);
$('override').onclick();$('skip').onclick();goto('counseling');assert.match($('brief').textContent,/No positions/);
goto('research');assert.match($('brief').textContent,/Strongly welcome/);
$('reset').onclick();assert.equal(states.size,0);
`,{document,Option,assert});
console.log("PASS · every task, question and channel, blanks, explicit neutral, context isolation, override, skip and reset");
