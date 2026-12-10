const CLOTH=['#9aa3c7','#3d8bff','#18c29c','#ff9a3d','#8f6bff','#ff4f8b','#3b3fa8','#ffc93c'];
const INK='#3b3355';
const wrapSvg=(w,h,vb,body)=>`<svg class="spr" viewBox="${vb}" width="${w}" height="${h}" aria-hidden="true" stroke-linejoin="round" stroke-linecap="round">${body}</svg>`;
const twinkle=(x,y,r)=>`<path d="M${x} ${y-r}Q${x} ${y} ${x+r} ${y}Q${x} ${y} ${x} ${y+r}Q${x} ${y} ${x-r} ${y}Q${x} ${y} ${x} ${y-r}Z" fill="#ffc93c" stroke="${INK}" stroke-width="1"/>`;
/* まるいイラスト風のキャラクター。tierが上がるほど道具が増える（96×72の座標で描く） */
function heroSpr(tier,chara,px,hair){
  const girl=chara===0,H=hair||(girl?'#a8552f':'#2f3a7a'),C=CLOTH[Math.min(tier,7)],D=tier>=7?'#ffc93c':(girl?'#ff6fa5':'#29b6ff'),S='#ffd9b8';
  const st=`stroke="${INK}" stroke-width="2"`;
  let o='';
  if(tier>=6)o+=`<path d="M35 44Q26 58 28 70L68 70Q70 58 61 44Z" fill="#ff4f8b" ${st}/>`;
  o+=`<rect x="40" y="57" width="6.5" height="11" rx="3" fill="${INK}"/><rect x="49.5" y="57" width="6.5" height="11" rx="3" fill="${INK}"/>`;
  o+=`<path d="M38 47L25 53" stroke="${INK}" stroke-width="8.5" fill="none"/><path d="M38 47L25 53" stroke="${S}" stroke-width="5" fill="none"/>`;
  o+=`<path d="M58 47L71 53" stroke="${INK}" stroke-width="8.5" fill="none"/><path d="M58 47L71 53" stroke="${S}" stroke-width="5" fill="none"/>`;
  o+=`<rect x="36" y="40" width="24" height="22" rx="9" fill="${C}" ${st}/><rect x="41.5" y="45" width="13" height="15" rx="5" fill="#fff" stroke="${INK}" stroke-width="1.5"/>`;
  if(tier>=1)o+=`<path d="M48 56.5C44 53.5 44.5 50 46.5 50C47.5 50 48 51 48 51C48 51 48.5 50 49.5 50C51.5 50 52 53.5 48 56.5Z" fill="#ff4f8b"/>`;
  if(tier>=5)o+=`<path d="M38 41Q48 48 58 41L59 45Q48 53 37 45Z" fill="#ff4f8b" ${st}/>`;
  // dryer
  o+=`<rect x="69" y="48" width="6.5" height="13" rx="3" fill="${D}" ${st}/><rect x="65" y="39" width="19" height="11" rx="5.5" fill="${D}" ${st}/><rect x="83" y="41.5" width="5" height="6" rx="1.5" fill="${INK}"/><circle cx="71" cy="44.5" r="2" fill="#fff" opacity=".8"/>`;
  // hair back + head
  o+=`<circle cx="48" cy="24" r="19.5" fill="${H}" ${st}/>`;
  if(girl)o+=`<rect x="27.5" y="22" width="8" height="21" rx="4" fill="${H}" ${st}/><rect x="60.5" y="22" width="8" height="21" rx="4" fill="${H}" ${st}/>`;
  o+=`<circle cx="48" cy="26" r="16" fill="${S}" ${st}/>`;
  o+=girl?`<path d="M32 26Q33 9 48 9Q63 9 64 26Q57 17 48 18Q39 17 32 26Z" fill="${H}" ${st}/>`
         :`<path d="M32 26Q32 9 48 8Q64 9 64 26L59 18L55 24L50 17L45 24L40 18Z" fill="${H}" ${st}/><path d="M40 8L43 1L46 7ZM49 7L52 0L55 7Z" fill="${H}" ${st}/>`;
  if(girl&&tier<7)o+=`<path d="M62 9L55 5L56 13ZM62 9L69 5L68 13Z" fill="#ff4f8b" ${st}/><circle cx="62" cy="9" r="2.4" fill="#ffc93c" stroke="${INK}" stroke-width="1.5"/>`;
  o+=`<ellipse cx="41" cy="28" rx="2.7" ry="3.6" fill="${INK}"/><ellipse cx="55" cy="28" rx="2.7" ry="3.6" fill="${INK}"/><circle cx="42" cy="26.5" r="1.1" fill="#fff"/><circle cx="56" cy="26.5" r="1.1" fill="#fff"/>`;
  o+=`<ellipse cx="36" cy="33" rx="3.2" ry="2" fill="#ff8fb5" opacity=".85"/><ellipse cx="60" cy="33" rx="3.2" ry="2" fill="#ff8fb5" opacity=".85"/><path d="M45 34Q48 37.5 51 34" fill="none" stroke="#e0496f" stroke-width="1.8"/>`;
  if(tier>=7)o+=`<path d="M37 10L39 1L44 6L48 0L52 6L57 1L59 10Z" fill="#ffc93c" ${st}/><circle cx="48" cy="6.5" r="1.6" fill="#ff4f8b"/>`;
  // items
  if(tier>=1)o+=`<rect x="20.5" y="40" width="4.5" height="6" rx="1" fill="#fff" stroke="${INK}" stroke-width="1.5"/><rect x="16" y="45" width="13" height="15" rx="4.5" fill="#18c29c" ${st}/><rect x="19" y="50" width="7" height="5" rx="1.5" fill="#fff"/><circle cx="11" cy="40" r="2.6" fill="#fff" stroke="#29b6ff" stroke-width="1.2"/><circle cx="15" cy="34" r="1.8" fill="#fff" stroke="#29b6ff" stroke-width="1.2"/>`;
  if(tier>=2)o+=`<g transform="rotate(-18 12 16)"><rect x="10.3" y="14" width="3.6" height="13" rx="1.8" fill="#c98b4f" stroke="${INK}" stroke-width="1.5"/><rect x="7" y="5" width="10" height="10" rx="2.5" fill="#ff6fa5" ${st}/></g>`;
  if(tier>=3)o+=`<g transform="rotate(16 84 14)"><rect x="76" y="10" width="16" height="8" rx="4" fill="#8f6bff" ${st}/><path d="M80 10V18M88 10V18" stroke="${INK}" stroke-width="1.2"/></g>`;
  if(tier>=4)o+=`<path d="M8 61Q11 56 14 61L14 70M8 61L8 70" fill="none" stroke="${INK}" stroke-width="4"/><path d="M8 61Q11 56 14 61L14 70M8 61L8 70" fill="none" stroke="#ffc93c" stroke-width="2"/>`;
  if(tier>=5)o+=`<path d="M83 66L90 53M89 66L82 53" stroke="${INK}" stroke-width="4.5" fill="none"/><path d="M83 66L90 53M89 66L82 53" stroke="#ffc93c" stroke-width="2.2" fill="none"/><circle cx="82" cy="68" r="2.8" fill="none" stroke="#ff4f8b" stroke-width="2"/><circle cx="90" cy="68" r="2.8" fill="none" stroke="#ff4f8b" stroke-width="2"/>`;
  if(tier>=6)o+=twinkle(74,26,4)+twinkle(24,28,3);
  if(tier>=7)o+=twinkle(90,30,3.5)+twinkle(5,50,3)+twinkle(30,6,3);
  return wrapSvg(24*px,18*px,'0 0 96 72',o);
}
const ICONV={
 dryer:`<rect x="8" y="12" width="5" height="9" rx="2.5" fill="#ff6fa5" stroke="${INK}" stroke-width="1.6"/><rect x="4" y="5" width="15" height="9" rx="4.5" fill="#ff6fa5" stroke="${INK}" stroke-width="1.6"/><rect x="18" y="7" width="4" height="5" rx="1" fill="${INK}"/>`,
 bottle:`<rect x="10" y="2" width="4" height="5" rx="1" fill="#fff" stroke="${INK}" stroke-width="1.5"/><rect x="6" y="6.5" width="12" height="15" rx="4" fill="#18c29c" stroke="${INK}" stroke-width="1.6"/><rect x="9" y="11" width="6" height="5" rx="1.5" fill="#fff"/>`,
 hake:`<rect x="10.2" y="11" width="3.6" height="11" rx="1.8" fill="#c98b4f" stroke="${INK}" stroke-width="1.5"/><rect x="7" y="2" width="10" height="10" rx="2.5" fill="#ff6fa5" stroke="${INK}" stroke-width="1.6"/>`,
 rod:`<rect x="3" y="8" width="18" height="8" rx="4" fill="#8f6bff" stroke="${INK}" stroke-width="1.6"/><path d="M8 8V16M16 8V16" stroke="${INK}" stroke-width="1.2"/>`,
 pin:`<path d="M8 8Q12 2 16 8L16 21M8 8L8 21" fill="none" stroke="${INK}" stroke-width="4.5"/><path d="M8 8Q12 2 16 8L16 21M8 8L8 21" fill="none" stroke="#ffc93c" stroke-width="2.2"/>`,
 sciss:`<path d="M8 16L17 3M16 16L7 3" stroke="${INK}" stroke-width="4.5" fill="none"/><path d="M8 16L17 3M16 16L7 3" stroke="#ffc93c" stroke-width="2.2" fill="none"/><circle cx="7" cy="19" r="2.8" fill="none" stroke="#ff4f8b" stroke-width="2"/><circle cx="17" cy="19" r="2.8" fill="none" stroke="#ff4f8b" stroke-width="2"/>`,
 scarf:`<path d="M3 7Q12 14 21 7L22 12Q12 20 2 12Z" fill="#ff4f8b" stroke="${INK}" stroke-width="1.6"/>`,
 cape:`<path d="M8 3Q2 14 4 21L20 21Q22 14 16 3Z" fill="#ff4f8b" stroke="${INK}" stroke-width="1.6"/>`,
 crown:`<path d="M3 19L5 6L9 12L12 4L15 12L19 6L21 19Z" fill="#ffc93c" stroke="${INK}" stroke-width="1.6"/><circle cx="12" cy="14" r="1.6" fill="#ff4f8b"/>`,
 book:`<rect x="4" y="3" width="16" height="18" rx="2.5" fill="#3d8bff" stroke="${INK}" stroke-width="1.6"/><rect x="7.5" y="7" width="9" height="5" rx="1" fill="#fff"/>`,
 karte:`<rect x="5" y="3" width="14" height="18" rx="2.5" fill="#fff" stroke="${INK}" stroke-width="1.6"/><path d="M8 9H16M8 13H16M8 17H13" stroke="#8f6bff" stroke-width="1.6"/>`
};
const iconSpr=(k,px)=>wrapSvg(6*px,6*px,'0 0 24 24',ICONV[k]);
const cloudSpr=px=>wrapSvg(13*px,9*px,'0 0 52 36',`<path d="M12 31Q3 31 3 23Q3 16 11 15Q12 6 22 6Q29 6 32 12Q35 9 40 10Q47 12 46 19Q50 21 49 26Q48 31 41 31Z" fill="#fff" stroke="${INK}" stroke-width="2"/><ellipse cx="19" cy="21" rx="2" ry="2.7" fill="${INK}"/><ellipse cx="33" cy="21" rx="2" ry="2.7" fill="${INK}"/><ellipse cx="14" cy="25" rx="2.6" ry="1.6" fill="#ff8fb5"/><ellipse cx="38" cy="25" rx="2.6" ry="1.6" fill="#ff8fb5"/><path d="M23 25Q26 28 29 25" fill="none" stroke="${INK}" stroke-width="1.6"/>`);
const dropSpr=px=>wrapSvg(8*px,10*px,'0 0 32 40',`<path d="M16 3Q29 20 29 26A13 13 0 0 1 3 26Q3 20 16 3Z" fill="#29b6ff" stroke="${INK}" stroke-width="2"/><ellipse cx="11.5" cy="26" rx="1.8" ry="2.4" fill="${INK}"/><ellipse cx="20.5" cy="26" rx="1.8" ry="2.4" fill="${INK}"/><path d="M13.5 31Q16 33.5 18.5 31" fill="none" stroke="${INK}" stroke-width="1.5"/><path d="M11 13Q8 18 8 21" fill="none" stroke="#fff" stroke-width="2" opacity=".8"/>`);
const senpaiSpr=px=>heroSpr(6,0,px,'#7a4fd0');
const PALS=[
 {id:'kumo',name:'くもまる',role:'案内役',tip:'まよったら、まず先輩に聞いてみよう。'},
 {id:'shizuku',name:'しずく',role:'レッスンの相棒',tip:'レッスンは月25時間が目安。少しずつ色をぬろう。'},
 {id:'awa',name:'あわぴー',role:'シャンプーのなかま',tip:'お湯の温度と力かげんは、かならずお客様に聞こう。',need:'あわあわシャンプー',c:'#bfe9ff'},
 {id:'iro',name:'いろは',role:'カラーのなかま',tip:'ぬる前に、前回の履歴と頭皮の状態を確認しよう。',need:'リタッチ',c:'#ff8fc0'},
 {id:'spa',name:'ほぐりん',role:'ヘッドスパのなかま',tip:'力の強さと、気になる所を最初に聞こう。',need:'いやしのヘッドスパ',c:'#9eeac0'},
 {id:'kuru',name:'くるりん',role:'パーマのなかま',tip:'巻く前に、髪の状態と仕上がりの希望をそろえよう。',need:'くるくるパーマ',c:'#cdb8ff'},
 {id:'kira',name:'きらら',role:'セットのなかま',tip:'当日の服と予定を聞くと、似合うセットが決まる。',need:'きらめきセットアップ',c:'#ffe066'},
 {id:'choki',name:'ちょきまる',role:'カットのなかま',tip:'切る前に、長さを指で見せて確認しよう。',stage:4,c:'#ffb37a'},
 {id:'hapi',name:'はぴ',role:'指名のなかま',tip:'お見送りの前に、次回の提案をひとつ伝えよう。',stage:5,c:'#ff9fbf'}
];
function palSpr(p,px){
  if(p.id==='kumo')return cloudSpr(px*0.62);
  if(p.id==='shizuku')return dropSpr(px*0.8);
  const st=`stroke="${INK}" stroke-width="2"`;let b='';
  if(p.id==='kira')b=`<path d="M16 3L19.5 11.5L28.5 12.5L21.5 18.5L23.5 27.5L16 23L8.5 27.5L10.5 18.5L3.5 12.5L12.5 11.5Z" fill="${p.c}" ${st}/>`;
  else if(p.id==='hapi')b=`<path d="M16 28C4 20 4 9 10.5 7.5C13.5 7 16 10 16 10C16 10 18.5 7 21.5 7.5C28 9 28 20 16 28Z" fill="${p.c}" ${st}/>`;
  else if(p.id==='iro')b=`<path d="M16 3Q27 15 27 20A11 11 0 0 1 5 20Q5 15 16 3Z" fill="${p.c}" ${st}/>`;
  else{
    b=`<circle cx="16" cy="18" r="11" fill="${p.c}" ${st}/>`;
    if(p.id==='awa')b+=`<circle cx="6" cy="8" r="3" fill="#fff" ${st}/><circle cx="26" cy="6" r="2.2" fill="#fff" ${st}/>`;
    if(p.id==='spa')b=`<path d="M16 7Q22 1 24 6Q20 8 16 7Z" fill="#18c29c" ${st}/>`+b;
    if(p.id==='kuru')b=`<path d="M16 8C12 2 22 0 21 5C20 8 16 6 18 4" fill="none" ${st}/>`+b;
    if(p.id==='choki')b=`<path d="M8 10L5 1L13 7ZM24 10L27 1L19 7Z" fill="#ffc93c" ${st}/>`+b;
  }
  const y=p.id==='kira'?16:19;
  b+=`<ellipse cx="12.5" cy="${y}" rx="1.5" ry="2" fill="${INK}"/><ellipse cx="19.5" cy="${y}" rx="1.5" ry="2" fill="${INK}"/><path d="M14 ${y+3.5}Q16 ${y+5.5} 18 ${y+3.5}" fill="none" stroke="${INK}" stroke-width="1.4"/><ellipse cx="9.5" cy="${y+3}" rx="1.8" ry="1.1" fill="#ff5d9e" opacity=".55"/><ellipse cx="22.5" cy="${y+3}" rx="1.8" ry="1.1" fill="#ff5d9e" opacity=".55"/>`;
  return wrapSvg(8*px,8*px,'0 0 32 32',b);
}
