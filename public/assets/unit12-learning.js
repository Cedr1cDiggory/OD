(function () {
  'use strict';
  const L = window.ODLearning, id = 'od1-unit-12', u = L.unit(id), el = L.el;
  const sections = [...document.querySelectorAll('section.section')];
  const names = ['看图认词', '阅读引导', '思维导图', '语法表达', '挑战练习', '纸上写作', '学习总结'];
  const panel = document.querySelector('[data-learning-panel="unit"]');
  const words = [...document.querySelectorAll('.topic-word-chip')];
  const phrases = [...document.querySelectorAll('.phrase-chip')];
  const blanks = [...document.querySelectorAll('.phrase-blank')];
  const translations = {job:'工作',doctor:'医生','police officer':'警察',teacher:'老师',help:'帮助',money:'钱',clothes:'衣服',water:'水',sandwich:'三明治',grape:'葡萄',juice:'果汁',cookie:'饼干',chips:'薯片',soda:'汽水'};
  const explanations = {
    'would-like-to-have':'Wants 是想要的东西，用 would like to have。',
    'must-have-to-live':'Needs 是生活必需品，用 must have to live。',
    'to-live-in':'home 是居住的地方：a home to live in。',
    'to-keep-us-warm':'clothes 帮助我们保暖：to keep us warm。',
    'to-do-her-homework':'pencil 用来完成作业：to do her homework。',
    'to-walk-to-school':'sneakers 是运动鞋，可以穿着步行上学。',
    'to-stay-healthy':'food and water 帮助我们保持健康。',
    'to-learn-new-things':'books 帮助我们学习新知识。'
  };
  const items = words.map(w => ({key:'word-'+w.dataset.wordId, answer:w.textContent.trim(),
    question:'哪个英文词表示「'+translations[w.textContent.trim()]+'」？',
    explanation:w.textContent.trim()+' 表示「'+translations[w.textContent.trim()]+'」。回到词汇图再认一认。',kind:'word'}));
  blanks.forEach(b => {
    const chip = phrases.find(p => p.dataset.targetBlank === b.dataset.answer);
    items.push({key:'phrase-'+chip.dataset.phraseId,answer:chip.textContent.trim(),
      question:b.parentElement.textContent.replace(/\s+/g,' ').trim().replace(/\.$/,'')+' ____ .',
      explanation:explanations[b.dataset.answer],kind:'phrase'});
  });
  const title = el('h2','一步一步，完成今天的小任务'), current = el('p'), progress = el('progress');
  progress.max = 7; progress.setAttribute('aria-label','已完成的活动');
  const steps = el('nav','','learn-steps'); steps.setAttribute('aria-label','学习步骤');
  const actions = el('div','','learn-actions'), mode = el('button','查看完整课件'), review = el('button','复习');
  const prev = el('button','← 上一步'), next = el('button','下一步 →');
  actions.append(prev,next,mode,review); panel.append(title,current,progress,steps,actions);
  const stepButtons = names.map((name,i) => { const b=el('button',(i+1)+' '+name); b.onclick=()=>go(i); steps.append(b); return b; });
  const result = el('div','','learn-result'); sections[6].append(result);
  const controls = [];
  sections.forEach((section,i) => {
    section.id = section.id || 'learn-step-'+i;
    if (i===0 || i===4) return;
    const labels={1:'我已读完，下一步 →',2:'我已尝试复述，下一步 →',3:'我已读懂规则，下一步 →',5:'我已在纸上写完，待老师检查 →',6:'完成本次学习'};
    const b=el('button',labels[i],'learn-step-action');
    b.onclick=()=>{ if(i===6 && u.done.length<6) {const missing=[0,1,2,3,4,5].find(n=>!u.done.includes(n));go(missing);return;}
      complete(i); if(i<6)go(i+1);else {render();result.scrollIntoView({block:'center'});} };
    controls[i]=b;section.append(b);
  });
  function complete(i) {if(!u.done.includes(i))u.done.push(i);L.save();render();}
  function go(i) { u.step=i;L.save();render(); sections[i].scrollIntoView({block:'start'}); }
  function render() {
    progress.value=u.done.length;current.textContent='现在：'+names[u.step]+' · 已完成 '+u.done.length+'/7 个活动';
    const full=u.mode==='full';mode.textContent=full?'切换分步自学':'查看完整课件';
    sections.forEach((s,i)=>{s.hidden=!full&&i!==u.step;stepButtons[i].setAttribute('aria-current',i===u.step?'step':'false');stepButtons[i].dataset.done=u.done.includes(i);});
    prev.disabled=u.step===0;next.disabled=u.step===6;
    review.textContent=L.due(id).length?'复习 '+L.due(id).length+' 道题':'练一练本课内容';
    result.replaceChildren(el('h3',u.done.length===7?'今天的活动完成了！':'看看今天的收获'));
    const scores=u.scores;
    result.append(el('p','活动完成：'+u.done.length+'/7；阅读与复述为自主确认，纸质写作'+(u.done.includes(5)?'已完成，待老师检查。':'尚未确认。')));
    result.append(el('p','最近一次配图：'+(scores.words? scores.words.correct+'/'+scores.words.total:'尚未检查')+' · 句型：'+(scores.phrases?scores.phrases.correct+'/'+scores.phrases.total:'尚未检查')));
    result.append(el('p','待巩固 / 到期复习：'+L.due(id).length+' 道。看过反馈后的答对不会立即记为掌握。'));
    const more=el('button',L.due(id).length?'练一练待巩固题':'再练本课词句','learn-step-action');more.onclick=startReview;result.append(more);
    const home=el('a','返回首页','learn-secondary');home.href='../../../index.html';result.append(home);
    if(controls[6]) controls[6].textContent=u.done.length===7?'本次活动已完成':u.done.filter(n=>n!==6).length===6?'完成本次学习':'继续未完成的活动 →';
  }
  prev.onclick=()=>go(u.step-1);next.onclick=()=>go(u.step+1);mode.onclick=()=>{u.mode=u.mode==='full'?'guided':'full';L.save();render();};review.onclick=startReview;
  // Existing in-page anchors remain useful in guided mode.
  document.addEventListener('click',event=>{const a=event.target.closest('a[href^="#"]');if(!a)return;
    const target=document.getElementById(a.getAttribute('href').slice(1));if(!target)return;
    const section=target.closest('section.section'),i=sections.indexOf(section);if(i>=0){event.preventDefault();go(i);target.scrollIntoView({block:'start'});}});
  function zone(w){return w.closest('[data-zone]')?.dataset.zone||'bank';}
  function snapshot(){
    u.placements.words=Object.fromEntries(words.map(w=>[w.dataset.wordId,zone(w)]));
    u.placements.phrases=Object.fromEntries(phrases.map(p=>[p.dataset.phraseId,p.closest('.phrase-blank')?.dataset.answer||'bank']));L.save();
  }
  function restore(){
    const wb=document.getElementById('wordMatchBankItems'),pb=document.getElementById('phraseBank');
    const occupiedWords=new Set(), occupiedPhrases=new Set();
    words.forEach(w=>{const key=u.placements.words?.[w.dataset.wordId];const target=[...document.querySelectorAll('.vocab-slot[data-zone]')].find(d=>d.dataset.zone===key);
      if(target&&!occupiedWords.has(key)){target.append(w);occupiedWords.add(key);}else wb.append(w);});
    phrases.forEach(p=>{const key=u.placements.phrases?.[p.dataset.phraseId],target=blanks.find(b=>b.dataset.answer===key);
      if(target&&!occupiedPhrases.has(key)){target.append(p);occupiedPhrases.add(key);}else pb.append(p);});
    blanks.forEach(b=>b.classList.toggle('filled',!!b.querySelector('.phrase-chip')));
    document.getElementById('wordMatchReport').textContent='已恢复 '+words.filter(w=>zone(w)!=='bank').length+'/'+words.length+' 个词的位置。';
    document.getElementById('phraseReport').textContent='已恢复 '+blanks.filter(b=>b.querySelector('.phrase-chip')).length+'/'+blanks.length+' 道题的位置。';
  }
  restore();
  // Observe moves rather than duplicating the existing mouse, touch and keyboard handlers.
  const observer=new MutationObserver(snapshot);
  observer.observe(document.getElementById('wordMatchBank').parentElement,{childList:true,subtree:true});
  observer.observe(document.getElementById('phraseChallenge'),{childList:true,subtree:true});
  // Only child movements matter; feedback below is outside observed activity roots.
  function feedback(section){const box=el('div','','learn-feedback');box.hidden=true;box.setAttribute('aria-live','polite');section.append(box);return box;}
  const wordFeedback=feedback(sections[0]),phraseFeedback=feedback(sections[4]);
  function check(kind){
    const isWord=kind==='words',list=isWord?words:blanks, wrong=[];let correct=0,attempted=0;
    list.forEach(node=>{
      const placed=isWord?zone(node)!=='bank':!!node.querySelector('.phrase-chip');if(!placed)return;attempted++;
      const answer=isWord?zone(node):node.querySelector('.phrase-chip').dataset.targetBlank;
      const target=isWord?node.dataset.targetZone:node.dataset.answer;
      const key=isWord?'word-'+node.dataset.wordId:'phrase-'+phrases.find(p=>p.dataset.targetBlank===target).dataset.phraseId;
      const ok=answer===target;L.record(id,key,ok);if(ok)correct++;else wrong.push(items.find(x=>x.key===key));
    });
    u.scores[kind]={correct,total:list.length};
    const box=isWord?wordFeedback:phraseFeedback;box.hidden=false;box.replaceChildren();
    box.append(el('p',correct===list.length?'全部正确！可以进入下一个活动。':'已答 '+attempted+'/'+list.length+'，答对 '+correct+'。空题未记成错题；还没完成的可以继续。'));
    wrong.forEach(item=>box.append(el('p',item.explanation)));
    if(correct===list.length){complete(isWord?0:4);const b=el('button','下一步 →','learn-step-action');b.onclick=()=>go(isWord?1:5);box.append(b);}
    L.save();render();
  }
  document.getElementById('wordMatchCheckBtn').addEventListener('click',()=>check('words'));
  document.getElementById('phraseCheckBtn').addEventListener('click',()=>check('phrases'));
  ['wordMatchResetBtn','phraseResetBtn'].forEach((key,i)=>document.getElementById(key).addEventListener('click',()=>{(i?phraseFeedback:wordFeedback).hidden=true;}));
  const dialog=el('dialog'),close=el('button','关闭复习'),counter=el('p'),question=el('p','','learn-review-question'),options=el('div','','learn-options'),response=el('p','','learn-review-feedback'),advance=el('button','下一题 →','learn-primary');
  dialog.setAttribute('aria-label','本课复习');response.setAttribute('aria-live','polite');dialog.append(close,counter,question,options,response,advance);panel.append(dialog);close.onclick=()=>dialog.close();
  let queue=[],position=0,firstCorrect=0,answered=false;
  function shuffle(a){return [...a].sort(()=>Math.random()-.5);}
  function startReview(){const due=L.due(id);queue=shuffle(items.filter(item=>due.length?due.includes(item.key):true)).slice(0,10);position=0;firstCorrect=0;
    if(!queue.length)return;paintQuestion();dialog.showModal();}
  function paintQuestion(){
    answered=false;advance.hidden=true;response.textContent='';options.replaceChildren();
    if(position>=queue.length){counter.textContent='本轮复习完成';question.textContent='本轮答对 '+firstCorrect+' / '+queue.length+' 道';response.textContent='本轮错题和刚看过答案的题会继续保留。隔一段时间再答对，才会延长复习间隔。';render();return;}
    const item=queue[position];counter.textContent='复习 '+(position+1)+' / '+queue.length;question.textContent=item.question;
    const choices=shuffle([item.answer,...shuffle(items.filter(x=>x.kind===item.kind&&x.answer!==item.answer)).slice(0,3).map(x=>x.answer)]);
    choices.forEach(answer=>{const b=el('button',answer);b.onclick=()=>{if(answered)return;answered=true;const ok=answer===item.answer;if(ok)firstCorrect++;L.record(id,item.key,ok);
      response.textContent=(ok?'答对了！ ':'再记一记：正确答案是 '+item.answer+'。 ')+item.explanation;
      [...options.children].forEach(n=>n.disabled=true);advance.hidden=false;render();advance.focus();};options.append(b);});
  }
  advance.onclick=()=>{position++;paintQuestion();};
  u.started=true;L.save();render();
  if(new URLSearchParams(location.search).get('review')==='1')startReview();
})();
