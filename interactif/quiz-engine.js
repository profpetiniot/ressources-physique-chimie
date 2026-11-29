/* Moteur de quiz partagé - attend une variable globale `questions` = [{q, options[], correct, explain}] */
(function(){
  const card=document.getElementById('quizCard');
  let current=0, score=0, answered=false;

  function renderQuestion(){
    answered=false;
    const item=questions[current];
    const pct=Math.round((current/questions.length)*100);
    card.innerHTML=
      '<p class="quiz-progress">Question '+(current+1)+' sur '+questions.length+'</p>'+
      '<div class="quiz-bar"><div class="quiz-bar-fill" style="width:'+pct+'%"></div></div>'+
      '<p class="quiz-q">'+item.q+'</p>'+
      '<div class="quiz-options"></div>'+
      '<div class="quiz-explain"></div>'+
      '<div class="quiz-next"></div>';
    const optWrap=card.querySelector('.quiz-options');
    item.options.forEach((opt,i)=>{
      const btn=document.createElement('button');
      btn.className='quiz-opt';
      btn.type='button';
      btn.textContent=opt;
      btn.addEventListener('click',()=>selectOption(i));
      optWrap.appendChild(btn);
    });
  }

  function selectOption(i){
    if(answered) return;
    answered=true;
    const item=questions[current];
    const opts=[...card.querySelectorAll('.quiz-opt')];
    opts.forEach((b,idx)=>{
      b.disabled=true;
      if(idx===item.correct) b.classList.add('correct');
      else if(idx===i) b.classList.add('incorrect');
    });
    if(i===item.correct) score++;
    const explainEl=card.querySelector('.quiz-explain');
    explainEl.textContent=item.explain;
    explainEl.classList.add('show');
    const nextWrap=card.querySelector('.quiz-next');
    const btn=document.createElement('button');
    btn.className='btn';
    btn.type='button';
    btn.textContent=(current<questions.length-1)?'Question suivante':'Voir le résultat';
    btn.addEventListener('click',()=>{
      current++;
      if(current<questions.length) renderQuestion();
      else renderResult();
    });
    nextWrap.appendChild(btn);
  }

  function renderResult(){
    const pct=Math.round((score/questions.length)*100);
    let msg;
    if(pct===100) msg='Parfait, le chapitre est maîtrisé !';
    else if(pct>=70) msg='Très bon résultat, encore un peu de révision sur les points manqués.';
    else if(pct>=40) msg='Pas mal, mais reprends le cours avant le contrôle.';
    else msg='Revois la carte mentale et le cours, puis retente le quiz.';
    card.innerHTML=
      '<div class="quiz-result">'+
      '<p class="quiz-progress">Résultat</p>'+
      '<p class="big-score">'+score+' / '+questions.length+'</p>'+
      '<p>'+msg+'</p>'+
      '<button class="btn" id="restartBtn" type="button">Recommencer le quiz</button>'+
      '</div>';
    document.getElementById('restartBtn').addEventListener('click',()=>{
      current=0; score=0;
      renderQuestion();
    });
  }

  renderQuestion();
})();
