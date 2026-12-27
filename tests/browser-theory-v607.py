from pathlib import Path
import math,re,csv,sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
# Expected answers independently computed from displayed conditions; zero-based option position or string.
keys={'algebra1':[2,1,2,3,'12','24',1,0,0,0,0,0,'-7','-42','40','17','7',0,0,'1700'],'algebra2':[1,1,0,1,0],'algebra3':[0,1,0,1,1,0,0,1],'geometry1':[1,0,0,1,0,0,1,3,1,'180°','52',0,'42°','90',1,1,1,0,'180',1],'geometry3':[0,1,0,1,0,0,0,1,2,0],'geometry4':[0,1,0],'geometry5':[0,1,0,1,0]}
trainer=[0,1,2,0,2,'112','74°',1,0,2,'63','75']
angles=['20','5','42°','90','100°','8','15','7','5','2','sqrt(12)']
circle=[7*math.pi,25*math.pi,2*math.pi,15*math.pi,50*(math.pi/3-math.sqrt(3)/2),8*(5*math.pi/3+math.sqrt(3)/2)]
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for name in list(keys)+['geometry3-angles','geometry13','geometry2']:
  for w in [390,1280]:
   page=b.new_page(viewport={'width':w,'height':920});page.set_default_timeout(5000);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.route('http**',lambda route:route.abort());html=(root/'theory'/f'{name}.html').read_text();html=re.sub(r'<script\b[^>]*\bsrc=[^>]+>\s*</script>','',html);html=re.sub(r'<link\b[^>]*href=[^>]+>','',html);page.set_content(html,wait_until='domcontentloaded',timeout=20000)
   if name in keys:
    vals=keys[name];n=len(vals)
    results=page.evaluate('''({name,vals})=>{const legacy=['algebra1','geometry1'].includes(name);const result=document.getElementById(legacy?'finalResult':['geometry4','geometry5'].includes(name)?'result':'score');const grade=legacy?gradeTest:name==='geometry4'?checkQuiz:window.grade;grade();const blank=result.textContent;let rows=[];vals.forEach((v,i)=>{let item=typeof v==='number'?document.querySelectorAll('input[name='+ (legacy?'te'+i:'q'+(i+1))+']')[v]:document.getElementById('tei'+i);if(!item)throw Error('missing '+i);if(typeof v==='number')item.checked=true;else item.value=v;rows.push([i+1,typeof v==='number'?item.parentElement.textContent:item.parentElement.querySelector('h3').textContent,typeof v==='number'?'choice '+(v+1):v]);});grade();const resultText=result.textContent;if(legacy)resetTest();return {blank,resultText,rows}}''',{'name':name,'vals':vals})
    assert 'Пропущено' in results['blank'] or 'Заповни завдання' in results['blank'],(name,results['blank'])
    assert re.search(rf'\b{n}\s*/\s*{n}\b',results['resultText']),(name,results['resultText'][:300]);
    if w==390:rows.extend([[name,*row] for row in results['rows']])
    if name=='geometry1':
     results2=page.evaluate('''vals=>{return vals.map((v,i)=>{const item=typeof v==='number'?document.querySelectorAll('input[name=tr'+i+']')[v]:document.getElementById('tri'+i);if(typeof v==='number')item.checked=true;else item.value=v;checkTrainer(i);return {ok:document.getElementById('trf'+i).classList.contains('ok'),answer:typeof v==='number'?item.parentElement.textContent:v}})}''',trainer);assert all(r['ok'] for r in results2),results2
     assert page.locator('#homework svg[role=img]').count()==1
     if w==390:rows.extend([['geometry1-trainer',i+1,r['answer'],trainer[i]] for i,r in enumerate(results2)])
    print('PASS',name,w,n,'correct + missing; geometry1 trainer/homework' if name=='geometry1' else 'correct + missing',flush=True)
   elif name=='geometry3-angles':
    for i,k in enumerate(angles):
     assert page.locator('#qnum').inner_text().startswith('Питання '+str(i+1)+' ')
     if i==6:
      page.locator('#answer').evaluate("e=>e.value='1 5'");page.locator('#checkBtn').evaluate('(e)=>e.click()');assert 'bad' in page.locator('#feedback').get_attribute('class')
     if i==10:
      assert page.evaluate("answer607('2√3',quiz[10]) && answer607('3,46',quiz[10]) && !answer607('3,47',quiz[10]) && !answer607('2√4',quiz[10])")
     if w==390:rows.append([name,i+1,page.locator('#question').inner_text(),k])
     page.locator('#answer').evaluate('(e,v)=>e.value=v',k);page.locator('#checkBtn').evaluate('(e)=>e.click()');assert 'good' in page.locator('#feedback').get_attribute('class');page.locator('#next').evaluate('(e)=>e.click()')
    assert '11 / 11' in page.locator('#trainer').inner_text();print('PASS',name,w,11,'correct, reject split digits, equivalent root',flush=True)
   elif name=='geometry13':
    for i,v in enumerate(circle):
     page.locator(f'#ans-{i}').fill(f'{v:.2f}'.replace('.',','));page.locator(f'#chk-{i}').evaluate('(e)=>e.click()');assert 'good' in page.locator(f'#fb-{i}').get_attribute('class')
     if w==390:rows.append([name,i+1,page.locator(f'#ans-{i}').locator('xpath=../p').inner_text(),f'{v:.2f}'])
     page.locator(f'#ans-{i}').fill('');page.locator(f'#chk-{i}').evaluate('(e)=>e.click()');assert 'err' in page.locator(f'#fb-{i}').get_attribute('class')
    assert page.evaluate("Math.abs(circleLesson.computeAll(4,360).segment-circleLesson.diskArea(4))<1e-8 && !circleLesson.computeAll(0,60).ok && !circleLesson.computeAll(4,361).ok")
    print('PASS',name,w,6,'rounded numeric answers + empty + boundaries',flush=True)
   else:
    assert page.evaluate("Math.abs(angle(points.A,points.B,points.C)+angle(points.B,points.C,points.A)+angle(points.C,points.A,points.B)-180)<1e-8")
    for m in ['medians','heights','bisectors','circles','labels']:
     page.locator(f'[data-mode={m}]').evaluate('(e)=>e.click()');assert not re.search('NaN|Infinity',page.locator('#extraLines').inner_html())
    assert page.evaluate("""(()=>{let old={...points.A};dragging='A';let original=svgPosition;svgPosition=()=>({x:200,y:245});moveDrag({cancelable:false});let rejected=points.A.x===old.x&&points.A.y===old.y;svgPosition=()=>({x:210,y:55});moveDrag({cancelable:false});let accepted=points.A.x===210&&points.A.y===55;svgPosition=original;dragging=null;return rejected&&accepted})()""")
    print('PASS',name,w,'five modes; collinear rejected; valid move accepted',flush=True)
   assert not errs,(name,w,errs);page.close()
 b.close()
if len(sys.argv)>1:
 with open(sys.argv[1],'w',encoding='utf-8-sig',newline='') as f:wr=csv.writer(f,delimiter='\t');wr.writerow(['module','number','displayed_answer_or_condition','expected']);wr.writerows(rows)
