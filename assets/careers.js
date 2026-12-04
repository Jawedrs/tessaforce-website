/* Careers board: department filter + search. Without JS every role stays visible. */
(function(){
 var tools=document.querySelector('.jobtools');if(!tools)return;
 var jobs=[].slice.call(document.querySelectorAll('.jobs .job')),btns=[].slice.call(tools.querySelectorAll('.fbtn')),
     q=document.getElementById('job-q'),count=document.querySelector('.jcount'),empty=document.querySelector('.jempty'),dept='all';
 tools.hidden=false;
 function apply(){
  var terms=q.value.toLowerCase().trim().split(/\s+/).filter(Boolean),n=0;
  jobs.forEach(function(j){
   var ok=(dept==='all'||j.dataset.dept===dept)&&terms.every(function(t){return j.dataset.text.indexOf(t)>-1});
   j.hidden=!ok;if(ok)n++;
  });
  count.textContent=n===jobs.length?'Showing all '+n+' roles':'Showing '+n+' of '+jobs.length+' roles';
  empty.hidden=n>0;
 }
 btns.forEach(function(b){b.addEventListener('click',function(){
  dept=b.dataset.f;btns.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});apply();
 })});
 q.addEventListener('input',apply);
 var h=(location.hash||'').slice(1);if(h.indexOf('dept-')===0){var b=tools.querySelector('[data-f="'+h.slice(5)+'"]');if(b)b.click()}
 apply();
})();
