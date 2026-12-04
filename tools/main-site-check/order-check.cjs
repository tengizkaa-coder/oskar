// Run with PLAYWRIGHT_PATH and CHROME_PATH set, against a local server on BASE_URL.
const {chromium,devices}=require(process.env.PLAYWRIGHT_PATH || 'playwright');
const base=process.env.BASE_URL || 'http://127.0.0.1:4189';
(async()=>{const b=await chromium.launch({executablePath:process.env.CHROME_PATH || undefined,args:['--no-sandbox']});try{
 const c=await b.newContext(process.env.MOBILE==='1'?devices['Pixel 7']:{viewport:{width:1280,height:800}});const p=await c.newPage();
 for(const path of ['/test/','/test.html','/test/catalog/','/test/catalog/product/jameson/']){
  await p.goto(base+path);if(await p.locator('a[href="tel:+74950959599"]').count()===0)throw Error('missing phone link '+path);
  if(await p.locator('.order-dialog').count())throw Error('stale order dialog '+path);
 }
 await p.goto(base+'/test/catalog/');await p.locator('.add-basket').first().click();await p.locator('.basket-open').click();if(await p.locator('.basket-checkout').getAttribute('href')!=='tel:+74950959599')throw Error('basket phone');
 if(process.env.MOBILE==='1'){await p.goto(base+'/',{referer:'https://www.google.com/'});if(await p.locator('html[data-blocked]').count())throw Error('mobile search blocked');if(!await p.locator('header a[href="tel:+74950959599"]').isVisible())throw Error('visible phone');}
 else {await p.goto(base+'/');if(!(await p.locator('#blocked').innerText()).includes('404'))throw Error('desktop gate');}
 console.log('OK: phone links, basket, preview and access rules');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)});
