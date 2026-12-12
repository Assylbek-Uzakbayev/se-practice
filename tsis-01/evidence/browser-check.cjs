const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const evidence = __dirname;
  const base = 'http://127.0.0.1:4199';
  const env = 'Local Chromium ' + browser.version();
  const context = await browser.newContext({viewport:{width:1440,height:1050}});
  const page = await context.newPage();
  const cases = [];
  async function test(id, category, steps, expected, check) {
    try {
      const observed = await check();
      cases.push({id,category,steps,expected,observed,verdict:'PASS',env});
    } catch (error) {
      cases.push({id,category,steps,expected,observed:error.message.split('\n')[0],verdict:'FAIL',env});
    }
  }
  try {
    await test('T-01','Navigation','Open root and follow Projects','Hash changes to #projects and evidence links are visible',async()=>{
      const response=await page.goto(base);
      assert.equal(response.status(),200);
      await page.locator('.primary a[href="#projects"]').click();
      assert.equal(new URL(page.url()).hash,'#projects');
      assert.equal(await page.locator('#projects article a[href^="https://github.com/"]').count(),2);
      return 'Root returns 200; project anchor and two evidence links confirmed.';
    });
    await test('T-02','Language switching','From Kazakh Projects select English','English route retains #projects',async()=>{
      await page.locator('.locales a[hreflang="en"]').click();
      assert.equal(new URL(page.url()).pathname,'/en/');
      assert.equal(new URL(page.url()).hash,'#projects');
      assert.equal(await page.locator('html').getAttribute('lang'),'en');
      return 'English loaded with Projects anchor.';
    });
    await test('T-03','Language switching','Select Russian and then Kazakh','Both localized routes keep Projects',async()=>{
      for(const lang of ['ru','kk']){
        await page.locator('.locales a[hreflang="'+lang+'"]').click();
        assert.equal(new URL(page.url()).hash,'#projects');
        assert.equal(await page.locator('html').getAttribute('lang'),lang);
      }
      return 'Russian and Kazakh retained Projects.';
    });
    await test('T-04','Responsive layout','Open three languages at phone, tablet and desktop sizes','No horizontal overflow at 320, 390, 768 and 1440 CSS px',async()=>{
      for(const lang of ['kk','ru','en']) {
        for(const width of [320,390,768,1440]) {
          await page.setViewportSize({width,height:900});
          await page.goto(base+'/'+lang+'/');
          const total=await page.evaluate(()=>document.documentElement.scrollWidth);
          assert.equal(total,width,lang+' viewport '+width+' width '+total);
        }
      }
      return 'All 12 language and viewport combinations fit.';
    });
    await test('T-05','Links','Inspect contact and evidence hrefs','Public GitHub profile, SIS 06 source and Week 13 PR are linked',async()=>{
      assert.equal(await page.locator('#contact a').getAttribute('href'),'https://github.com/Assylbek-Uzakbayev');
      assert.deepEqual(await page.locator('#projects article a[href^="https://github.com/"]').evaluateAll(links=>links.map(x=>x.href)),[
        'https://github.com/Assylbek-Uzakbayev/se-practice/tree/sis-06/sis-06',
        'https://github.com/Assylbek-Uzakbayev/se-practice/pull/14',
      ]);
      return 'Contact and two evidence destinations matched.';
    });
    await test('T-06','Forms and privacy','Inspect all localized pages for fields and forms','No form or input is exposed',async()=>{
      for(const lang of ['kk','ru','en']) {
        await page.goto(base+'/'+lang+'/');
        assert.equal(await page.locator('form,input,textarea').count(),0);
      }
      return 'No form or visitor-data field on any route.';
    });
    await test('T-07','Accessibility','Tab on a fresh page and activate the skip link','Keyboard focus moves to MAIN',async()=>{
      await page.goto(base+'/kk/');
      await page.keyboard.press('Tab');
      assert.equal(await page.locator(':focus').getAttribute('class'),'skip');
      await page.keyboard.press('Enter');
      assert.equal(await page.evaluate(()=>document.activeElement.id),'main');
      return 'Skip link was first and moved real DOM focus to main.';
    });
    await test('T-08','Browser compatibility','Open Russian with JS disabled and follow English link','Native link renders the full English page',async()=>{
      const staticContext=await browser.newContext({javaScriptEnabled:false});
      try {
        const staticPage=await staticContext.newPage();
        await staticPage.goto(base+'/ru/');
        await staticPage.locator('.locales a[hreflang="en"]').click();
        assert.equal(await staticPage.locator('html').getAttribute('lang'),'en');
        assert.equal(await staticPage.locator('h1').innerText(),'Asylbek\nUzakbayev');
        assert.equal(await staticPage.locator('#projects article').count(),2);
        return 'Full localized text and projects rendered without script.';
      } finally { await staticContext.close(); }
    });
    await test('T-09','Error handling','Request a missing route from the development server','HTTP 404 instead of a success page',async()=>{
      const response=await context.request.get(base+'/missing-page/');
      assert.equal(response.status(),404);
      return 'The local server returned HTTP 404.';
    });
    await test('T-10','Language switching','Inspect data encoding, titles and descriptions','Three localized titles and UTF-8 language metadata',async()=>{
      const titles=new Set();
      for(const lang of ['kk','ru','en']){
        const response=await page.goto(base+'/'+lang+'/');
        titles.add(await page.title());
        assert.equal(await page.evaluate(()=>document.characterSet),'UTF-8');
        assert.ok((await page.locator('meta[name="description"]').getAttribute('content')).length>40);
        assert.equal(await page.locator('html').getAttribute('lang'), lang);
        assert.equal(response.status(),200);
      }
      assert.equal(titles.size,3);
      await page.goto(base+'/kk/');
      assert.match(await page.locator('#about').innerText(),/қолданбаның|Қосымшаның/);
      return 'Distinct titles and UTF-8, including Kazakh characters.';
    });
    await test('T-11','Accessibility','Run axe against each locale','Zero axe violations across three routes',async()=>{
      const audit=[];
      for(const lang of ['kk','ru','en']){
        await page.goto(base+'/'+lang+'/');
        await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')}).catch(()=>{});
        const result=await page.evaluate(async (script)=>{
          if (!window.axe) Function(script)();
          const out=await window.axe.run();
          return {version:out.testEngine.version,violations:out.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.length})),passes:out.passes.length};
        },fs.readFileSync(require.resolve('axe-core/axe.min.js'),'utf8'));
        audit.push({lang,...result});
      }
      fs.writeFileSync(path.join(evidence,'axe-results.json'),JSON.stringify(audit,null,2)+'\n');
      assert.ok(audit.every(item=>item.violations.length===0),JSON.stringify(audit));
      return audit.map(item=>item.lang+': '+item.passes+' rule passes, 0 violations').join('; ');
    });
    await test('T-12','Links and assets','Load all site assets over the local server','The hero, project images and CSS/JS return 200',async()=>{
      for(const asset of ['style.css','language.js','portfolio-hero.webp','projects/print-quote.png','projects/room-check.png']){
        const response=await context.request.get(base+'/assets/'+asset);
        assert.equal(response.status(),200);
      }
      return 'All five asset routes returned 200.';
    });
    await test('T-13','Navigation and privacy','Open Contact and inspect storage plus page policy','Contact hash changes; no local storage; Content Security Policy present',async()=>{
      await page.goto(base+'/en/');
      await page.locator('.primary a[href="#contact"]').click();
      assert.equal(new URL(page.url()).hash,'#contact');
      assert.equal(await page.evaluate(()=>window.localStorage.length),0);
      assert.match(await page.locator('meta[http-equiv="Content-Security-Policy"]').getAttribute('content'),/default-src 'none'/);
      return 'Contact anchor, empty browser storage and strict policy verified.';
    });
    await test('T-14','Error handling','Open an invalid section fragment in each locale','Localized recovery status appears without reflecting the fragment',async()=>{
      const messages={kk:'Бұл бөлім табылмады.',ru:'Раздел не найден.',en:'Section not found.'};
      for(const [lang, expected] of Object.entries(messages)){
        await page.goto(base+'/'+lang+'/#missing-section');
        const status=page.getByRole('status');
        await status.waitFor({state:'visible'});
        const message=await status.innerText();
        assert.ok(message.startsWith(expected));
        assert.ok(!message.includes('missing-section'));
      }
      return 'Kazakh, Russian and English all show the proper recovery message.';
    });
    await test('T-18','Navigation and education','Open Education and cycle through all three languages','Education anchor remains active with two education entries',async()=>{
      await page.goto(base+'/kk/');
      await page.locator('.primary a[href="#education"]').click();
      for(const lang of ['ru','en','kk']){
        await page.locator('.locales a[hreflang="'+lang+'"]').click();
        assert.equal(new URL(page.url()).hash,'#education');
        assert.equal(await page.locator('#education article').count(),2);
        assert.equal(await page.locator('.experience article').count(),3);
      }
      return 'All three languages retain Education and show two education entries and three coursework examples.';
    });
    await test('T-19','Projects and language switching','Open both case studies and switch language on each','All six study routes work with screenshots, evidence and return navigation',async()=>{
      await page.setViewportSize({width:320,height:820});
      await page.goto(base+'/kk/');
      for(const [index,slug] of ['print-quote','room-availability'].entries()){
        await page.locator('.case-link').nth(index).click();
        for(const lang of ['kk','ru','en']){
          await page.locator('.locales a[hreflang="'+lang+'"]').click();
          assert.equal(new URL(page.url()).pathname,'/'+lang+'/'+slug+'.html');
          assert.equal(await page.locator('.case-notes article').count(),3);
          assert.equal(await page.locator('img').evaluate(img=>img.complete&&img.naturalWidth>0),true);
          assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),320);
        }
        await page.locator('.back-link').click();
        assert.equal(new URL(page.url()).hash,'#projects');
        await page.locator('.locales a[hreflang="kk"]').click();
      }
      return 'Both studies open in all three languages and fit a 320 px viewport.';
    });
    await test('T-20','Personal sections','Open Interests and Plans from the navigation','Both content sections have visible headings and preserve selected anchors',async()=>{
      await page.goto(base+'/kk/');
      for(const anchor of ['interests','plans']){
        await page.locator('.primary a[href="#'+anchor+'"]').click();
        assert.equal(new URL(page.url()).hash,'#'+anchor);
        assert.equal(await page.locator('#'+anchor+' h2').isVisible(),true);
      }
      return 'Interests and Plans are reachable from the navigation.';
    });
    for (const [lang,width,name] of [['kk',1440,'preview-desktop'],['kk',390,'preview-mobile'],['kk',1150,'lang-kk'],['ru',1150,'lang-ru'],['en',1150,'lang-en']]) {
      await page.setViewportSize({width,height:920});
      await page.goto(base+'/'+lang+'/');
      await page.locator('#projects').scrollIntoViewIfNeeded();
      await page.locator('img').evaluateAll(imgs=>Promise.all(imgs.map(img=>img.decode())));
      await page.evaluate(()=>window.scrollTo(0,0));
      await page.screenshot({path:path.join(evidence, name+'.jpg'),type:'jpeg',quality:86,fullPage:name.startsWith('preview')});
    }
    fs.writeFileSync(path.join(evidence,'local-browser-tests.json'),JSON.stringify(cases,null,2)+'\n');
    for(const result of cases) console.log(result.id,result.verdict,result.observed);
    if(cases.some(result=>result.verdict==='FAIL')) process.exitCode=1;
  } finally {
    await browser.close();
  }
})().catch(error=>{console.error(error);process.exit(1);});
