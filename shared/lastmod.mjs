// sitemap の lastmod を「ページの中身が変わった日」だけ更新する（毎回のビルド日にしない）。
// 検索エンジンは、いつも今日の日付になっている lastmod を信用しなくなるため。
// 埋め込みCSS（<style>…</style>）はハッシュに入れない：見た目のCSSを直しただけで、全ページの lastmod が今日になるのを防ぐ（2026-12-09）。
// mapFile（コミットする）：{"/path/":{"h":"中身のハッシュ","d":"YYYY-MM-DD"}}。ハッシュが変わらなければ日付を引き継ぐ。
import fs from 'fs';import path from 'path';import crypto from 'crypto';
export function makeLastmod(OUT,mapFile,todayStr){
  let m={};try{m=JSON.parse(fs.readFileSync(mapFile,'utf8'))}catch(e){}
  const next={};
  return {
    of(u){
      const f=path.join(OUT,u==='/'?'index.html':u.replace(/^\//,'')+'index.html');
      let h='';try{h=crypto.createHash('sha1').update(fs.readFileSync(f,'utf8').replace(/<style>[\s\S]*?<\/style>/g,'')).digest('hex').slice(0,12)}catch(e){}
      const o=m[u];const d=(o&&o.h===h&&h&&o.d)?o.d:todayStr;
      next[u]={h,d};return d;
    },
    save(){fs.writeFileSync(mapFile,JSON.stringify(next,null,1)+'\n')}
  };
}
