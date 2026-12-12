(function(){
  var root=document.documentElement, head=document.querySelector('.site-head');

  // Dil
  function setLang(l){
    root.lang=l;
    try{localStorage.setItem('yc-lang',l)}catch(e){}
    document.title=document.body.getAttribute('data-title-'+l)||document.title;
    document.querySelectorAll('option[data-en]').forEach(function(o){
      if(!o.dataset.tr)o.dataset.tr=o.textContent;
      o.textContent=l==='en'?o.dataset.en:o.dataset.tr;
    });
  }
  setLang(root.lang==='en'?'en':'tr');
  document.querySelectorAll('[data-lang-toggle]').forEach(function(b){
    b.addEventListener('click',function(e){
      var t=e.target.closest('b');
      setLang(t?t.dataset.l:(root.lang==='en'?'tr':'en'));
    });
  });

  // Menü
  var burger=document.querySelector('.burger');
  burger&&burger.addEventListener('click',function(){
    var o=head.classList.toggle('open');burger.setAttribute('aria-expanded',o);
  });

  // Kaydırınca başlık zemini
  function onScroll(){head.classList.toggle('solid',window.scrollY>40)}
  onScroll();window.addEventListener('scroll',onScroll,{passive:true});

  // Görünür olunca belirme
  var els=document.querySelectorAll('.sec .wrap>*, .card, .split-txt>*, .row-txt, .band-in>*, .values li');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el){el.classList.add('rv');io.observe(el)});
  }

  // İletişim formu: e-posta istemcisinde hazır mesaj açar
  var f=document.getElementById('contact-form');
  if(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var en=root.lang==='en', note=f.querySelector('.form-note');
      if(!f.checkValidity()){note.textContent=en?'Please fill in the required fields and accept the notice.':'Lütfen zorunlu alanları doldurun ve aydınlatma metnini onaylayın.';return}
      var d=new FormData(f), konu=f.konu.options[f.konu.selectedIndex].textContent;
      var body=(en?'Name: ':'Ad Soyad: ')+d.get('ad')+'\n'+(en?'Email: ':'E-posta: ')+d.get('eposta')+'\n'+(en?'Phone: ':'Telefon: ')+(d.get('telefon')||'-')+'\n\n'+d.get('mesaj');
      location.href='mailto:info@ycarchitect.com.tr?subject='+encodeURIComponent('[Web] '+konu+' — '+d.get('ad'))+'&body='+encodeURIComponent(body);
      note.textContent=en?'Your email app is opening with the message ready.':'E-posta uygulamanız mesaj hazır şekilde açılıyor.';
    });
  }
})();
