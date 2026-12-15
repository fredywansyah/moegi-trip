
document.addEventListener('DOMContentLoaded',function(){
  // Animasi ringan saat elemen masuk layar
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}
    });},{threshold:.12});
    els.forEach(function(el){io.observe(el);});
  }else{els.forEach(function(el){el.classList.add('in');});}

  // Filter galeri
  var btns=document.querySelectorAll('.filters button');
  btns.forEach(function(b){b.addEventListener('click',function(){
    btns.forEach(function(x){x.classList.remove('active');});
    b.classList.add('active');
    var f=b.getAttribute('data-filter');
    document.querySelectorAll('.gal-item').forEach(function(it){
      it.classList.toggle('hide', f!=='semua' && it.getAttribute('data-cat')!==f);
    });
  });});

  // Formulir konsultasi -> WhatsApp (tanpa backend)
  var form=document.getElementById('form-konsultasi');
  if(form){form.addEventListener('submit',function(ev){
    ev.preventDefault();
    var g=function(id){return document.getElementById(id).value.trim();};
    var text='Halo Moegi Trip, saya ingin konsultasi dan booking perjalanan.\n\n'
      +'Nama: '+g('f-nama')+'\n'
      +'Paket wisata: '+g('f-paket')+'\n'
      +'Tanggal perjalanan: '+g('f-tanggal')+'\n'
      +'Jumlah peserta: '+g('f-peserta')+'\n'
      +'Lokasi penjemputan: '+g('f-jemput')+'\n'
      +'Destinasi yang diinginkan: '+g('f-destinasi')+'\n\n'
      +'Mohon informasi lebih lanjut. Terima kasih.';
    window.open('https://wa.me/6287730000373?text='+encodeURIComponent(text),'_blank');
  });}
});
