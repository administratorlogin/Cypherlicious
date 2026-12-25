"""Offline Cypherlicious checks. Pass the HTML file as the only argument."""
import re
import shutil
import sys
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

source = Path(sys.argv.pop(1)).read_text(encoding="utf-8")


class Builder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        engine = sync_playwright().start()
        cls.addClassCleanup(engine.stop)
        cls.browser = engine.chromium.launch(executable_path=shutil.which("chromium"), args=["--disable-gpu"])
        cls.addClassCleanup(cls.browser.close)
        # Each in-memory case gets a fresh page. Persistent tests use separate contexts.
        cls.memory = cls.browser.new_context(offline=True, has_touch=True)
        cls.addClassCleanup(cls.memory.close)

    def setUp(self):
        self.p = self.memory.new_page()
        self.addCleanup(self.p.close)
        self.errors = []
        self.p.on("pageerror", lambda e: self.errors.append(str(e)))
        self.p.set_content(source)
        self.p.set_default_timeout(15000)

    def tearDown(self):
        self.assertEqual(self.errors, [])

    def test_layout(self):
        for width in (320, 375, 390, 768, 1280):
            self.p.set_viewport_size(dict(width=width, height=844))
            self.assertLessEqual(self.p.evaluate("document.documentElement.scrollWidth"), width)
        self.assertTrue(self.p.evaluate("""() => {
            const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
            return new Set(ids).size === ids.length;
        }"""))

    def test_reports(self):
        self.assertEqual(self.p.evaluate("""() => {
            let count = 0, adjustable = 0;
            for (const [id, item] of Object.entries(reports)) {
                openReport(id, needsHost(item) ? 'TEST.EXAMPLE' : '');
                parseCopy(copyPayload());
                if (!query || snapshot().report !== id) throw Error(id);
                count++;
                if (initialDays(item)) {
                    if (adjustedReport(item, '1234') === item.text) throw Error(id);
                    adjustable++;
                }
            }
            return [count, adjustable];
        }"""), [322, 6])

    def test_objects_and_counts(self):
        self.assertEqual(self.p.evaluate("""() => {
            let n = 0;
            for (const k of Object.keys(types)) {
                for (const m of ['Objects','Count']) {
                    load(k, [], m);
                    const before = query;
                    parseCopy(copyPayload());
                    if (!query || before !== query) throw Error(k + m);
                    n++;
                }
            }
            return n;
        }"""), 82)

    def test_limits(self):
        for value in ('0', '1', '100000', '100001', ''):
            self.p.fill('#cap', value)
            for button in ('#copy', '#run', '#save'):
                self.assertEqual(self.p.is_disabled(button), value in ('0', '100001'))

    def test_incomplete_limit(self):
        self.p.locator('#cap').press_sequentially('1e')
        self.assertTrue(self.p.is_disabled('#copy'))
        self.p.select_option('#kind', 'Computer')
        self.p.select_option('#kind', 'User')
        for button in ('#copy', '#run', '#save'):
            self.assertTrue(self.p.is_disabled(button), button)


    def test_limit_recovery(self):
        p = self.p
        p.locator('#cap').press_sequentially('1e')
        p.evaluate('displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))))')
        self.assertTrue(p.is_disabled('#copy'))
        p.select_option('#mode', 'Count')
        self.assertFalse(p.is_disabled('#copy'))
        p.select_option('#mode', 'Objects')
        self.assertTrue(p.is_disabled('#copy'))
        p.click('#clearCap')
        self.assertFalse(p.is_disabled('#copy'))
        p.click('#undo')
        self.assertTrue(p.is_disabled('#copy'))
        p.click('#redo')
        self.assertFalse(p.is_disabled('#copy'))

    def test_copy(self):
        p = self.p
        p.set_viewport_size(dict(width=320,height=700))
        p.evaluate("""() => {
            Object.defineProperty(navigator,'clipboard',{value:{writeText: async t => window.copied=t}});
            const id = Object.keys(reports).find(k=>needsHost(reports[k]));
            openReport(id);
        }""")
        self.assertTrue(p.is_disabled('#plainCopy'))
        p.fill('#host','TEST.EXAMPLE')
        p.click('#plainCopy')
        self.assertTrue(p.evaluate("copied===query && !copied.includes(marker)"))
        p.click('#copy')
        self.assertTrue(p.evaluate("copied.includes(marker) && copied.startsWith(query)"))
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),320)
        p.evaluate("() => {navigator.clipboard.writeText=async()=>{throw Error()}}")
        p.click('#plainCopy')
        self.assertTrue(p.evaluate("document.querySelector('dialog textarea').value===query"))

    def test_adv(self):
        p = self.p
        p.click('#openAdv')
        self.assertTrue(p.is_visible('#advNote'))
        for key in ['limit','skip']:
            field = p.locator('[data-tail='+key+']').last
            field.fill('100001')
            self.assertEqual(field.get_attribute('aria-invalid'),'true')
            self.assertIsNone(p.get_attribute('#cap','aria-invalid'))
            p.click('#advIssue')
            self.assertTrue(field.evaluate('e=>e===document.activeElement'))
            field.fill('5')
            self.assertTrue(p.is_hidden('#advIssue'))
            self.assertFalse(p.is_disabled('#copy'))
        self.assertTrue(p.evaluate("()=>{const before=query;parseCopy(copyPayload());return query===before}"))


    def test_graph_change_notice(self):
        p = self.p
        self.assertEqual(p.evaluate("""()=>{
          let opened=0, asked=0;
          window.open=()=>opened++;
          window.confirm=()=>{asked++;return false};
          server='https://example.invalid';
          for (const id of Object.keys(writeExamples)) {
            openReport(id);
            if ($('writeWarning').hidden || !libraryLink(favourites.find(x=>x[4]===id)).textContent.includes('Changes data')) throw Error(id);
            launch();
          }
          const blocked=opened;
          window.confirm=()=>true;
          launch();
          openReport(Object.keys(reports).find(id=>!writeExamples[id] && !needsHost(reports[id])));
          return [asked,blocked,opened,$('writeWarning').hidden]
        }"""), [7,0,1,True])

    def test_scope_navigation(self):
        p = self.p
        p.set_viewport_size(dict(width=375,height=800))
        p.click('#openAdv')
        p.locator('#advBody input[placeholder="variable"]').first.fill('sample')
        self.assertEqual(p.locator('#advVarsR option').first.get_attribute('value') or p.locator('#advVarsR option').first.text_content(), 'sample')
        p.get_by_role('button',name='WITH',exact=True).click()
        self.assertEqual(p.locator('#advJump option').count(),4)
        p.select_option('#advJump',index=3)
        self.assertEqual(p.evaluate('document.activeElement.textContent'),'RETURN')
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),375)
        p.evaluate("""()=>{advState.parts[1].items=[advItem('sample','','alias')]; advState.ret.items=[advItem('alias')];advRebuild();update()}""")
        self.assertEqual(p.locator('.scopeLine').last.text_content(),'Available to return · alias')
        self.assertTrue(p.evaluate("()=>{const before=query;parseCopy(copyPayload());return !!before && query===before}"))

    def test_adjusted_days_reload(self):
        self.assertEqual(self.p.evaluate("""()=>{
            let n=0;
            for (const [id,item] of Object.entries(reports)) {
                if (!initialDays(item)) continue;
                openReport(id,'','1234');
                const before=query;
                parseCopy(copyPayload());
                if (before!==query || $('reportDays').value!=='1234') throw Error(id);
                n++;
            }
            return n;
        }"""),6)


    def test_group_editing(self):
        p = self.p
        p.set_viewport_size(dict(width=320,height=700))
        p.click('#openAdv')
        p.get_by_role('button',name='＋ Add condition',exact=True).first.click()
        p.get_by_role('button',name='＋ Add group',exact=True).first.click()
        for idx,value in enumerate(['first','second','third']):
            p.locator('input[placeholder="property (optional)"]').nth(idx).fill('name')
            p.locator('input[placeholder=value]').nth(idx).fill(value)
        self.assertIn("AND (n.name = 'second' OR n.name = 'third')",p.evaluate('query'))
        self.assertTrue(p.evaluate("()=>{const before=query;parseCopy(copyPayload());return query===before}"))
        for _ in range(2):
            p.locator('.conditionGroup').last.get_by_role('button',name='＋ Add group',exact=True).click()
        self.assertEqual(p.locator('.conditionGroup').count(),3)
        self.assertTrue(p.is_disabled('#copy'))
        for width in [320,375,390,768]:
            p.set_viewport_size(dict(width=width,height=700))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
        p.click('#undo')
        self.assertEqual(p.locator('.conditionGroup').count(),2)
        p.click('#redo')
        self.assertEqual(p.locator('.conditionGroup').count(),3)

    def test_group_validation(self):
        self.assertEqual(self.p.evaluate("""()=>{
          const a=advDefault(), leaf={...advCond('n'),prop:'name',val:'test'};
          const group=where=>({group:true,join:'OR',where});
          let count=0;
          for(const bad of [group([]),group([group([group([group([leaf])])])]),{...group([leaf]),join:'bad'}]){
            a.parts[0].where=[bad];
            try{compileAdv(a)}catch{count++}
          }
          return count;
        }"""),3)

    def test_property_alias(self):
        p=self.p
        p.evaluate("""()=>{const a=advDefault();
          a.parts.push({t:'with',items:[advItem('n','','x')],distinct:false,sort:[],skip:'',limit:'',join:'AND',
            where:[{group:true,join:'AND',where:[{...advCond('x'),prop:'name',val:'sample'}]}]});
          a.ret.items=[advItem('x')]; openAdv(a);
        }""")
        self.assertIn('name',p.eval_on_selector_all('datalist[data-properties] option','opts=>opts.map(o=>o.value)'))
        self.assertTrue(p.evaluate("()=>{const before=query;parseCopy(copyPayload());return !!before && query===before}"))
        p.locator('select[aria-label=label]').first.select_option('')
        self.assertEqual(p.locator('datalist[data-properties] option').count(),0)
        self.assertEqual(p.locator('input[placeholder="property (optional)"]').input_value(),'name')

    def test_fold(self):
        p=self.p
        p.click('#openAdv')
        before=p.evaluate('query')
        p.locator('.fold').first.click()
        self.assertTrue(p.is_hidden('#advFields0'))
        self.assertEqual(p.evaluate('query'),before)
        p.select_option('#advJump',index=1)
        self.assertTrue(p.is_visible('#advFields0'))
        p.locator('[data-tail=limit]').last.fill('100001')
        p.locator('.fold').last.click()
        p.click('#advIssue')
        self.assertTrue(p.evaluate("document.activeElement.dataset.tail==='limit'"))


    def test_previous_release(self):
        old = self.browser.new_page(offline=True)
        self.addCleanup(old.close)
        old.set_content(Path(__file__).with_name('Cypherlicious_v3.3.6.HTML').read_text(encoding='utf-8'))
        sample = old.evaluate("""()=>{
            const a=advDefault();
            a.parts[0].where=[{...advCond('n'),prop:'name',val:'Example'}];
            openAdv(a);
            return {entry:{name:'Example',state:snapshot()}, payload:copyPayload(),body:query};
        }""")
        self.assertTrue(self.p.evaluate("""sample=>{
            const item=validatedEntry(sample.entry);
            restore(item.state);
            if (query!==sample.body) return false;
            parseCopy(sample.payload);
            return query===sample.body;
        }""",sample))
        self.assertTrue(self.p.evaluate("""()=>{
            const a=advDefault();
            a.parts[0].where=[{group:true,join:'OR',where:[
                {...advCond('n'),prop:'name',val:'One'},
                {...advCond('n'),prop:'name',val:'Two'}
            ]}];
            openAdv(a);
            const before=query, draft=encodeDraft(currentDraft);
            const saved=JSON.stringify({name:'Test',state:snapshot()});
            load('User',[]);
            restore(validatedEntry(JSON.parse(saved)).state);
            if (!before || query!==before) return false;
            displayDraft(validateDraft(JSON.parse(draft)));
            return query===before;
        }"""))


    def test_suggestions(self):
        p=self.p
        p.click('#openAdv')
        arg=p.locator('input[placeholder="variable or variable.property"]').last
        arg.fill('n.nam')
        arg.press('ArrowDown')
        arg.press('Enter')
        self.assertEqual(arg.input_value(),'n.name')
        p.fill('input[placeholder="Find function"]','toupper')
        p.locator('#advChoices button').first.click()
        self.assertIn('toUpper(n.name)',p.evaluate('query'))
        p.keyboard.press('Escape')
        self.assertTrue(p.is_hidden('#advChoices'))
        p.get_by_role('button',name='＋ Add condition',exact=True).click()
        prop=p.locator('input[placeholder="property (optional)"]')
        prop.fill('ema')
        p.locator('#advChoices button').first.click()
        self.assertEqual(prop.input_value(),'email')

    def test_inline(self):
        p=self.p
        p.click('#openAdv')
        arg=p.locator('input[placeholder="variable or variable.property"]').last
        arg.fill('absent')
        self.assertEqual(arg.get_attribute('aria-invalid'),'true')
        self.assertIn('Unknown variable',p.locator('.advFeedback[data-level=error]').first.inner_text())
        p.click('#foldSteps')
        self.assertTrue(p.locator('.stepCount').last.is_visible())
        p.click('#jumpError')
        self.assertTrue(arg.evaluate('e=>document.activeElement===e'))
        arg.fill('n.customName')
        self.assertTrue(p.is_hidden('#jumpError'))
        self.assertFalse(p.is_disabled('#copy'))
        self.assertEqual(p.get_attribute('#advCheck','data-level'),'warning')
        arg.fill('n.name')
        self.assertEqual(p.get_attribute('#advCheck','data-level'),'ok')
        p.click('#expandSteps')
        self.assertEqual(p.locator('.fold[aria-expanded=true]').count(),2)

    def test_duplicates(self):
        p=self.p
        p.click('#openAdv')
        p.get_by_role('button',name='＋ Add condition',exact=True).click()
        p.fill('input[placeholder="property (optional)"]','name')
        p.fill('input[placeholder=value]','Example')
        p.get_by_role('button',name='Duplicate step 1 condition 1',exact=True).click()
        self.assertTrue(p.evaluate("advState.parts[0].where.length===2 && advState.parts[0].where[0]!==advState.parts[0].where[1]"))
        self.assertIn('Repeated condition',p.locator('#advBody').inner_text())
        p.get_by_role('button',name='Duplicate step 1',exact=True).click()
        self.assertTrue(p.evaluate("advState.parts.length===2 && advState.parts[0].where!==advState.parts[1].where"))
        p.click('#undo')
        self.assertEqual(p.evaluate('advState.parts.length'),1)

    def test_live_preview(self):
        p=self.p
        p.click('#openAdv')
        p.click('#toggleLive')
        p.locator('input[placeholder="variable or variable.property"]').last.fill('n.name')
        p.keyboard.press('Escape')
        self.assertTrue(p.evaluate("!!query && $('advLive').textContent===query"))
        for width in [320,375,768,1100,1440]:
            p.set_viewport_size(dict(width=width,height=750))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
        self.assertTrue(p.evaluate("$('advLive').getBoundingClientRect().left>=$('advBody').getBoundingClientRect().right"))
        p.click('#toggleLive')
        self.assertTrue(p.is_hidden('#advLive'))


    def test_alias_sort_and_types(self):
        p=self.p
        p.click('#openAdv')
        p.get_by_role('button',name='＋ Add sort',exact=True).click()
        p.fill('input[placeholder="name (AS)"]','example')
        sort=p.locator('select[aria-label=k]')
        self.assertIn('example',sort.inner_text())
        self.assertTrue(p.is_disabled('#copy'))
        sort.select_option('example')
        self.assertFalse(p.is_disabled('#copy'))
        p.fill('input[placeholder="variable or variable.property"]','n.name')
        p.select_option('select[aria-label=fn]','avg')
        self.assertEqual(p.get_attribute('#advCheck','data-level'),'warning')
        self.assertFalse(p.is_disabled('#copy'))

    def test_grouped_previous_release(self):
        old=self.browser.new_page(offline=True)
        self.addCleanup(old.close)
        old.set_content(Path(__file__).with_name('Cypherlicious_v3.3.7.HTML').read_text(encoding='utf-8'))
        sample=old.evaluate("""()=>{
          const a=advDefault();
          a.parts[0].where=[{group:true,join:'OR',where:['First','Second'].map(val=>({...advCond('n'),prop:'name',val}))}];
          openAdv(a);
          return {entry:{name:'Grouped',state:snapshot()},payload:copyPayload(),body:query};
        }""")
        self.assertTrue(self.p.evaluate("""sample=>{
          restore(validatedEntry(sample.entry).state);
          if(!query||query!==sample.body)return false;
          parseCopy(sample.payload);
          return query===sample.body;
        }""",sample))


    def test_library_identity(self):
        old=Path(__file__).with_name('Cypherlicious_v3.3.8.HTML').read_text(encoding='utf-8')
        def library(text):
            return text.split('const favourites = ',1)[1].split('const reviewNotes',1)[0]
        self.assertEqual(library(source),library(old))
        self.assertEqual(self.p.evaluate("""()=>[libraryInfo.size,Object.keys(reports).length,
          favourites.filter(x=>!libraryInfo.get(x[4]).description).length,
          new Set(Object.values(reports).map(x=>x.text.trim())).size]"""),[322,322,0,320])

    def test_library_filters(self):
        p=self.p
        p.click('#libraryDrawer summary')
        p.select_option('#libSafety','Changes data')
        self.assertEqual(p.locator('.libEntry').count(),7)
        p.select_option('#libSource','SpecterOps library')
        self.assertEqual(p.locator('.libEntry').count(),0)
        p.click('#clearLibrary')
        self.assertEqual(p.evaluate('libraryHits.length'),322)
        p.fill('#findPopular','RETURN')
        self.assertGreaterEqual(p.evaluate('libraryHits.length'),321)
        p.select_option('#libPlatform','Azure')
        self.assertTrue(p.evaluate("libraryHits.length>0&&libraryHits.every(r=>r[3].includes('Azure'))"))
        p.select_option('#libSort','alpha')
        self.assertTrue(p.evaluate("libraryHits.every((r,i)=>!i||libraryHits[i-1][1].localeCompare(r[1])<=0)"))
        p.click('#clearLibrary')
        for layout in ['groups','compact','cards']:
            p.select_option('#layout',layout)
            p.click('#more')
            self.assertEqual(p.locator('.libEntry').count(),24)
            for width in [320,375,720,768,1024]:
                p.set_viewport_size(dict(width=width,height=820))
                self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)

    def test_library_personal(self):
        p=self.p
        p.click('#browse')
        entry=p.locator('.libEntry').first
        identifier=entry.get_attribute('data-guid')
        entry.locator('[aria-pressed]').click()
        entry.get_by_text('Details',exact=True).click()
        p.get_by_label('Collections (comma-separated)').fill('Study')
        p.get_by_label('Tags (comma-separated)').fill('Review')
        p.get_by_label('Private notes').fill('Personal note')
        p.get_by_text('Save organization',exact=True).click()
        p.keyboard.press('Escape')
        p.click('#libraryDrawer summary')
        p.select_option('#libFolder','Study')
        p.select_option('#libTag','Review')
        p.select_option('#libMine','star')
        self.assertEqual(p.locator('.libEntry').count(),1)
        self.assertEqual(entry.get_attribute('data-guid'),identifier)
        data=p.evaluate('JSON.parse(storeKit.getItem(shelfKey))')
        self.assertEqual(data['items'][identifier]['note'],'Personal note')
        self.assertTrue(p.evaluate("""data=>{
          shelf=emptyShelf();mergeShelf(data);
          const before=JSON.stringify(shelf);
          try{mergeShelf({...data,items:{invalid:{}}})}catch{return JSON.stringify(shelf)===before}
          return false;
        }""",data))

    def test_library_navigation(self):
        p=self.p
        p.fill('#cap','17')
        p.click('#browse')
        p.evaluate('()=>{window.confirm=()=>false}')
        p.locator('.libEntry > button').first.click()
        self.assertTrue(p.evaluate("!activeReport && $('cap').value==='17' && !shelf.recent.length"))
        p.evaluate('()=>{window.confirm=()=>true}')
        p.locator('.libEntry > button').first.click()
        self.assertTrue(p.evaluate("shelf.recent[0]===activeReport"))
        p.click('#returnResults')
        self.assertTrue(p.evaluate("document.activeElement.closest('.libEntry')!==null"))

    def test_reference_and_copy(self):
        p=self.p
        p.click('#builderRef')
        p.fill('#content input','coUnt')
        self.assertIn('count(',p.locator('#content').inner_text())
        p.click("#modal form button")
        p.click('#browse')
        p.evaluate("""()=>{Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>window.copied=text}})}""")
        p.locator('.libEntry').first.get_by_text('Copy Cypher',exact=True).click()
        self.assertTrue(p.evaluate('copied===reports[libraryHits[0][4]].text'))
        p.locator('.libEntry').first.get_by_text('Details',exact=True).click()
        p.get_by_text('Copy Markdown',exact=True).click()
        self.assertTrue(p.evaluate("copied.includes('~~~cypher') && copied.includes(reports[libraryHits[0][4]].text)"))


    def test_collection_file(self):
        def local():
            tab=self.browser.new_page(offline=True)
            self.addCleanup(tab.close)
            tab.route('**/*',lambda route:route.fulfill(content_type='text/html',body=source))
            tab.goto('https://library.invalid/')
            return tab
        p=local()
        p.click('#browse')
        p.select_option('#layout','compact')
        p.locator('.libEntry [aria-pressed]').first.click()
        p.reload()
        self.assertEqual(p.input_value('#layout'),'compact')
        p.click('#browse')
        self.assertEqual(p.locator('.libEntry [aria-pressed=true]').count(),1)
        p.click('#manageShelf')
        with p.expect_download() as downloaded:
            p.get_by_text('Export collections',exact=True).click()
        other=local()
        other.click('#manageShelf')
        other.once('dialog',lambda d:d.accept())
        other.locator('#content input[type=file]').set_input_files(downloaded.value.path())
        other.get_by_text('Collections merged.',exact=False).wait_for()
        other.click('#modal form button')
        other.click('#browse')
        self.assertEqual(other.locator('.libEntry [aria-pressed=true]').count(),1)


    def test_outline_drag(self):
        p=self.p
        p.click('#openAdv')
        p.get_by_role('button',name='WITH',exact=True).click()
        original=p.evaluate('query')
        self.assertTrue(original)
        self.assertEqual(p.locator('.moveGrip').count(),2)
        p.locator('.moveGrip').first.drag_to(p.locator('#stepFlow li').nth(1))
        self.assertEqual(p.evaluate("advState.parts[0].t"),'with')
        self.assertTrue(p.is_disabled('#copy'))
        self.assertIn('error',p.locator('#stepFlow li').first.inner_text())
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),original)
        p.click('#redo')
        self.assertTrue(p.is_disabled('#copy'))
        p.locator('#stepFlow button').first.press('Alt+ArrowDown')
        self.assertEqual(p.evaluate('query'),original)
        self.assertEqual(p.locator('#stepFlow li').last.locator('.moveGrip').count(),0)

    def test_outline_preview(self):
        p=self.p
        p.evaluate("""()=>{
          const a=advDefault();
          a.parts.push({t:'with',items:[advItem('n','','record')],distinct:false,sort:[],skip:'',limit:'',join:'AND',where:[]});
          a.ret.items=[advItem('record.name','','display'),advItem('*','count','total')];
          openAdv(a);
        }""")
        before=p.evaluate('copyPayload().split("// cypherlicious:")[0]')
        p.click('#resultMeta')
        self.assertEqual(p.locator('#resultRows td').all_text_contents(),['display','Text','record.name','total','Integer','count(*)'])
        p.locator('#flowPanel summary').first.click()
        self.assertIn('groups',p.locator('#flowExplanation').inner_text())
        p.click('#foldSteps')
        p.locator('#stepFlow button').last.click()
        self.assertTrue(p.is_visible('#advFieldsReturn'))
        self.assertEqual(p.evaluate('copyPayload().split("// cypherlicious:")[0]'),before)
        p.click('#flowTop')
        self.assertEqual(p.evaluate('document.activeElement.id'),'flowHeading')
        for width in [320,375,768,1280]:
            p.set_viewport_size(dict(width=width,height=800))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)

    def test_outline_previous_release(self):
        old=Path(__file__).with_name('Cypherlicious_v3.3.9.HTML').read_text(encoding='utf-8')
        def block(html):
            return html.split('const favourites = ',1)[1].split('const reviewNotes',1)[0]
        self.assertEqual(block(old),block(source))
        tab=self.browser.new_page(offline=True)
        self.addCleanup(tab.close)
        tab.set_content(old)
        sample=tab.evaluate("""()=>{
          const a=advDefault();
          a.ret.items=[advItem('n.name','','example')];
          openAdv(a);
          const id=favourites[0][4];
          shelf.items[id]={star:true,note:'example',folders:['Study'],tags:['sample']};
          return {entry:{name:'Example',state:snapshot()},payload:copyPayload(),body:query,shelf,id};
        }""")
        self.assertTrue(self.p.evaluate("""sample=>{
          restore(validatedEntry(sample.entry).state);
          if(!query||query!==sample.body)return false;
          parseCopy(sample.payload);
          mergeShelf(sample.shelf);
          return query===sample.body && personal(sample.id).star && personal(sample.id).note==='example';
        }""",sample))


    def test_long_outline(self):
        p=self.p
        p.set_viewport_size(dict(width=320,height=660))
        p.evaluate("""()=>{
          const a=advDefault();
          a.parts=Array.from({length:20},(_,i)=>({...advMatch(),a:advNode('item'+i,'User')}));
          a.ret.items=[advItem('item0')];
          openAdv(a);
        }""")
        p.locator('#flowHeading').scroll_into_view_if_needed()
        self.assertEqual(p.locator('#stepFlow li').count(),21)
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),320)
        first=p.locator('.moveGrip').first
        first.scroll_into_view_if_needed()
        rect=first.bounding_box()
        before=p.evaluate('scrollY')
        p.mouse.move(rect['x']+8,rect['y']+12)
        p.mouse.down()
        p.mouse.move(160,650,steps=6)
        p.wait_for_function('start=>scrollY>start',arg=before)
        p.keyboard.press('Escape')
        p.mouse.up()
        self.assertEqual(p.evaluate('advState.parts[0].a.v'),'item0')
        self.assertEqual(p.locator('.dragOrigin,.dragTarget').count(),0)


    def test_target_selector(self):
        p=self.p
        p.evaluate("""()=>{const id=available('User').find(k=>edges[k].open);load('User',[[id,'']],'Paths')}""")
        mode=p.locator('.targetChoice select')
        field=p.locator('#targetValue0')
        self.assertEqual(mode.input_value(),'any')
        self.assertTrue(field.is_hidden())
        self.assertTrue(p.locator('#wildHint0').is_hidden())
        self.assertFalse(p.is_disabled('#copy'))
        before=p.evaluate('query')
        mode.select_option('name')
        self.assertTrue(field.is_visible())
        self.assertTrue(p.locator('#wildHint0').is_hidden())
        for control in ['#copy','#save','#run']:
            self.assertTrue(p.is_disabled(control))
        self.assertTrue(p.is_visible('#targetError0'))
        field.fill('Example')
        self.assertTrue(p.is_hidden('#targetError0'))
        self.assertFalse(p.is_disabled('#copy'))
        self.assertTrue(p.evaluate("()=>{const text=query;parseCopy(copyPayload());return text===query}"))
        self.assertEqual(mode.input_value(),'name')
        mode.select_option('pattern')
        self.assertTrue(p.is_disabled('#copy'))
        self.assertTrue(p.is_visible('#wildHint0'))
        field.fill('Example*')
        self.assertFalse(p.is_disabled('#copy'))
        self.assertTrue(p.evaluate("()=>{const text=query;parseCopy(copyPayload());return text===query}"))
        self.assertEqual(mode.input_value(),'pattern')
        mode.select_option('any')
        self.assertEqual(p.evaluate('query'),before)
        p.click('#undo')
        self.assertEqual(mode.input_value(),'pattern')
        self.assertEqual(field.input_value(),'Example*')
        p.click('#redo')
        self.assertTrue(field.is_hidden())

    def test_pending_target_recovery(self):
        p=self.p
        p.evaluate("""()=>{const id=available('User').find(k=>edges[k].open);load('User',[[id,'']])}""")
        p.select_option('.targetChoice select','pattern')
        p.select_option('#kind','Computer')
        p.select_option('#kind','User')
        p.evaluate('displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))))')
        self.assertEqual(p.input_value('.targetChoice select'),'pattern')
        self.assertTrue(p.is_disabled('#copy'))
        for width in [320,375,390,768,1280]:
            p.set_viewport_size(dict(width=width,height=820))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
        p.evaluate("""()=>{const id=available('User').find(k=>!edges[k].open);load('User',[[id,'']])}""")
        self.assertEqual(p.locator('.targetChoice').count(),0)
        self.assertTrue(p.is_disabled('#copy'))

    def test_outline_reuse(self):
        self.assertTrue(self.p.evaluate("""()=>{
            const a=advDefault();
            a.parts[0].where=[{...advCond('n'),prop:'name',val:'A'}];
            openAdv(a);
            const first=$('resultRows').firstChild,step=$('flowExplanation').firstChild;
            advState.parts[0].where[0].val='B';update();
            if(first!==$('resultRows').firstChild||step!==$('flowExplanation').firstChild)return false;
            advState.ret.items[0].as='example';update();
            return first!==$('resultRows').firstChild && $('resultRows').textContent.includes('example');
        }"""))


    def local_page(self):
        ctx=self.browser.new_context(offline=True)
        self.addCleanup(ctx.close)
        ctx.route('**/*',lambda route:route.fulfill(content_type='text/html',body=source))
        p=ctx.new_page()
        p.set_default_timeout(15000)
        p.goto('https://draft.invalid/')
        return p

    def test_resume_report_mobile(self):
        p=self.p
        p.set_viewport_size(dict(width=375,height=800))
        p.fill('#cap','17')
        p.evaluate("openReport('c902d3b4-1a75-4335-acd7-28246dab746d')")
        body=p.evaluate('query')
        self.assertGreater(p.locator('#byline').bounding_box()['width'],240)
        p.click('#back')
        self.assertEqual(p.input_value('#cap'),'17')
        p.click('#resumeWork')
        self.assertEqual(p.evaluate('query'),body)
        self.assertTrue(p.is_hidden('#resumeWork'))

    def test_draft_tabs_reload_and_quota(self):
        p=self.local_page()
        other=p.context.new_page()
        other.goto(p.url)
        p.evaluate("""()=>{const id=available('User').find(k=>edges[k].open);load('User',[[id,'']])}""")
        p.select_option('.targetChoice select','pattern')
        p.evaluate('flushDraft()')
        other.fill('#cap','21')
        other.evaluate('flushDraft()')
        self.assertIn('paused',other.inner_text('#draftStatus'))
        p.reload()
        self.assertIn('pending',p.inner_text('#draftStatus'))
        p.click('#recoverDraft')
        p.wait_for_selector('#recovery',state='hidden')
        self.assertEqual(p.input_value('.targetChoice select'),'pattern')
        p.evaluate("""()=>{const a=advDefault();
          a.parts[0].where=[{group:true,join:'OR',where:[{group:true,join:'AND',where:[
            {...advCond('n'),prop:'name',val:'One'}]}]}];openAdv(a)}""")
        expected=p.evaluate('query')
        self.assertTrue(expected)
        p.click('#advBack')
        p.evaluate('flushDraft()')
        p.reload()
        p.click('#recoverDraft')
        p.click('#resumeWork')
        self.assertEqual(p.evaluate('query'),expected)
        p.evaluate("Storage.prototype.setItem=()=>{throw Error('quota')};void 0")
        p.click('#advBack')
        p.evaluate('flushDraft()')
        self.assertIn('failed',p.inner_text('#draftStatus'))
        p.click('#backupMenu')
        self.assertTrue(p.get_by_text('Export draft',exact=True).is_visible())

    def test_preview_cancel_and_transfer(self):
        p=self.p
        self.assertIn('Temporary',p.inner_text('#draftStatus'))
        p.evaluate("""async()=>{
          await persist(()=>[{name:'Example',state:snapshot()}]);
          shelf.items[favourites[0][4]]={star:true,note:'Note',folders:['Study'],tags:['Sample']};
          persistShelf();
        }""")
        p.click('#backupMenu')
        with p.expect_download() as a:
            p.get_by_text('Export saved queries',exact=True).click()
        with p.expect_download() as b:
            p.get_by_text('Export collections',exact=True).click()
        other=self.local_page()
        other.click('#saved')
        file=other.locator('#content input[type=file]')
        file.set_input_files(a.value.path())
        other.get_by_text('Append 1 valid entries').wait_for()
        other.get_by_text('Cancel import').click()
        self.assertEqual(other.evaluate('readSaved().length'),0)
        file.set_input_files(a.value.path())
        other.get_by_text('Append 1 valid entries').click()
        other.wait_for_function('readSaved().length===1')
        self.assertEqual(other.evaluate('readSaved()[0].name'),'Example')
        self.assertEqual(other.evaluate('compileState(readSaved()[0].state).body'),p.evaluate('query'))
        file.set_input_files(a.value.path())
        other.get_by_text('1 duplicate names',exact=False).wait_for()
        other.evaluate("window.originalSet=Storage.prototype.setItem;Storage.prototype.setItem=()=>{throw Error('quota')};void 0")
        other.get_by_text('Append 1 valid entries').click()
        other.wait_for_function("!document.querySelector('#content').textContent.includes('Saving…')")
        self.assertEqual(other.evaluate('readSaved().length'),1)
        other.evaluate('Storage.prototype.setItem=window.originalSet;void 0')
        other.click('#modal form button')
        other.click('#manageShelf')
        file.set_input_files(b.value.path())
        other.get_by_text('Cancelled. No changes.').wait_for()
        self.assertEqual(other.evaluate('Object.keys(shelf.items).length'),0)
        other.once('dialog',lambda d:d.accept())
        file.set_input_files(b.value.path())
        other.get_by_text('Collections merged.',exact=False).wait_for()
        other.reload()
        self.assertEqual(other.evaluate('shelf.items'),p.evaluate('shelf.items'))


    def test_editor_report_and_history(self):
        p=self.p
        p.set_viewport_size(dict(width=375,height=800))
        p.evaluate("openReport('c902d3b4-1a75-4335-acd7-28246dab746d')")
        original=p.evaluate('query')
        p.click('#editReport')
        self.assertEqual(p.input_value('#rawCypher'),original)
        self.assertIn('ACEs across trusts',p.inner_text('#editorSource'))
        edit=original+'\n// Personal copy'
        p.fill('#rawCypher',edit)
        p.click('#undo')
        self.assertEqual(p.input_value('#rawCypher'),original)
        p.click('#redo')
        self.assertEqual(p.input_value('#rawCypher'),edit)
        p.click('#compareText summary')
        self.assertEqual(p.text_content('#sourceBody'),original)
        p.click('#textBack')
        p.click('#resumeWork')
        self.assertEqual(p.evaluate('query'),original)
        p.click('#resumeText')
        self.assertEqual(p.evaluate('copyPayload()'),edit)
        p.click('#openText')
        self.assertEqual(p.input_value('#rawCypher'),edit)
        p.once('dialog',lambda d:d.accept())
        p.click('#resetText')
        self.assertEqual(p.evaluate('query'),original)

    def test_editor_plain_text(self):
        p=self.p
        p.click('#openText')
        self.assertTrue(p.is_disabled('#save'))
        p.click('#importQuery')
        text="  // 'α' <img src=x>\nRETURN '☀' AS label  \n"
        p.fill('#paste',text)
        p.click('#pasteEditor')
        self.assertEqual(p.text_content('#preview'),text)
        self.assertEqual(p.locator('#preview img').count(),0)
        self.assertEqual(p.evaluate('copyPayload()'),text)
        p.fill('#rawCypher','// '+'z'*52000)
        for width in [320,375,768,1280]:
            p.set_viewport_size(dict(width=width,height=800))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
        self.assertEqual(p.text_content('#preview'),'// '+'z'*52000)

    def test_visual_save_keeps_generated_text(self):
        p = self.p
        p.set_viewport_size(dict(width=320, height=800))
        p.fill('#cap', '17')
        body = p.evaluate('query')
        p.click('#save')
        p.fill('#saveName', 'My visual query')
        p.locator('#content button').click()
        p.wait_for_selector('#modal', state='hidden')
        self.assertEqual(p.evaluate('readSaved()[0].body'), body)
        p.fill('#cap', '23')
        p.click('#saved')
        p.get_by_role('button', name='My visual query', exact=True).click()
        self.assertEqual(p.evaluate('query'), body)
        p.click('#saved')
        self.assertEqual(p.evaluate('document.documentElement.scrollWidth'), 320)
        p.get_by_role('button', name='Open saved text My visual query · entry 1').click()
        self.assertEqual(p.input_value('#rawCypher'), body)
        self.assertEqual(p.evaluate('editor.original'), body)
        p.fill('#rawCypher', 'RETURN 23')
        p.click('#saved')
        p.once('dialog', lambda dialog: dialog.dismiss())
        p.get_by_role('button', name='Open saved text My visual query · entry 1').click()
        self.assertEqual(p.evaluate('editor.text'), 'RETURN 23')

    def test_newer_saved_state_can_be_recovered_from_backup(self):
        p = self.local_page()
        p.fill('#cap', '17')
        expected = p.evaluate("""() => {
          const state = snapshot(), body = query;
          const changed = {...state, results:{...state.results, limit:'5'}};
          const future = {...state, version:999, extra:'preserve me'};
          storeKit.setItem(key,JSON.stringify([
            {name:'Changed output',state:changed,body},
            {name:'Newer state',state:future,body},
          ]));
          return body;
        }""")
        p.click('#saved')
        with p.expect_download() as download:
            p.get_by_role('button', name='Export JSON', exact=True).click()
        other = self.local_page()
        other.fill('#cap', '23')
        other.click('#saved')
        other.locator('#content input[type=file]').set_input_files(download.value.path())
        other.get_by_role('button', name='Append 2 valid entries', exact=True).click()
        other.get_by_role('button', name='Changed output', exact=True).click()
        self.assertIn('Open saved text', other.locator('#content [role=alert]').text_content())
        self.assertIn('LIMIT 23', other.evaluate('query'))
        other.get_by_role('button', name='Newer state', exact=True).click()
        saved_text = other.get_by_role('button', name='Open saved text Newer state · entry 2')
        self.assertTrue(saved_text.evaluate('button => button === document.activeElement'))
        saved_text.click()
        self.assertEqual(other.input_value('#rawCypher'), expected)
        self.assertEqual(other.evaluate('readSaved()[1].state.extra'), 'preserve me')
        self.assertFalse(other.evaluate('!!damage'))

    def test_saved_text_keeps_original_relative_date_cutoff(self):
        self.p.evaluate("""() => {
          load('Computer', [['created','60','days']], 'Objects', 'AND');
          const state = {...snapshot(), at:1700000000};
          const body = compileState(state).body;
          const verified = stateForSavedQuery({name:'Dated query',state,body});
          check(verified.at === state.at, 'Use the saved timestamp for the source check.');
          restore(verified);
          check(query !== body, 'Reopening visual controls should recalculate the cutoff.');
        }""")

    def test_editor_save_recover_and_transfer(self):
        p=self.local_page()
        p.click('#openText')
        text="RETURN 'example' AS value\n"
        p.fill('#rawCypher',text)
        p.click('#save')
        p.fill('#saveName','Personal')
        p.click('#content button')
        p.wait_for_selector('#modal',state='hidden')
        p.evaluate('flushDraft()')
        p.reload()
        p.click('#recoverDraft')
        p.wait_for_selector('#rawCypher')
        self.assertEqual(p.input_value('#rawCypher'),text)
        p.click('#backupMenu')
        with p.expect_download() as a:
            p.get_by_text('Export saved queries',exact=True).click()
        other=self.local_page()
        other.click('#saved')
        other.locator('#content input[type=file]').set_input_files(a.value.path())
        other.get_by_text('Append 1 valid entries').click()
        other.get_by_text('Personal',exact=True).click()
        self.assertEqual(other.input_value('#rawCypher'),text)
        self.assertTrue(other.evaluate('''()=>{
          const before=query,s=snapshot();s.editor.id='bad';
          try{restore(s)}catch{return query===before}
          return false;
        }'''))

    def test_editor_catalog_and_confirmation(self):
        self.assertEqual(self.p.evaluate("""()=>{
          let opened=0,questions=0;
          window.open=()=>opened++;
          window.confirm=()=>{questions++;return false};
          server='https://example.invalid';
          for(const [id,item] of Object.entries(reports)){
            const original=item.text;
            showEditor({id,revision:item.revision,text:original,original});
            if(query!==original || compileState(validatedEntry({name:'Copy',state:snapshot()}).state).body!==original)throw Error(id);
            if(writeExamples[id]){
              if($('editorWarning').hidden)throw Error(id);
              launch();
            }
          }
          showEditor({text:'RETURN 1',original:'',id:null,revision:null});
          launch();
          return [questions,opened,Object.keys(reports).length]
        }"""),[8,0,322])


    def test_editor_file_and_draft_backup(self):
        p=self.p
        p.click('#importQuery')
        text="// First line\r\nRETURN 1\r\n"
        p.locator('#content input[type=file]').set_input_files(dict(name='example.cql',mimeType='text/plain',buffer=text.encode()))
        p.wait_for_function("document.getElementById('paste').value.length>0")
        p.click('#pasteEditor')
        self.assertEqual(p.evaluate('query'),text)
        p.click('#textBack')
        p.click('#backupMenu')
        with p.expect_download() as a:
            p.get_by_text('Export draft',exact=True).click()
        other=self.local_page()
        other.click('#backupMenu')
        other.once('dialog',lambda d:d.accept())
        other.locator('#content input[type=file]').set_input_files(a.value.path())
        other.click('#resumeText')
        self.assertEqual(other.evaluate('query'),text)

    def test_denied_storage_and_collection_rollback(self):
        p=self.local_page()
        p.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('denied')}})")
        p.reload()
        self.assertIn('Temporary',p.inner_text('#draftStatus'))
        p.click('#backupMenu')
        self.assertTrue(p.get_by_text('Export saved queries',exact=True).is_visible())
        self.assertTrue(p.evaluate("""()=>{
          const before=JSON.stringify(shelf), data=emptyShelf();
          data.items[favourites[0][4]]={star:true,note:'Note',folders:[],tags:[]};
          storeKit.setItem=()=>{throw Error('quota')};
          try{mergeShelf(data)}catch{return before===JSON.stringify(shelf)}
          return false;
        }"""))


    def test_where_qualified_property(self):
        p=self.p
        p.click('#openAdv')
        panel=p.get_by_role('group',name='WHERE filters for step 1')
        panel.get_by_role('button',name='＋ Add condition',exact=True).click()
        prop=panel.get_by_label('property (optional)')
        prop.fill('n.')
        self.assertTrue(p.is_disabled('#copy'))
        prop.fill('n.na')
        p.get_by_role('option',name=re.compile(r'^n\.name')).click()
        panel.get_by_label('value',exact=True).fill('example')
        self.assertIn("WHERE n.name = 'example'",p.evaluate('query'))
        prop.fill('unknown.name')
        self.assertTrue(p.is_disabled('#copy'))
        prop.fill('n.name')
        self.assertTrue(p.evaluate("()=>{const body=query;parseCopy(copyPayload());return !!body && query===body}"))
        plan=p.evaluate("""()=>visualPlan("MATCH (n:User) WITH n AS x WHERE x.name = 'sample' RETURN x.name").state""")
        p.evaluate('state=>restore(state)',plan)
        self.assertIn("WHERE x.name = 'sample'",p.evaluate('query'))
        self.assertTrue(p.get_by_role('group',name='WHERE filters for step 2').is_visible())

    def test_advanced_expression_restore(self):
        forms = [
            "MATCH (n:User) WHERE NOT (n.name = '' OR NOT n.enabled) RETURN n",
            "MATCH (n:User) WHERE toLower(n.name) CONTAINS 'a' RETURN n",
            "MATCH (n:User) WHERE toUpper(n.name) = 'B' RETURN n",
            "MATCH (n:User) WHERE size(n.name) > 3 RETURN n",
            "MATCH (n:User) WHERE coalesce(n.enabled, false) = true RETURN n",
            "MATCH (n:User) WHERE n.whencreated < datetime().epochseconds - (30 * 86400) RETURN n",
            "WITH 7 AS days, 'n' AS title, false AS flag, '' AS blank RETURN days, title, flag, blank",
            "MATCH (n:CustomType:Tag_Review) WHERE NOT n:Tag_Review RETURN n",
        ]
        for source in forms:
            self.p.evaluate("""source=>{
                const plan=visualPlan(source);
                if(!plan.state?.adv)throw Error(plan.reason || source);
                restore(plan.state);
                if(!sameVisualTokens(visualTokens(source),query))throw Error(query);
                const body=query;
                parseCopy(copyPayload());
                if(query!==body)throw Error('Clipboard changed '+body);
                const saved=JSON.parse(JSON.stringify(snapshot()));
                restore(saved);
                if(query!==body)throw Error('Restore changed '+body);
            }""",source)

    def test_advanced_expression_controls(self):
        p=self.p
        p.click('#openAdv')
        p.get_by_role('button',name='＋ Add condition',exact=True).click()
        p.fill('input[placeholder="property (optional)"]','name')
        p.select_option('select[aria-label="Condition function"]','toLower')
        p.select_option('select[aria-label="vt"]','empty')
        p.get_by_label('NOT',exact=True).check()
        self.assertIn("NOT toLower(n.name) = ''",p.evaluate('query'))
        p.get_by_role('button',name='WITH',exact=True).click()
        p.get_by_role('button',name='Add constant',exact=True).click()
        p.fill('input[placeholder="Literal value"]','30')
        p.locator('input[placeholder="name (AS)"]').nth(1).fill('days')
        self.assertIn('WITH n, 30 AS days',p.evaluate('query'))
        for width in [320,375,390,768]:
            p.set_viewport_size(dict(width=width,height=700))
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)

    def test_advanced_expression_rejection(self):
        self.p.evaluate("""()=>{
          const a=advDefault();
          for(const extra of [{not:'false'},{wrap:'custom'},{vt:'days',op:'<',val:'0'},
                              {wrap:'coalesce',fallbackType:'variable',fallback:'n'}]){
            a.parts[0].where=[{...advCond('n'),prop:'name',val:'a',...extra}];
            try{compileAdv(a)}catch{continue}
            throw Error('Accepted '+JSON.stringify(extra));
          }
        }""")

    def test_import_editor_and_viewer_all_reports(self):
        count=self.p.evaluate("""()=>{
          const confirmBefore=window.confirm;
          window.confirm=()=>true;
          try{
            let count=0;
            for(const report of Object.values(reports)){
              $('importQuery').click();
              $('paste').value=report.text;
              $('paste').dispatchEvent(new Event('input'));
              $('viewText').click();
              if(!$('reader').open || $('readText').textContent!==report.text)
                throw Error('Read-only preview changed source');
              $('reader').close();
              $('pasteEditor').click();
              if(!editing || editor.text!==report.text || $('rawCypher').value!==report.text)
                throw Error('Editor changed source');
              count++;
            }
            return count;
          }finally{window.confirm=confirmBefore}
        }""")
        self.assertEqual(count,322)

    def test_import_file_and_jump(self):
        p=self.p
        raw="MATCH (n)\r\n// preserve this comment\r\nRETURN n"
        p.click('#importQuery')
        p.locator('#content input[type=file]').set_input_files({
            'name':'query.cypher','mimeType':'text/plain','buffer':raw.encode()
        })
        p.locator('#importIssue').wait_for()
        self.assertIn('Line 2',p.locator('#importFit').inner_text())
        p.click('#viewText')
        self.assertEqual(p.locator('#readText').text_content(),raw)
        p.get_by_role('button',name='Back to import').click()
        p.click('#importIssue')
        self.assertEqual(p.evaluate('editor.text'),raw)
        self.assertEqual(p.eval_on_selector('#rawCypher','e=>e.value.slice(e.selectionStart,e.selectionEnd)'),'//')
        p.click('#checkEditor')
        p.click('#jumpEditorIssue')
        self.assertEqual(p.eval_on_selector('#rawCypher','e=>e.value.slice(e.selectionStart,e.selectionEnd)'),'//')
        p.click('#importQuery')
        p.fill('#paste','MATCH (n) RETURN n UNION RETURN n')
        self.assertIn('Line 1',p.locator('#importFit').inner_text())
        p.once('dialog',lambda dialog:dialog.accept())
        p.click('#importIssue')
        self.assertEqual(p.eval_on_selector('#rawCypher','e=>e.value.slice(e.selectionStart,e.selectionEnd)'),'UNION')
        self.assertEqual(p.evaluate('editor.text'),'MATCH (n) RETURN n UNION RETURN n')

    def test_adjust_values_and_limit(self):
        p=self.p
        source="MATCH (n)\r\nWHERE n.name = 'old' AND n.score = 3 // keep\r\nRETURN n; // footer"
        p.click('#importQuery')
        p.locator('#content input[type=file]').set_input_files({
            'name':'query.cypher','mimeType':'text/plain','buffer':source.encode()
        })
        p.click('#pasteEditor')
        p.click('#adjustValues summary')
        name=p.get_by_label('n.name · line 2',exact=True)
        name.fill("O'Reilly")
        name.press('Enter')
        expected=source.replace("'old'","'O\\'Reilly'")
        self.assertEqual(p.evaluate('editor.text'),expected)
        limit=p.get_by_label('Result limit',exact=True)
        limit.fill('25')
        limit.press('Enter')
        limited=expected.replace('RETURN n;','RETURN n LIMIT 25;')
        self.assertEqual(p.evaluate('editor.text'),limited)
        self.assertTrue(p.evaluate("""expected=>{
          const draft=validateDraft(JSON.parse(encodeDraft(captureDraft())));
          const saved=validatedEntry({name:'Sample',state:snapshot()});
          return draft.editor.text===expected && saved.state.editor.text===expected;
        }""",limited))
        p.click('#undo')
        self.assertEqual(p.evaluate('editor.text'),expected)
        p.click('#undo')
        self.assertEqual(p.evaluate('editor.text'),source)

    def test_adjust_values_excludes_ambiguous_edits(self):
        p=self.p
        p.click('#openText')
        p.click('#adjustValues summary')
        p.fill('#rawCypher',"MATCH (n) WHERE n.score = 3 * 86400 RETURN n UNION RETURN n")
        self.assertEqual(p.locator('#adjustFields input').count(),0)
        p.fill('#rawCypher',"MATCH (n) WHERE n.name =~ 'a.*' RETURN n LIMIT $cap")
        self.assertEqual(p.locator('#adjustFields input').count(),0)
        p.fill('#rawCypher',"MATCH (n) WHERE n.name STARTS WITH 'A' AND n.score >= -3 RETURN n")
        self.assertEqual(p.get_by_label('n.name · line 1',exact=True).input_value(),'A')
        self.assertEqual(p.get_by_label('n.score · line 1',exact=True).input_value(),'-3')
        p.fill('#rawCypher',"MATCH (n) WHERE n.score = 3 RETURN n LIMIT 5 // trailing")
        limit=p.get_by_label('Result limit',exact=True)
        limit.fill('100001')
        limit.press('Enter')
        self.assertIn('100000',p.locator('#adjustStatus').inner_text())
        self.assertIn('LIMIT 5',p.evaluate('editor.text'))
        limit.fill('')
        limit.press('Enter')
        self.assertEqual(p.evaluate('editor.text'),"MATCH (n) WHERE n.score = 3 RETURN n  // trailing")

    def test_azure_creation_golden_round_trip(self):
        count=self.p.evaluate(r"""()=>{
          const matches=Object.keys(types).filter(k=>k.startsWith('AZ')&&filters(k).includes('created'));
          for(const kind of matches)for(const [filter,amount,unit,iso,operator] of [
              ['created','30','days','P30D','>='],['before','24','hours','PT24H','<'],
              ['created','6000','weeks','P42000D','>=']]){
            const state={version:1,at:1704067200,k:kind,mode:'Objects',join:'AND',r:[[filter,amount,unit]]};
            const expected="MATCH (n:"+kind+")\nWHERE (n.whencreated IS NOT NULL AND n.whencreated <> '' AND n.whencreated "+
               operator+" tostring(datetime() - duration('"+iso+"')))\nRETURN n";
            const body=compileState(state).body;
            if(body!==expected)throw Error(body);
            const plan=visualPlan(body);
            if(!plan.state || compileState(plan.state).body!==body)throw Error(kind+' '+plan.reason);
            const copy=body+'\n// cypherlicious:v1 '+JSON.stringify({v:1,at:state.at,k:kind,mode:state.mode,join:state.join,r:state.r});
            if(compileState(parseCopy(copy,verifiedState)).body!==body)throw Error('Legacy copy '+kind);
          }
          return matches.length;
        }""")
        self.assertEqual(count,4)

    def test_import_generated_path_wrappers_and_unwind(self):
        self.p.evaluate("""()=>{
          const samples=[
            ['MATCH p = shortestPath((a:Station)-[:CONNECTS*1..3]->(b:Station)) RETURN p','shortest'],
            ['MATCH p = allShortestPaths((a:Station)<-[:CONNECTS*..]-(b:Station)) RETURN p','all'],
            ['MATCH (a:Station)-[:CONNECTS*0..]->(b:Station) RETURN b','plain'],
            ["UNWIND ['alpha', 'beta'] AS x RETURN x",'literal'],
            ['UNWIND [-1, 2.5] AS x RETURN x','literal'],
            ['UNWIND [true, false] AS x RETURN x','literal'],
          ];
          for(const [text,kind] of samples){
            const plan=visualPlan(text);
            if(!plan.state?.adv)throw Error(plan.reason || 'Missing Advanced state');
            const part=plan.state.adv.parts[0];
            if((part.mode || part.src)!==kind)throw Error('Incorrect controls for '+text);
            const body=compileState(plan.state).body;
            if(!sameVisualTokens(visualTokens(text.replace('*..]','*]')),body))
              throw Error('Changed query '+body);
            restore(plan.state);
            parseCopy(copyPayload());
            if(query!==body)throw Error('Clipboard changed the query');
            const saved=validatedEntry({name:'Example',state:snapshot()});
            if(compileState(saved.state).body!==body)throw Error('Save changed the query');
          }
        }""")

    def test_multihop_match_card_and_backups(self):
        p = self.local_page()
        p.set_viewport_size(dict(width=320, height=800))
        text = ('MATCH p = (a:Station)-[r:CONNECTS*0..]->(b)<-[:SERVES]-(c:Station)\n'
                "WHERE c.name = 'old'\nRETURN p, r, b, c")
        p.click('#importQuery')
        p.fill('#paste', text)
        p.get_by_role('button',name='Open in Advanced builder',exact=True).click()
        self.assertEqual(p.evaluate('query'), text)
        self.assertEqual(p.evaluate('document.documentElement.scrollWidth'), 320)
        self.assertEqual(p.locator('#advBody select[aria-label=dir]').all_text_contents(),
                         ['→ outgoing← incoming— either'] * 2)
        p.locator('#advBody select[aria-label=dir]').nth(1).select_option('any')
        edited = text.replace('<-[:SERVES]-','-[:SERVES]-')
        self.assertEqual(p.evaluate('query'),edited)
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),text)
        p.click('#redo')
        self.assertEqual(p.evaluate('query'),edited)
        p.get_by_role('button',name='＋ Add hop',exact=True).press('Enter')
        self.assertEqual(p.locator('#advBody select[aria-label=dir]').count(),3)
        p.get_by_role('button',name='Remove last hop',exact=True).click()
        self.assertEqual(p.evaluate('query'),edited)
        p.click('#refTools')
        p.select_option('#renameFrom','c')
        p.fill('#renameTo','destination')
        p.click('#applyRename')
        self.assertEqual(p.evaluate('query'),edited.replace('(c:', '(destination:').replace('c.name','destination.name').replace(', c', ', destination'))
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),edited)
        self.assertEqual(p.evaluate('inspectImport(copyPayload()).kind'),'restore')
        p.evaluate('displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))))')
        self.assertEqual(p.evaluate('query'),edited)
        p.click('#save')
        p.fill('#saveName','Station pattern')
        p.locator('#content button').click()
        p.wait_for_selector('#modal', state='hidden')
        p.click('#saved')
        with p.expect_download() as download:
            p.get_by_role('button',name='Export JSON',exact=True).click()
        other = self.local_page()
        other.click('#saved')
        other.locator('#content input[type=file]').set_input_files(download.value.path())
        other.get_by_role('button',name='Append 1 valid entries',exact=True).click()
        other.get_by_role('button',name='Station pattern',exact=True).click()
        self.assertEqual(other.evaluate('query'),edited)

    def test_multihop_scope_and_pattern_shape(self):
        self.p.evaluate(r"""() => {
          const scoped = "MATCH (a)-[r:LINKS]->(b)-[s:SERVES]->(c) WHERE c.name = 'x' RETURN a, b, c, r, s";
          const parsed = visualPlan(scoped);
          check(parsed.state,'All bindings in the chain should be available');
          restore(parsed.state);
          check(advNames(0,true).join() === 'a,r,b,s,c','Keep names in pattern order');
          const bad = [
            scoped.replace('[s:SERVES]','[r:SERVES]'),
            scoped.replace('[s:SERVES]','[a:SERVES]'),
            scoped.replace('(c)','(r)'),
            'MATCH p = shortestPath((a)-[:LINKS]->(b)-[:LINKS]->(c)) RETURN p',
          ];
          for (const text of bad) check(!visualPlan(text).state,'Unsupported shape');
          const many = Array.from({length:20},(_,i)=>
            'MATCH ()-[:LINKS]->()-[:SERVES]->(node'+i+')').join('\n')+'\nRETURN node19';
          const plan = visualPlan(many);
          check(plan.state?.adv.parts.length === 20,'Twenty chain cards should compile');
          restore(plan.state);
          check(document.querySelectorAll('#stepFlow li').length===21,'Outline should show every card');
        }""")

    def test_import_multihop_and_unrepresentable_lists(self):
        self.p.evaluate("""()=>{
          const original='MATCH p = (a:Station)-[:CONNECTS]->(b)-[:CONNECTS]->(c) RETURN p';
          const plan=visualPlan(original);
          check(plan.state?.adv.parts[0].t==='chain','Expected a chain MATCH');
          check(sameVisualTokens(visualTokens(original),compileState(plan.state).body),'Chain changed the query');
          const longPattern = 'MATCH p = (a)'+'-[:CONNECTS]->()'.repeat(7)+' RETURN p';
          const rejected = visualPlan(longPattern);
          check(!rejected.state && rejected.reason.includes('up to 6') &&
            rejected.span.start===longPattern.lastIndexOf('-[:CONNECTS]'),'Show the first unsupported hop');
          for(const text of [
            "UNWIND ['alpha,beta'] AS x RETURN x",
            "UNWIND [' alpha '] AS x RETURN x",
            "UNWIND ['alpha', 2] AS x RETURN x",
            "UNWIND [] AS x RETURN x",
            'MATCH p = shortestPath((a)-[:CONNECTS]-(b)) RETURN p',
          ]){
            if(visualPlan(text).state)throw Error('Accepted '+text);
          }
        }""")

    def test_import_coverage(self):
        counts=self.p.evaluate("""()=>{
          const counts={basic:0,advanced:0,text:0,reports:0,duplicates:0};
          for(const [id,item] of Object.entries(reports)){
            const original=item.text, known=inspectImport(original);
            if(known.kind!=='report'||!(known.ids||[known.report.id]).includes(id))throw Error('Source '+id);
            counts.reports++;
            if(known.ids)counts.duplicates++;
            const fit=visualPlan(original);
            openReport(id);
            if(!fit.state){
              if(!fit.reason)throw Error('Fallback '+id);
              if(!$('convertReport').hidden && query===original &&
                  $('convertReport').textContent!=='Open partial editor')throw Error('Fallback button '+id);
              showEditor(importSource(original,id));
              if(query!==original)throw Error('Editor '+id);
              counts.text++;
              continue;
            }
            if(writeExamples[id])throw Error('Write example '+id);
            const body=compileState(fit.state).body;
            restore(fit.state);
            if(!query||query!==body)throw Error('Render '+id);
            const next=visualPlan(query);
            if(!next.state || compileState(next.state).body!==body)throw Error('Regenerate '+id);
            parseCopy(copyPayload());
            if(query!==body || reports[id].text!==original)throw Error('Clipboard '+id);
            counts[fit.state.adv?'advanced':'basic']++;
          }
          return counts;
        }""")
        self.assertEqual(counts,dict(basic=2,advanced=196,text=124,reports=322,duplicates=4))

    def test_visual_report_flow(self):
        p=self.p
        p.set_viewport_size(dict(width=375,height=800))
        p.evaluate("openReport('c902d3b4-1a75-4335-acd7-28246dab746d')")
        original=p.evaluate('query')
        self.assertIn('Advanced builder',p.inner_text('#convertReport'))
        p.click('#convertReport')
        self.assertTrue(p.is_visible('#advanced'))
        self.assertEqual(p.evaluate("advState.parts[0].where[1].op"),'BOOLEAN')
        self.assertIn('r.isacl',p.evaluate('query'))
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),375)
        p.click('#resumeText')
        self.assertEqual(p.input_value('#rawCypher'),original)
        p.fill('#rawCypher',"MATCH (v:User) RETURN v.name AS label")
        p.click('#checkEditor')
        p.click('#convertEditor')
        self.assertEqual(p.evaluate('advState.ret.items[0].as'),'label')
        p.click('#undo')
        self.assertEqual(p.input_value('#rawCypher'),"MATCH (v:User) RETURN v.name AS label")

    def test_typed_arithmetic_and_relative_dates(self):
        p = self.local_page()
        p.set_viewport_size(dict(width=320, height=800))
        text = ("MATCH (n:Item)\nWHERE (n.score > (n.baseline + 2) OR "
                "n.changed >= datetime().epochseconds - (30 * 86400))\nRETURN n")
        p.click('#importQuery')
        p.fill('#paste', text)
        p.get_by_role('button',name='Open in Advanced builder',exact=True).click()
        self.assertEqual(p.evaluate('query'),text)
        self.assertEqual(p.evaluate('document.documentElement.scrollWidth'),320)
        p.get_by_role('textbox',name='Right operand',exact=True).fill('4')
        changed = text.replace('+ 2','+ 4')
        self.assertEqual(p.evaluate('query'),changed)
        p.click('#refTools')
        p.select_option('#renameFrom','n')
        p.fill('#renameTo','item')
        p.click('#applyRename')
        self.assertEqual(p.evaluate('query'),changed.replace('(n:', '(item:').replace('n.','item.').replace('RETURN n','RETURN item'))
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),changed)
        self.assertTrue(p.evaluate("""() => {
          const previous = query, copy = copyPayload();
          restore(inspectImport(copy).state);
          const saved = validatedEntry({name:'Typed comparison',state:snapshot(),body:previous});
          displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))));
          return query === previous && compileState(stateForSavedQuery(saved)).body === previous;
        }"""))
        p.get_by_role('textbox',name='Right operand',exact=True).fill('4 OR true')
        self.assertTrue(p.is_disabled('#copy'))

    def test_grouped_partial_filters_and_expression_fallbacks(self):
        p = self.p
        text = ("// annotations stay\nMATCH (n:Item)\n"
                "WHERE (n.name = 'old' OR NOT (n.score >= -2 AND coalesce(n.count, 0) > 3)) "
                "AND coalesce(n.other, 0) > 1\nRETURN n.score + 1")
        p.click('#importQuery')
        p.fill('#paste',text)
        p.get_by_role('button',name='Open partial editor').click()
        inputs = p.locator('#partialCards input')
        self.assertEqual(inputs.count(),2)
        inputs.nth(1).fill('-5')
        inputs.nth(1).press('Enter')
        self.assertEqual(p.evaluate('query'),text.replace('-2','-5'))
        self.assertEqual(''.join(p.locator('#partialCards pre').all_text_contents()),p.evaluate('query'))
        p.evaluate("""() => {
          for (const expression of ['missing.value + 1', 'n.value + 1 * 2', "'a' + 'b'", '(n.value + 1) * 2']) {
            check(!visualPlan('MATCH (n:Item) WHERE n.score > '+expression+' RETURN n').state,'Unproven arithmetic must stay in text');
          }
          for (const op of ['+','-','*','/','%']) {
            const query = 'MATCH (n:Item) WHERE n.score > n.baseline '+op+' 2 RETURN n';
            const plan = visualPlan(query);
            check(plan.state && sameVisualTokens(visualTokens(query),compileState(plan.state).body),'Supported operation should round-trip');
          }
          const outside = "MATCH (n:Item) WHERE n.score > f((n.name = 'x' AND n.score = 1)) RETURN n";
          check(!partialVisualPlan(outside),'Keep function arguments opaque');
        }""")

    def test_partial_editor_source_and_recovery(self):
        p = self.local_page()
        p.set_viewport_size(dict(width=320, height=800))
        query = ('// keep this comment\r\nMATCH (n:Item)\r\n'
                 'WHERE n.name = "old" AND coalesce(n.score, 0) > 3\r\n'
                 'RETURN n.name, toString(n.score + 1) AS score;  \r\n')
        p.click('#importQuery')
        p.locator('#content input[type=file]').set_input_files({
            'name': 'partial.cypher', 'mimeType': 'text/plain', 'buffer': query.encode(),
        })
        p.get_by_role('button', name='Open partial editor').click()
        cards = p.locator('#partialCards')
        self.assertEqual(''.join(cards.locator('pre').all_text_contents()), query)
        self.assertEqual(cards.locator('input').count(), 1)
        self.assertEqual(p.evaluate('document.documentElement.scrollWidth'), 320)
        p.get_by_role('button', name='Select RETURN and result clauses in query text').click()
        self.assertTrue(p.locator('#rawCypher').evaluate(
            'e => e.value.slice(e.selectionStart,e.selectionEnd).startsWith("RETURN")'))
        field = cards.locator('input')
        field.fill('new "value"')
        field.press('Enter')
        edited = query.replace('"old"', '"new \\"value\\""')
        self.assertEqual(p.evaluate('query'), edited)
        p.click('#undo')
        self.assertEqual(p.evaluate('query'), query)
        p.click('#redo')
        self.assertEqual(p.evaluate('query'), edited)
        p.click('#textBack')
        p.click('#resumeText')
        self.assertEqual(p.evaluate('query'), edited)
        p.evaluate('displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))))')
        self.assertEqual(p.evaluate('query'), edited)
        p.click('#save')
        p.fill('#saveName','Partial copy')
        p.locator('#content button').click()
        p.wait_for_selector('#modal', state='hidden')
        p.click('#saved')
        with p.expect_download() as download:
            p.get_by_role('button',name='Export JSON',exact=True).click()
        other = self.local_page()
        other.click('#saved')
        other.locator('#content input[type=file]').set_input_files(download.value.path())
        other.get_by_role('button',name='Append 1 valid entries').click()
        other.get_by_role('button',name='Partial copy',exact=True).click()
        self.assertEqual(other.evaluate('query'), edited)
        self.assertEqual(other.evaluate('editor.original'), query)
        other.click('#checkEditor')
        other.get_by_role('button', name='Open partial editor').click()
        self.assertEqual(other.locator('#partialCards input').input_value(), 'new "value"')

    def test_partial_editor_falls_back_when_scope_is_uncertain(self):
        self.p.evaluate("""() => {
          const samples = [
            "MATCH (n) WHERE unknown.name = 'old' RETURN n + 1",
            "MATCH (n) WHERE n.name = 'old' WITH n RETURN n",
            "MATCH (n) WHERE n.name = 'old' RETURN n UNION MATCH (m) RETURN m",
            "MATCH (n) WHERE n.name = 'old' RETURN n; RETURN 2",
            "MATCH (n) WHERE n.name = 'old' RETURN (n",
            "MATCH (n)"+"-[:LINKS]->()".repeat(7)+"-[:LINKS]->(m) WHERE m.name = 'old' RETURN m",
            "MATCH (n) WHERE n.name = 'old' RETURN n // cypherlicious:adv1 {}",
            "MATCH (n) WHERE n.name = 'old' RETURN n /*",
            "MATCH (n) WHERE n.name = 'old' RETURN COLLECT { MATCH (m) RETURN m }",
            "MATCH (n) WHERE n.name = 'old' " + ['S','ET'].join('') + " n.x = 1 RETURN n",
          ];
          for (const sample of samples) check(!partialVisualPlan(sample),'Unexpected partial controls');
          const full = "MATCH (n:User) WHERE n.name = 'old' RETURN n";
          check(inspectImport(full).kind === 'visual','Full conversion should take precedence');
          const source = "MATCH (n:Item) WHERE n.name STARTS WITH 'a' " +
            "AND coalesce(n.score, 0) > 3 AND n.score >= -2 RETURN n.score + 2 ORDER BY n.score LIMIT 5";
          const plan = partialVisualPlan(source);
          check(plan?.values.length === 2,'Both editable fields should be found');
          check(plan.values[0].value === 'a' && plan.values[1].value === '-2','Use exact scalar values');
        }""")

    def test_visual_import_integrity(self):
        p=self.p
        raw=("match (x:User) optional match (x)-[e]->(y:Group) "
             "where (x.name = 'A // B' or (x.name = 'C' and x.enabled = true)) "
             "return y.name as second, x.name as first order by second desc limit 9;")
        p.click('#importQuery')
        p.fill('#paste',raw)
        self.assertIn('Advanced builder',p.inner_text('#importFit'))
        p.click('#applyImport')
        self.assertTrue(p.evaluate("advState.parts[1].opt"))
        self.assertIn("WHERE (x.name = 'A // B' OR (x.name = 'C' AND x.enabled = true))",p.evaluate('query'))
        self.assertIn('RETURN y.name AS second, x.name AS first',p.evaluate('query'))
        p.click('#resumeText')
        self.assertEqual(p.input_value('#rawCypher'),raw)
        p.click('#importQuery')
        p.fill('#paste','MATCH (n:Computer) RETURN n LIMIT 8')
        self.assertIn('Basic builder',p.inner_text('#importFit'))
        p.click('#applyImport')
        self.assertTrue(p.is_visible('#modal'))
        self.assertEqual(p.evaluate('editor.text'),raw)
        p.once('dialog',lambda d:d.accept())
        p.click('#applyImport')
        self.assertEqual(p.input_value('#cap'),'8')
        p.click('#undo')
        self.assertEqual(p.input_value('#rawCypher'),raw)

    def test_import_fallback_and_restore(self):
        p=self.p
        p.fill('#cap','17')
        payload=p.evaluate('copyPayload()')
        before=p.evaluate('encodeDraft(currentDraft)')
        p.click('#importQuery')
        for raw in ['MATCH (n:User) RETURN n UNION RETURN n',
                    'MATCH (n:User) RETURN n; RETURN 2',
                    "MATCH (n:User) WHERE n.name = 'unfinished RETURN n",
                    'MATCH (n:User) RETURN missing',
                    'MATCH (n:User) RETURN n AS first, n AS first',
                    payload.replace('LIMIT 17','LIMIT 18'),
                    '// keep my notes\nMATCH (n:User) RETURN n']:
            p.fill('#paste',raw)
            self.assertIn('Text only',p.inner_text('#importFit'))
            self.assertTrue(p.is_hidden('#applyImport'))
            self.assertEqual(p.evaluate('encodeDraft(currentDraft)'),before)
        p.click('#pasteEditor')
        self.assertEqual(p.input_value('#rawCypher'),raw)
        p.click('#importQuery')
        p.fill('#paste',payload)
        self.assertIn('Verified restore',p.inner_text('#importFit'))
        p.click('#applyImport')
        self.assertEqual(p.input_value('#cap'),'17')
        self.assertEqual(p.evaluate('editor.text'),raw)

    def test_duplicate_sources_and_aliases(self):
        p=self.p
        selected=p.evaluate("""()=>{
          for(const item of Object.values(reports)){
            const match=inspectImport(item.text);
            if(match.ids)return [item.text,match.ids[1]];
          }
        }""")
        p.click('#importQuery')
        p.fill('#paste',selected[0])
        self.assertTrue(p.is_disabled('#applyImport'))
        p.select_option('#importSources',selected[1])
        p.click('#applyImport')
        self.assertEqual(p.evaluate('activeReport'),selected[1])
        self.assertTrue(p.evaluate("""()=>{
          const samples=[
            ["MATCH (x:User) RETURN count(*) AS custom","count(*) AS custom"],
            ["MATCH (x:User) WITH x AS y RETURN y AS Result","RETURN y AS Result"],
            ["MATCH (x:User) RETURN x.name AS Z, x.name AS z","Z, x.name AS z"],
            ["MATCH (a:User) WHERE a.name = 'a, b' RETURN a","'a, b'"]
          ];
          return samples.every(([raw,expected])=>{
            const plan=visualPlan(raw);
            return plan.state && compileState(plan.state).body.includes(expected);
          })
        }"""))


    def test_version_review(self):
        p=self.p
        p.click('#openText')
        source='match (n:Computer) return n limit 7;'
        p.fill('#rawCypher',source)
        p.click('#checkEditor')
        self.assertIn('First difference',p.inner_text('#editorDiff'))
        p.click('#convertEditor')
        p.fill('#cap','42')
        p.click('#toText')
        self.assertIn('LIMIT 42',p.inner_text('#content'))
        p.get_by_role('button',name='Cancel',exact=True).click()
        self.assertEqual(p.evaluate('editor.text'),source)
        p.click('#toText')
        p.click('#confirmText')
        self.assertIn('LIMIT 42',p.input_value('#rawCypher'))
        p.evaluate('displayDraft(validateDraft(JSON.parse(encodeDraft(currentDraft))))')
        p.click('#alternateText')
        p.click('#confirmText')
        self.assertEqual(p.input_value('#rawCypher'),source)
        p.click('#undo')
        self.assertIn('LIMIT 42',p.input_value('#rawCypher'))
        self.assertTrue(p.evaluate("!JSON.stringify(snapshot()).includes('alternate')"))

    def test_editor_lexical_preview(self):
        self.p.evaluate(r"""() => {
          const check = (condition, name) => {if (!condition) throw Error(name)};
          for (const {text} of Object.values(reports)) {
            const out = document.createElement('div');
            highlight(out,text);
            check(out.textContent === text,'preview preserves source');
            check(cypherTokens(text).map(t=>t.text).join('') === text,'lossless tokens');
          }
          const query = "OPTIONAL\nMATCH (n) /* RETURN ] */ RETURN n.count, `MATCH`, -1.5e-2, 'CREATE'";
          const out = document.createElement('div');
          highlight(out,query);
          check([...out.querySelectorAll('em')].map(e=>e.textContent).join(' ') === 'OPTIONAL MATCH RETURN','keyword context');
          check(out.querySelector('i').textContent === '1.5e-2','decimal exponent');
          check(syntaxHint(query) === '', 'opaque comment and quotes');
          check(syntaxHint('RETURN /*') === 'Unclosed block comment','unfinished comment');
          check(!editorWriteWarning(significantTokens(cypherTokens(query))), 'literal warning');
          check(!editorWriteWarning(significantTokens(cypherTokens('RETURN n./* comment */set'))), 'property warning');
          check(editorWriteWarning(significantTokens(cypherTokens('MATCH (n) DELETE n'))), 'actual warning');
        }""")

    def test_editor_context_completion(self):
        p = self.p
        p.evaluate("""() => {
          const hits = text => editorCompletions(text,text.length)?.hits || [];
          if(!hits('MATCH (n:Us').includes('User')) throw Error('label');
          const edge = Object.keys(catalogue.edges)[0];
          if(!hits('MATCH (n)-[:'+edge).includes(edge)) throw Error('relationship');
          if(!hits('MATCH (n:User) RETURN n.na').includes('name')) throw Error('property');
          if(!hits('MATCH (abc:User) WITH abc AS xyz RETURN x').includes('xyz')) throw Error('projection scope');
          if(hits('MATCH (abc:User) WITH abc AS xyz RETURN a').includes('abc')) throw Error('stale variable');
          if(hits("RETURN 'RET").length || hits('RETURN 1 // RET').length) throw Error('opaque token');
        }""")
        p.set_viewport_size(dict(width=320,height=700))
        p.click('#openText')
        p.locator('#rawCypher').press_sequentially('RET')
        self.assertIn('RETURN',p.locator('#wordOptions').inner_text())
        p.keyboard.press('Escape')
        self.assertEqual(p.locator('#wordOptions button').count(),0)
        p.keyboard.press('Control+Space')
        p.keyboard.press('ArrowDown')
        p.keyboard.press('Enter')
        self.assertEqual(p.input_value('#rawCypher'),'RETURN')
        self.assertLessEqual(p.evaluate("document.documentElement.scrollWidth"),320)
        p.fill('#rawCypher','RETURN n.na')
        p.click('#suggestText')
        p.get_by_role('button',name='name',exact=True).click()
        self.assertEqual(p.input_value('#rawCypher'),'RETURN n.name')

    def test_editor_builder_advisories(self):
        self.p.evaluate("""() => {
          const check = (condition, name) => {if (!condition) throw Error(name)};
          const a = advDefault();
          a.parts[0].a.label = '';
          a.parts[0].a.tz = false;
          let result = compileAdv(a);
          check(result.body === 'MATCH (n)\\nRETURN n','unchanged body');
          check(result.note.includes('adding a label') && result.note.includes('final LIMIT'),'unlabelled and unlimited');
          a.parts[0].a.label = 'User';
          a.ret.limit = '12';
          result = compileAdv(a);
          check(result.body === 'MATCH (n:User)\\nRETURN n\\nLIMIT 12','bounded body');
          check(!result.note.includes('adding a label') && !result.note.includes('final LIMIT'),'bounded and labelled');
          a.ret.limit = '';
          a.ret.items = [advItem('n','count')];
          check(!compileAdv(a).note.includes('final LIMIT'),'aggregate');
          const path = a.parts[0];
          path.bind = 'p';
          path.b = advNode('g','Group');
          path.rel = {v:'',types:'MemberOf',dir:'out',len:'range',min:'1',max:''};
          a.ret.items = [advItem('p')];
          for (const mode of ['plain','shortest','all']) {
            path.mode = mode;
            path.rel.max = '';
            const unbounded = compileAdv(a);
            check(unbounded.body.includes('*1..]') && unbounded.note.includes('Without an upper bound'),'unbounded '+mode);
            path.rel.max = '3';
            const bounded = compileAdv(a);
            check(bounded.body.includes('*1..3]') && !bounded.note.includes('Without an upper bound'),'bounded '+mode);
          }
        }""")

    def test_search_directions_and_wrap(self):
        p = self.p
        p.set_viewport_size(dict(width=320, height=800))
        p.click('#openText')
        p.click('#textTools summary')
        raw = p.locator('#rawCypher')
        source = "RETURN 'One', 'one', 'ONE'"
        raw.fill(source)
        p.fill('#findText', 'one')
        p.check('#ignoreCase')
        raw.evaluate('field => field.setSelectionRange(0, 0)')
        p.locator('#findText').press('Shift+Enter')
        self.assertEqual(raw.evaluate('field => field.selectionStart'), source.index('ONE'))
        self.assertEqual(p.text_content('#toolMessage'), 'Match 3 of 3.')
        p.click('#nextText')
        self.assertEqual(raw.evaluate('field => field.selectionStart'), source.index('One'))
        self.assertEqual(p.text_content('#toolMessage'), 'Match 1 of 3.')
        p.locator('#findText').press('Enter')
        self.assertEqual(raw.evaluate('field => field.selectionStart'), source.index('one'))
        p.click('#prevText')
        p.fill('#replacement', 'first')
        p.click('#replaceText')
        self.assertEqual(raw.input_value(), "RETURN 'first', 'one', 'ONE'")
        p.fill('#findText', 'missing')
        p.click('#prevText')
        self.assertEqual(p.text_content('#toolMessage'), '0 matches')
        self.assertEqual(p.evaluate('document.documentElement.scrollWidth'), 320)

    def test_type_existing_closer(self):
        p = self.p
        p.click('#openText')
        p.click('#textTools summary')
        raw = p.locator('#rawCypher')

        def type_at(text, position, typed):
            raw.fill(text)
            raw.evaluate('(field, position) => field.setSelectionRange(position, position)', position)
            p.keyboard.type(typed)
            return raw.input_value()

        self.assertEqual(type_at('RETURN (1)', 9, ')'), 'RETURN (1))')
        p.check('#pairCypher')
        self.assertEqual(type_at('RETURN (1)', 9, ');'), 'RETURN (1);')
        self.assertEqual(type_at('RETURN [1]', 9, ']'), 'RETURN [1]')
        self.assertEqual(type_at('RETURN {x: 1}', 12, '}'), 'RETURN {x: 1}')
        self.assertEqual(type_at("RETURN 'x)'", 9, ')'), "RETURN 'x))'")

    def test_legacy_advanced_save_and_copy_reopen(self):
        self.p.evaluate(r"""() => {
          const state = advDefault();
          state.parts[0].where = [{...advCond('n'),prop:'name',val:'before\tafter'}];
          const collision = advDefault();
          collision.parts[0].rel = {v:'n',types:'RELATED',dir:'out',len:'one',min:'',max:''};
          collision.parts[0].b = advNode('m','Item');
          for (const [adv, expected] of [
            [state, "MATCH (n:User)\nWHERE n.name = 'before\tafter'\nRETURN n"],
            [collision, "MATCH (n:User)-[n:RELATED]->(m:Item)\nRETURN n"],
          ]) {
            const saved = {name:'3.8.2 fixture',state:{version:3,at:1,adv}};
            storeKit.setItem(key,JSON.stringify([saved]));
            check(readSaved().length===1 && !damage,'Legacy save should remain visible');
            restore(saved.state);
            check(query===expected,'Legacy save must reopen with the same Cypher');
            const plan = inspectImport(copyPayload());
            check(plan.kind==='restore' && compileState(plan.state).body===expected,
              'Legacy editable copy must reopen with the same Cypher');
          }
        }""")

    def test_find_replace_all_and_navigation(self):
        p=self.p
        p.click('#openText')
        p.fill('#rawCypher','MATCH (n)\nRETURN n.Name, n.name')
        p.click('#textTools summary')
        p.fill('#findText','NAME')
        p.check('#ignoreCase')
        self.assertIn('2 matches',p.text_content('#toolMessage'))
        p.fill('#replacement','label')
        p.click('#replaceAllText')
        self.assertEqual(p.input_value('#rawCypher'),'MATCH (n)\nRETURN n.label, n.label')
        p.click('#undo')
        self.assertEqual(p.input_value('#rawCypher'),'MATCH (n)\nRETURN n.Name, n.name')
        p.fill('#goLineNumber','2')
        p.click('#goLine')
        self.assertIn('Line 2',p.text_content('#cursorPos'))
        p.fill('#findText','.')
        self.assertIn('2 matches',p.text_content('#toolMessage'))
        p.focus('#rawCypher')
        p.keyboard.press('Control+a')
        p.keyboard.press('Control+/')
        self.assertIn('// MATCH (n)',p.input_value('#rawCypher'))
        p.keyboard.press('Control+/')
        self.assertEqual(p.input_value('#rawCypher'),'MATCH (n)\nRETURN n.Name, n.name')

    def test_editor_diagnostics_and_pairing(self):
        p=self.p
        p.click('#openText')
        src='MATCH (n:UnknownLocalLabel)-[r:UnknownLocalEdge*]->(m) RETURN n'
        p.fill('#rawCypher',src)
        notes=p.locator('#editorDiagnostics')
        for message in ('Node label','Relationship type','Unbounded','Consider LIMIT'):
            self.assertIn(message,notes.inner_text())
        notes.get_by_role('button',name=re.compile('Node label')).click()
        self.assertEqual(p.eval_on_selector('#rawCypher', 'e=>e.value.slice(e.selectionStart,e.selectionEnd)'), 'UnknownLocalLabel')
        p.fill('#rawCypher','MATCH (n) WITH n AS m RETURN n.name LIMIT 3')
        self.assertIn('after WITH',notes.inner_text())
        p.fill('#rawCypher','MATCH (n) WITH n AS m RETURN m.name LIMIT 3')
        self.assertTrue(notes.is_hidden())
        p.fill('#rawCypher','MATCH (n)')
        self.assertIn('No top-level RETURN',notes.inner_text())
        p.fill('#rawCypher','MATCH (n) RETURN n LIMIT $cap')
        self.assertIn('uses an expression',notes.inner_text())
        p.fill('#rawCypher',"RETURN 'MATCH (n:Unknown)' AS sample LIMIT 1")
        self.assertTrue(notes.is_hidden())
        p.fill('#rawCypher','')
        p.click('#textTools summary')
        p.check('#pairCypher')
        p.locator('#rawCypher').press_sequentially('(')
        self.assertEqual(p.input_value('#rawCypher'),'()')
        self.assertEqual(p.eval_on_selector('#rawCypher','e=>e.selectionStart'),1)
        p.fill('#rawCypher','')
        p.select_option('#querySnippet','count')
        p.click('#insertSnippet')
        self.assertIn('RETURN count(n)',p.input_value('#rawCypher'))
        p.click('#undo')
        self.assertEqual(p.input_value('#rawCypher'),'')

    def test_editor_tools(self):
        p=self.p
        p.click('#openText')
        p.click('#expandText')
        p.click('#textTools summary')
        p.fill('#rawCypher','RET')
        p.click('#suggestText')
        p.locator('#wordOptions button').first.click()
        self.assertEqual(p.input_value('#rawCypher'),'RETURN')
        p.fill('#rawCypher',"RETURN 'abc'\n// example")
        p.fill('#findText','abc')
        p.fill('#replacement','xyz')
        p.click('#nextText')
        p.click('#replaceText')
        self.assertIn('xyz',p.input_value('#rawCypher'))
        p.focus('#rawCypher')
        p.keyboard.press('Control+a')
        p.click('#indentText')
        self.assertEqual(p.input_value('#rawCypher'),"  RETURN 'xyz'\n  // example")
        p.click('#outdentText')
        self.assertEqual(p.input_value('#rawCypher'),"RETURN 'xyz'\n// example")
        p.fill('#rawCypher',"RETURN '(' // ]")
        self.assertEqual(p.text_content('#syntaxHint'),'')
        p.fill('#rawCypher','RETURN (')
        self.assertIn('Missing',p.inner_text('#syntaxHint'))
        p.click('#focusUndo')
        self.assertEqual(p.get_attribute('#expandText','aria-pressed'),'true')
        for w,h in [(320,640),(640,320),(375,700),(768,1024)]:
            p.set_viewport_size(dict(width=w,height=h))
            self.assertLessEqual(p.evaluate("document.getElementById('textWorkspace').scrollWidth"),w)
        p.keyboard.press('Escape')
        self.assertEqual(p.get_attribute('#expandText','aria-pressed'),'false')
        self.assertFalse(p.evaluate("document.getElementById('undo').inert || !!document.querySelector('[inert]')"))

    def test_review_rename(self):
        p=self.p
        p.evaluate("""()=>{const a=advDefault();
          a.parts[0].where=[{group:true,join:'AND',where:[{...advCond('n'),prop:'name',val:'n'}]}];
          a.ret.items=[advItem('n.name','','label')];openAdv(a)}""")
        original=p.evaluate('query')
        p.click('#refTools')
        p.fill('#renameTo','label')
        self.assertTrue(p.is_disabled('#applyRename'))
        p.fill('#renameTo','person')
        self.assertIn('person.name',p.inner_text('#renameChanges'))
        self.assertEqual(p.evaluate('query'),original)
        p.click('#applyRename')
        self.assertIn("person.name = 'n'",p.evaluate('query'))
        self.assertIn('RETURN person.name AS label',p.evaluate('query'))
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),original)
        p.get_by_role('button',name='WITH',exact=True).click()
        before=p.evaluate('query')
        p.click('#refTools')
        self.assertIn('needs correction',p.inner_text('#moveChanges'))
        self.assertEqual(p.evaluate('query'),before)
        p.click('#applyMove')
        self.assertTrue(p.is_disabled('#copy'))
        p.click('#undo')
        self.assertEqual(p.evaluate('query'),before)

    def test_timestamp_boundary(self):
        p=self.p
        p.select_option('#kind','Computer')
        p.click('#date60')
        self.assertTrue(p.evaluate("""async()=>{
          let t=1800000000000, copied='';
          const original=Date.now;
          Date.now=()=>{t+=1000;return t};
          Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>{copied=text}}});
          try{
            await copyQuery($('copy'),false);
            const state=JSON.parse(copied.split('// cypherlicious:v1 ')[1]);
            return copied.startsWith(query+'\\n') && $('preview').textContent===query &&
              $('dateAt').textContent.includes(new Date(state.at*1000).toISOString()) &&
              query.includes(String(state.at-60*86400));
          }finally{Date.now=original}
        }"""))

    def test_reviewed_descriptions(self):
        p=self.p
        self.assertEqual(p.evaluate('Object.entries(reports).filter(([id,x])=>!x.summary&&!reviewNotes[id]).length'),112)
        self.assertTrue(p.evaluate("""()=>{
          const id=favourites[180][4];
          libraryDetails(favourites[180],null);
          const info=$('content').innerText;
          return info.includes('Numeric LIMIT values') && info.includes('1000') && info.includes('Revision') && info.includes(id) && info.includes(reviewNotes[id]);
        }"""))
        self.assertTrue(p.evaluate("""()=>{
          for(const id of Object.keys(writeExamples)){
            const row=favourites.find(x=>x[4]===id);libraryDetails(row,null);
            if(!$('content').innerText.includes('Warning'))return false;
            $('modal').close();openReport(id);
            if(!$('convertReport').hidden||$('writeWarning').hidden)return false;
            showEditor(importSource(reports[id].text,id));
            if($('editorWarning').hidden)return false;
          }
          return true;
        }"""))

    def test_round_trip_boundary_values(self):
        p=self.p
        self.assertTrue(p.evaluate(r"""()=>{
          const id=available('User').find(k=>edges[k].open);
          load('User',[[id,'']],'Paths');
          const body=query, payload=copyPayload();
          parseCopy(payload.replace('cypherlicious:v1','querykit:v1'));
          if(!body || body!==query)return false;
          const previous=encodeDraft(currentDraft);
          try{parseCopy('RETURN 2\\n'+payload);return false}catch{}
          if(encodeDraft(currentDraft)!==previous)return false;
          const a=advDefault();
          a.parts[0].where=[{...advCond('n'),prop:'name',val:"O'Brien\\\\例"}];
          a.ret.items[0].as='column'+'a'.repeat(260);
          openAdv(a);
          const orig=query;
          parseCopy(copyPayload());
          return !!orig && query===orig && !visualPlan('MATCH (n:User) RETURN n AS `custom name`').state;
        }"""))


    def test_compatibility_comparison(self):
        p=self.p
        self.assertEqual(p.evaluate("""()=>{
          const c=compatibilityCases.find(t=>t.id==='order');
          const compare=(rows,columns=c.columns)=>compareObservation(c,{columns,rows});
          return [compare(c.rows),compare(c.rows,['other']),compare([[3]]),
            compare([[1],[2],[3],[3]]),compare([['3'],[3],[2],[1]]),
            compare([[5],[3],[2],[1]]),compareObservation(compatibilityCases[4],{columns:['item'],rows:[]})];
        }"""),['Matches expected rows','Column mismatch','Row count mismatch','Order mismatch','Type mismatch','Value mismatch','Matches expected empty result'])
        self.assertTrue(p.evaluate("""()=>{
          const run=newRun();
          const record=t=>run.entries[t.id]={status:'Observed rows',input:JSON.stringify({columns:t.columns,rows:t.rows})};
          const path=compatibilityCases.find(x=>x.id==='path');
          record(path);
          if(assessCase(run,path).status!=='Fixture control pending')return false;
          for(const t of compatibilityCases)record(t);
          if(!compatibilityCases.every(t=>assessCase(run,t).status.startsWith('Matches expected')))return false;
          for(const status of evidenceStates.slice(2)){
            run.entries.path={status,input:'invalid'};
            if(assessCase(run,path).status!==status)return false;
          }
          return true;
        }"""))

    def test_compatibility_records(self):
        import json
        p=self.p
        p.click('#builderRef')
        p.get_by_text('Compatibility checks',exact=True).click()
        p.fill('#check-version','Example 1')
        p.fill('#check-surface','Explore, read only')
        p.fill('#check-date','2026-01-15')
        p.select_option('#check-backend','PostgreSQL')
        p.select_option('#checkStatus','Observed rows')
        p.fill('#checkRows','bad json')
        self.assertIn('valid JSON',p.inner_text('#content'))
        p.fill('#checkRows','{"columns":["folded"],"rows":[["mixed"]]}')
        self.assertIn('Matches expected rows',p.inner_text('#content'))
        p.select_option('#checkEdition','Enterprise')
        self.assertEqual(p.input_value('#check-version'),'')
        self.assertEqual(p.input_value('#checkStatus'),'Untested')
        p.select_option('#checkStatus','Unsupported syntax')
        p.select_option('#checkEdition','CE')
        self.assertEqual(p.input_value('#check-version'),'Example 1')
        self.assertEqual(p.input_value('#checkStatus'),'Observed rows')
        with p.expect_download() as save:
            p.get_by_text('Export observations',exact=True).click()
        record=json.loads(save.value.path().read_text())
        self.assertEqual(record['edition'],'CE')
        self.assertEqual(record['backend'],'PostgreSQL')
        self.assertEqual(record['tests'][0]['actual']['rows'],[['mixed']])
        self.assertEqual(sum(t['status']=='Untested' for t in record['tests']),9)
        self.assertNotIn('Unsupported syntax',str(record))
        p.click('#modal form button')
        p.click('#builderRef')
        p.get_by_text('Compatibility checks',exact=True).click()
        self.assertEqual(p.input_value('#check-version'),'Example 1')

    def test_compatibility_pack(self):
        import json
        p=self.p
        draft=p.evaluate('encodeDraft(currentDraft)')
        p.evaluate("""()=>{window.open=()=>{throw Error('No launches')};
          Object.defineProperty(navigator,'clipboard',{value:{writeText:async()=>{throw Error('Denied')}}})}""")
        p.click('#builderRef')
        p.get_by_text('Compatibility checks',exact=True).click()
        with p.expect_download() as save:
            p.get_by_text('Download test pack',exact=True).click()
        pack=json.loads(save.value.path().read_text())
        self.assertEqual(pack['fixtureRevision'],'cypherlicious-synthetic-1')
        self.assertEqual(len(set(t['id'] for t in pack['tests'])),10)
        self.assertEqual(sum(bool(t.get('graph')) for t in pack['tests']),4)
        for t in pack['tests']:
            self.assertNotRegex(t['query'],r'(?i)\b(CREATE|DELETE|SET|CALL|REMOVE|DROP|MERGE|FOREACH|LOAD)\b|;')
            self.assertIn('RETURN',t['query'])
            self.assertTrue(all(len(row)==len(t['columns']) for row in t['rows']))
        p.select_option('#checkCase','path')
        p.get_by_text('Copy test query',exact=True).click()
        self.assertEqual(p.input_value('.manualCopy'),pack['tests'][-1]['query'])
        self.assertEqual(p.evaluate('encodeDraft(currentDraft)'),draft)
        for w in [320,375,768,1280]:
            p.set_viewport_size(dict(width=w,height=650))
            self.assertTrue(p.evaluate("document.getElementById('modal').scrollWidth<=document.getElementById('modal').clientWidth+1"))

    def test_compatibility_schema(self):
        p=self.p
        p.click('#builderRef')
        p.get_by_text('Compatibility checks',exact=True).click()
        p.get_by_text('Compare OpenGraph names offline',exact=True).click()
        p.fill('#checkSchema','{"nodeKinds":["User","ExampleKind","User"],"relationshipKinds":["MemberOf","<img>"]}')
        p.get_by_text('Compare names',exact=True).click()
        self.assertIn('1 known locally, 1 unknown',p.inner_text('#content'))
        self.assertIn('Deployment coverage unknown',p.inner_text('#content'))
        self.assertEqual(p.locator('#content img').count(),0)
        p.fill('#checkSchema','{"meta":{},"data":[]}')
        p.get_by_text('Compare names',exact=True).click()
        self.assertIn('Collector JSON',p.inner_text('#content'))


    def test_synthetic_expectations(self):
        from datetime import datetime, timezone
        pack=self.p.evaluate('({tests:compatibilityCases,graph:fixtureGraph})')
        tests={x['id']:x for x in pack['tests']}
        users=sorted([x for x in pack['graph']['nodes'] if x['label']=='User'],key=lambda x:x['name'])
        cutoff=int(datetime(2024,1,1,tzinfo=timezone.utc).timestamp())
        edge,=pack['graph']['edges']
        self.assertIn(edge['from'],[x['name'] for x in users])
        self.assertIn(edge['to'],[x['name'] for x in pack['graph']['nodes'] if x['label']=='Group'])
        rows={
          'case':[['MiXeD'.lower()]],
          'order':[[x] for x in sorted([3,1,3,2],reverse=True)],
          'distinct':[[len(set(['Ada','Sam','Ada','Kim']))]],
          'null':[[None]],
          'empty':[[x] for x in [1,2] if x>2],
          'date':[[cutoff]],
          'control':[[u['name'],u['whencreated']] for u in users],
          'absence':[[u['name']] for u in users if 'description' not in u],
          'cutoff':[[u['name']] for u in users if u['whencreated']>=cutoff],
          'path':[[edge['from'],edge['type'],edge['to'],1]]
        }
        self.assertEqual({k:v['rows'] for k,v in tests.items()},rows)
        for t in tests.values():
            self.assertTrue(all(len(r)==len(t['columns']) for r in t['rows']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
