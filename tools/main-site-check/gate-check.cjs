// Exercise access rules without a browser, using shared sessionStorage across pages.
const fs = require('fs'), vm = require('vm');
const index = fs.readFileSync('index.html', 'utf8');
const home = index.match(/<script>\s*\/\/ Доступ:[\s\S]*?<\/script>/)[0].replace(/^<script>/, '').replace(/<\/script>$/, '');
const catalog = fs.readFileSync('catalog-assets/gate.js', 'utf8');
const phone = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0) Mobile Safari';
const desktop = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)';
function visit(code, path, referrer, ua, session = {}) {
  let blocked = false;
  const document = {referrer, documentElement:{setAttribute(){blocked=true}}, addEventListener(){}};
  const sessionStorage = {getItem:k=>session[k] || null, setItem:(k,v)=>{session[k]=v}};
  vm.runInNewContext(code, {document, navigator:{userAgent:ua}, location:{pathname:path,origin:'https://alcohub-msk.com'}, sessionStorage, URL});
  return blocked;
}
function check(condition, message) { if (!condition) throw Error(message); }
for (const domain of ['produkti-alko.website','produkti-alkogol.online','produkti-alko.space']) for (const host of [domain,'www.'+domain]) {
  for (const [script,path] of [[home,'/'],[catalog,'/catalog/product/jameson/']]) {
    const session = {};
    check(!visit(script,path,'https://'+host+'/',phone,session),host+' mobile blocked');
    check(!visit(catalog,'/catalog/','https://alcohub-msk.com/',phone,session),'internal catalog');
    check(!visit(home,'/','https://alcohub-msk.com/catalog/',phone,session),'internal home');
    check(visit(script,path,'https://'+host+'/',desktop,{}),'desktop allowed');
    check(visit(script,path,'https://'+host+'.evil.example/',phone,{}),'spoofed suffix allowed');
  }
}
for (const [script,path] of [[home,'/'],[catalog,'/catalog/']]) {
  check(visit(script,path,'',phone,{}),'direct mobile allowed');
  check(visit(script,path,'https://unrelated.example/',phone,{}),'unrelated allowed');
  check(!visit(script,path,'https://www.google.com/',phone,{}),'search blocked');
  check(!visit(script,path,'', 'Googlebot',{}),'bot blocked');
}
let session={}; check(!visit(home,'/test/','https://produkti-alko.space/',phone,session),'preview blocked');
check(visit(catalog,'/catalog/','https://alcohub-msk.com/test/',phone,session),'preview grants production access');
console.log('OK: all partner domains, www, both landing routes, internal navigation, exclusions and test isolation');
