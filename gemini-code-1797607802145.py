html_code = '''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Lịch trình đi biển</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;800&display=swap">
<style>
:root{--bg:#e8f4f6;--card:rgba(255,255,255,.86);--solid:#fff;--ink:#0a2a3b;--mute:#587783;--line:#cde2e7;--sea:#0b7fa0;--sea2:#14b0cc;--deep:#08283d;--sun:#ffc24a;--sunink:#4d3200;--coral:#ff6f4e;--danger:#c4402f;--field:#eef8f9;--shadow:rgba(8,60,80,.28);color-scheme:light;
box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#06161f;--card:rgba(17,44,58,.82);--solid:#0f2a38;--ink:#e8f4f7;--mute:#8fb0bc;--line:#1f4455;--sea:#4cc7e6;--sea2:#7ddcf2;--field:#0a2230;--danger:#ff8d7d;--shadow:rgba(0,0,0,.55);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#06161f;--card:rgba(17,44,58,.82);--solid:#0f2a38;--ink:#e8f4f7;--mute:#8fb0bc;--line:#1f4455;--sea:#4cc7e6;--sea2:#7ddcf2;--field:#0a2230;--danger:#ff8d7d;--shadow:rgba(0,0,0,.55);color-scheme:dark}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Be Vietnam Pro",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;line-height:1.5}
.hero{position:relative;color:#fff;background:linear-gradient(180deg,#ff7e5a 0%,#ffa862 16%,#ffdc8f 32%,#66c8d8 56%,#0f86a5 80%,#0a3550 100%);padding:14px 18px 0;overflow:hidden}
.bar{display:flex;justify-content:flex-end;align-items:center;gap:10px;max-width:820px;margin:0 auto;min-height:36px;position:relative;z-index:3}
.heroin{max-width:820px;margin:0 auto;position:relative;z-index:2;padding:34px 0 150px}
.sun{position:absolute;right:7%;top:64px;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fffdf0 0,#fff0b0 55%,#ffd061 100%);box-shadow:0 0 0 20px rgba(255,244,200,.30),0 0 0 46px rgba(255,244,200,.15),0 0 120px 50px rgba(255,200,100,.45)}
h1{font-size:clamp(2.3rem,8vw,4.1rem);line-height:1.04;margin:0;font-weight:800;letter-spacing:-.03em;max-width:12ch;text-shadow:0 4px 28px rgba(120,30,0,.35)}
.waves{position:absolute;left:0;right:0;bottom:-1px;height:120px;z-index:1}
.waves svg{position:absolute;bottom:0;left:0;height:100%;width:100%;display:block}
.waves .a,.waves .b{width:200%}
.waves .a{animation:drift 26s linear infinite}
.waves .b{animation:drift 16s linear infinite;bottom:-6px}
@keyframes drift{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.waves .a,.waves .b{animation:none}}
main{max-width:820px;margin:-78px auto 0;padding:0 14px 80px;position:relative;z-index:3}
.pass{display:grid;grid-template-columns:1fr auto 1fr;background:var(--card);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.35);border-radius:24px;box-shadow:0 24px 50px -14px var(--shadow);margin-bottom:26px}
.cell{padding:18px 24px}
.cell small{display:block;color:var(--mute);font-size:.82rem;font-weight:500}
.cell b{font-size:1.75rem;font-weight:800;letter-spacing:-.02em}
.cut{width:0;border-left:2px dashed var(--line);margin:14px 0;position:relative}
.cut::before,.cut::after{content:"";position:absolute;left:-13px;width:24px;height:24px;border-radius:50%;background:var(--bg)}
.cut::before{top:-26px}.cut::after{bottom:-26px}
.cell.r{text-align:right}
.cell.r b{background:linear-gradient(90deg,var(--sea),var(--coral));-webkit-background-clip:text;background-clip:text;color:transparent}
.dayhead{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:40px 0 18px;flex-wrap:wrap}
.dayhead h2{margin:0;font-size:2.1rem;font-weight:800;letter-spacing:-.03em;background:linear-gradient(90deg,var(--sea),var(--coral));-webkit-background-clip:text;background-clip:text;color:transparent}
.chip{background:linear-gradient(135deg,var(--sun),#ff9d4a);color:var(--sunink);font-weight:700;padding:6px 15px;border-radius:99px;font-size:.9rem;box-shadow:0 6px 16px -6px rgba(255,140,40,.7)}
.tl{position:relative;padding-left:34px}
.tl::before{content:"";position:absolute;left:10px;top:14px;bottom:34px;width:3px;border-radius:3px;background:linear-gradient(var(--sea2),var(--coral));opacity:.45}
.stop{position:relative;background:var(--solid);border:1px solid var(--line);border-radius:20px;padding:14px 16px;margin-bottom:14px;display:grid;grid-template-columns:104px 1fr 160px;gap:4px 12px;align-items:center;box-shadow:0 10px 26px -16px var(--shadow);transition:transform .2s,box-shadow .2s}
.stop:hover{transform:translateY(-2px);box-shadow:0 16px 32px -14px var(--shadow)}
.stop::before{content:"";position:absolute;left:-31px;top:26px;width:16px;height:16px;border-radius:50%;background:linear-gradient(135deg,var(--coral),var(--sun));border:3px solid var(--bg);box-shadow:0 0 0 3px rgba(255,111,78,.25)}
.stop .x{position:absolute;right:8px;top:6px}
input{font:inherit;color:var(--ink);background:transparent;border:1px solid transparent;border-radius:10px;padding:7px 9px;width:100%;min-width:0}
input:hover{background:var(--field)}
input:focus{outline:2px solid var(--sea);background:var(--field)}
.t{font-size:1.3rem;font-weight:800;color:var(--sea);background:var(--field);text-align:center}
.p{font-size:1.15rem;font-weight:600;padding-right:30px}
.n{grid-column:2/4;font-size:.93rem;color:var(--mute)}
.money{display:flex;align-items:center;justify-content:flex-end;gap:5px;margin-top:10px}
.money input{text-align:right;font-weight:700;background:var(--field);max-width:112px}
.money span{font-size:.8rem;color:var(--mute);white-space:nowrap}
button{font:inherit;cursor:pointer;border:0;border-radius:99px}
.x{background:transparent;color:var(--mute);font-size:1.1rem;width:28px;height:28px;line-height:1}
.x:hover{color:var(--danger)}
.addstop{background:transparent;border:2px dashed var(--line);color:var(--sea);font-weight:600;padding:12px 16px;width:100%;border-radius:20px;transition:background .2s,border-color .2s}
.addstop:hover{border-color:var(--sea);background:var(--field)}
.addday{display:block;margin:40px auto 0;background:linear-gradient(135deg,var(--sea),var(--sea2));color:#fff;padding:15px 30px;font-weight:700;box-shadow:0 14px 26px -10px var(--shadow)}
.msg{text-align:center;color:var(--mute);padding:30px 8px}
:focus-visible{outline:2px solid var(--sea);outline-offset:2px}
@media (max-width:560px){
.sun{width:84px;height:84px;top:84px}
.cell{padding:14px 14px}.cell b{font-size:1.25rem}
.dayhead h2{font-size:1.75rem}
.stop{grid-template-columns:96px 1fr}.n{grid-column:1/3}.money{grid-column:1/3;justify-content:flex-start;margin-top:2px}}
</style>
</head>
<body>
<header class="hero">
  <div class="bar"></div>
  <div class="sun"></div>
  <div class="heroin">
    <h1>Lịch trình đi biển Vũng Tàu</h1>
  </div>
  <div class="waves" aria-hidden="true">
    <svg class="a" viewBox="0 0 2400 100" preserveAspectRatio="none"><path d="M0 55 q150 -50 300 0 t300 0 t300 0 t300 0 t300 0 t300 0 t300 0 t300 0 V100 H0Z" fill="#fff" opacity=".28"/></svg>
    <svg class="b" viewBox="0 0 2400 100" preserveAspectRatio="none"><path d="M0 62 q100 -36 200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 t200 0 V100 H0Z" fill="#fff" opacity=".42"/></svg>
    <svg viewBox="0 0 1200 100" preserveAspectRatio="none"><path d="M0 70 C200 45 350 92 600 68 S950 44 1200 70 V100 H0Z" style="fill:var(--bg)"/></svg>
  </div>
</header>
<main>
  <section class="pass" aria-label="Tổng quan">
    <div class="cell"><small>Số địa điểm</small><b id="count">0</b></div>
    <div class="cut"></div>
    <div class="cell r"><small>Dự kiến mỗi người</small><b id="grand">0 đ</b></div>
  </section>
  <div id="list"><div class="msg">Đang tải lịch trình…</div></div>
  <button class="addday" id="addday" hidden>Thêm ngày mới</button>
</main>

<!-- Firebase SDK (compat) -->
<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js"></script>
<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-firestore-compat.js"></script>

<script>
// === DÁN FIREBASE CONFIG CỦA BẠN VÀO ĐÂY ===
// Lấy tại: Firebase Console -> bánh răng (Project settings) -> Your apps (</>)
const firebaseConfig = {
  apiKey: "DAN_API_KEY_CUA_BAN",
  authDomain: "di-bien.firebaseapp.com",
  projectId: "di-bien",
  storageBucket: "di-bien.firebasestorage.app",
  messagingSenderId: "DAN_SENDER_ID",
  appId: "DAN_APP_ID"
};

(function(){
  var list=document.getElementById('list'),grand=document.getElementById('grand'),count=document.getElementById('count'),addDayBtn=document.getElementById('addday');
  var stops=[],loaded=false,dirty=false,db=null;
  var fmt=function(n){return (Number(n)||0).toLocaleString('vi-VN')+' đ'};
  var timer=setTimeout(function(){
    if(!loaded)list.innerHTML='<div class="msg">Chưa kết nối được dữ liệu chung. Hãy kiểm tra lại firebaseConfig và Firestore Rules.</div>';
  },10000);

  function mk(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e}
  function save(id,patch){if(db)db.collection('stops').doc(id).update(patch).catch(function(err){console.error(err)})}
  function addStop(day){
    if(!db)return;
    var id=Date.now().toString(36)+Math.random().toString(36).slice(2,6);
    db.collection('stops').doc(id).set({day:day,time:'08:00',place:'',note:'',cost:0,created:Date.now()}).catch(function(err){console.error(err)});
  }
  function sure(btn){
    if(btn.dataset.sure)return true;
    btn.dataset.sure='1';btn.textContent='Xóa?';btn.style.width='auto';btn.style.padding='0 10px';
    setTimeout(function(){delete btn.dataset.sure;btn.textContent='×';btn.style.width='';btn.style.padding=''},2500);
    return false;
  }
  function render(){
    var days={};
    stops.forEach(function(s){(days[s.day]=days[s.day]||[]).push(s)});
    var keys=Object.keys(days).map(Number).sort(function(a,b){return a-b});
    if(!keys.length){keys=[1];days[1]=[]}
    list.textContent='';
    var all=0;
    keys.forEach(function(d){
      var items=days[d].sort(function(a,b){return (a.time||'').localeCompare(b.time||'')||a.created-b.created});
      var sum=items.reduce(function(t,s){return t+(Number(s.cost)||0)},0);all+=sum;
      var head=mk('div','dayhead');head.appendChild(mk('h2',null,'Ngày '+d));head.appendChild(mk('span','chip',fmt(sum)+' / người'));
      list.appendChild(head);
      var tl=mk('div','tl');
      items.forEach(function(s){
        var r=mk('div','stop');
        var t=mk('input','t');t.type='time';t.value=s.time||'';t.setAttribute('aria-label','Giờ');t.onchange=function(){save(s.id,{time:t.value})};
        var p=mk('input','p');p.placeholder='Đi đâu?';p.value=s.place||'';p.setAttribute('aria-label','Địa điểm');p.onchange=function(){save(s.id,{place:p.value})};
        var m=mk('div','money'),c=mk('input');c.type='number';c.min='0';c.step='10000';c.inputMode='numeric';c.value=s.cost||0;c.setAttribute('aria-label','Chi phí mỗi người');
        c.onchange=function(){save(s.id,{cost:Math.max(0,Number(c.value)||0)})};
        m.appendChild(c);m.appendChild(mk('span',null,'đ / người'));
        var n=mk('input','n');n.placeholder='Ghi chú: ăn gì, mang gì, đi bằng gì…';n.value=s.note||'';n.setAttribute('aria-label','Ghi chú');n.onchange=function(){save(s.id,{note:n.value})};
        var x=mk('button','x','×');x.title='Xóa địa điểm';x.setAttribute('aria-label','Xóa địa điểm');x.onclick=function(){if(sure(x))db.collection('stops').doc(s.id).delete().catch(function(err){console.error(err)})};
        r.append(t,p,m,n,x);tl.appendChild(r);
      });
      var a=mk('button','addstop','Thêm địa điểm');a.onclick=function(){addStop(d)};tl.appendChild(a);
      list.appendChild(tl);
    });
    grand.textContent=fmt(all);count.textContent=stops.length;
    addDayBtn.hidden=false;
    addDayBtn.onclick=function(){addStop(keys[keys.length-1]+1)};
  }
  function safeRender(){
    if(list.contains(document.activeElement)&&document.activeElement.tagName==='INPUT'){dirty=true;return}
    render();
  }
  list.addEventListener('focusout',function(){setTimeout(function(){if(dirty&&!list.contains(document.activeElement)){dirty=false;render()}},50)});

  try{
    if(firebaseConfig.apiKey === "DAN_API_KEY_CUA_BAN"){
      clearTimeout(timer);
      list.innerHTML='<div class="msg">Bạn chưa dán <b>firebaseConfig</b> thật vào file <code>index.html</code>. Hãy mở Firebase Console → Project settings để lấy config rồi thay vào code.</div>';
      return;
    }
    firebase.initializeApp(firebaseConfig);
    db=firebase.firestore();
    db.collection('stops').onSnapshot(function(snap){
      clearTimeout(timer);loaded=true;
      stops=snap.docs.map(function(d){var o=d.data();return {id:d.id,day:Number(o.day)||1,time:o.time||'',place:o.place||'',note:o.note||'',cost:Number(o.cost)||0,created:o.created||0}});
      safeRender();
    },function(err){
      clearTimeout(timer);
      console.error(err);
      list.innerHTML='<div class="msg">Không đọc được dữ liệu từ Firestore ('+(err.code||'lỗi kết nối')+').</div>';
    });
  }catch(e){
    clearTimeout(timer);
    console.error(e);
    list.innerHTML='<div class="msg">Lỗi khởi tạo Firebase: '+(e.message||e)+'</div>';
  }
})();
</script>
</body>
</html>'''