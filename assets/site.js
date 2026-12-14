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

  // İletişim formu: Web3Forms ile doğrudan info@ adresine gönderir; hata olursa e-posta uygulamasını açar
  var f=document.getElementById('contact-form');
  if(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var en=root.lang==='en', note=f.querySelector('.form-note'), btn=f.querySelector('button[type=submit]');
      if(!f.checkValidity()){note.textContent=en?'Please fill in the required fields and accept the notice.':'Lütfen zorunlu alanları doldurun ve aydınlatma metnini onaylayın.';return}
      var d=new FormData(f), konu=f.konu.options[f.konu.selectedIndex].textContent;
      if(d.get('_honey'))return;
      var payload={
        'Ad Soyad':d.get('ad'), 'E-posta':d.get('eposta'), 'Telefon':d.get('telefon')||'-', 'Konu':konu, 'Mesaj':d.get('mesaj'),
        access_key:'34e970a1-3d4e-40d5-91f1-dcda5cecb7bc', from_name:'YC ARCHITECT Web Sitesi',
        replyto:d.get('eposta'), subject:'[Web] '+konu+' — '+d.get('ad'), botcheck:''
      };
      btn.disabled=true; note.textContent=en?'Sending…':'Gönderiliyor…';
      var ctl=window.AbortController?new AbortController():null; if(ctl)setTimeout(function(){ctl.abort()},12000);
      fetch('https://api.web3forms.com/submit',{method:'POST',signal:ctl?ctl.signal:undefined,headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(payload)})
        .then(function(r){return r.json()})
        .then(function(j){
          if(String(j.success)!=='true')throw new Error(j.message||'fail');
          f.reset(); note.textContent=en?'Thank you, your message has been sent. We will get back to you soon.':'Teşekkürler, mesajınız iletildi. En kısa sürede dönüş yapacağız.';
        })
        .catch(function(){
          var body='Ad Soyad: '+d.get('ad')+'\nE-posta: '+d.get('eposta')+'\nTelefon: '+(d.get('telefon')||'-')+'\n\n'+d.get('mesaj');
          note.innerHTML=(en?'The message could not be sent. Please email us at ':'Mesaj gönderilemedi. Lütfen doğrudan ')+'<a href="mailto:info@ycarchitect.com.tr?subject='+encodeURIComponent('[Web] '+konu)+'&body='+encodeURIComponent(body)+'">info@ycarchitect.com.tr</a>'+(en?'.':' adresine yazın.');
        })
        .then(function(){btn.disabled=false});
    });
  }
})();
