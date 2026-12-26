
(function(){
  var b=document.querySelector('.burger'),n=document.querySelector('nav.main');
  if(b&&n){b.addEventListener('click',function(){n.classList.toggle('open')});}
  var t=document.querySelector('.totop');
  if(t){window.addEventListener('scroll',function(){t.classList.toggle('on',window.scrollY>600)});
  t.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});}
})();
