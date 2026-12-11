import { useEffect, type ReactNode } from "react";
import { Link } from "wouter";
import { ArrowLeft, Sparkles } from "lucide-react";
import { MATCH_ENTRY } from "../lib/match";
import { MatchStrip } from "./MatchCta";
import { trackClick } from "../lib/track";
import { imgDims } from "../lib/imgDims";
import { lineConsultHref } from "../lib/line";

export const SITE = "https://ko-un-ryu-sui.com";
// 公式LINEへ。押すとトークの入力欄に記入用の文面が入る（lib/line.ts）。友だち追加だけのURLは LINE_FRIEND_URL。
export const LINE_URL = lineConsultHref();
// 採用マッチング診断（外部アプリ）への自社ドメインの入口（/match/）。外部アプリのURLは lib/match.ts の1か所だけで管理する
export const MATCH_URL = MATCH_ENTRY;
const logoPath = "/images/company-logo_s210.jpg";

// ページ名（<div data-pg>）：ページごとの色を出し分ける（index.css の「採用サブページ：ページごとの色」）。/recruit/newgrad→recruit-newgrad、/blog/xxx→blog、/faq→faq
export const pgOf = (path: string) => path.split("/").filter(Boolean).slice(0, path.startsWith("/blog") ? 1 : 2).join("-") || "home";

export function setMeta(opts: { title: string; description: string; path: string; jsonLd?: object; image?: string }) {
  document.title = opts.title;
  const set = (sel: string, v: string) => document.querySelector<HTMLMetaElement>(sel)?.setAttribute("content", v);
  set('meta[name="description"]', opts.description);
  set('meta[property="og:title"]', opts.title);
  set('meta[property="og:description"]', opts.description);
  set('meta[property="og:url"]', SITE + opts.path);
  if (opts.image) set('meta[property="og:image"]', SITE + opts.image);
  document.querySelector<HTMLLinkElement>('link[rel="canonical"]')?.setAttribute("href", SITE + opts.path);
}

export function SubPage({ children, title, description, path, image }: { children: ReactNode; title: string; description: string; path: string; image?: string }) {
  useEffect(() => { setMeta({ title, description, path, image }); window.scrollTo(0, 0); }, [title, description, path, image]);
  const crumbs = { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: [
    { "@type": "ListItem", position: 1, name: "採用トップ", item: SITE + "/" },
    { "@type": "ListItem", position: 2, name: title.split("｜")[0], item: SITE + path }] };
  return (
    <div className="job-detail-page sub-page" data-pg={pgOf(path)}>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(crumbs) }} />
      <header className="job-detail-header" onClick={trackClick}>
        <Link href="/" className="privacy-brand" aria-label="行雲流水 採用サイト トップへ">
          <img src={logoPath} alt="株式会社 行雲流水 ko-un-ryu-sui ロゴ" {...imgDims(logoPath)} />
          <span />
          <small>RECRUITMENT</small>
        </Link>
        <a className="header-match" href={MATCH_ENTRY} target="_blank" rel="noopener noreferrer" data-track="match" data-placement="subheader"><Sparkles size={15} aria-hidden="true" /> 7問の適性診断</a>
        <Link href="/" className="privacy-back">トップへ戻る <ArrowLeft size={15} aria-hidden="true" /></Link>
      </header>
      {children}
      <MatchStrip lineHref={LINE_URL} placement="subpage" selfTrack />
      <div className="mobile-cta" aria-label="診断・LINE・見学のショートカット" onClick={trackClick}><a className="mobile-match" href={MATCH_ENTRY} target="_blank" rel="noopener noreferrer" data-track="match" data-placement="sticky-sub"><Sparkles size={15} aria-hidden="true" />7問の診断</a><a className="mobile-line" href={LINE_URL} target="_blank" rel="noreferrer" data-track="line" data-placement="sticky-sub">LINE相談</a><a className="mobile-email" href="/?c=visit#contact" data-track="consult" data-placement="sticky-sub">見学</a></div>
      <footer className="privacy-footer"><span>© KOUNRYUSUI CO., LTD.</span><span className="sub-official"><a href="https://www.flowcloud.net/" target="_blank" rel="noreferrer">FLOWCLOUD公式サイト</a><a href="https://glow-izumiotsu.jp/" target="_blank" rel="noreferrer">glow公式サイト</a><Link href="/">採用トップ</Link><Link href="/recruit/">募集職種一覧</Link><Link href="/area">勤務エリア</Link><Link href="/school">美容学校の学生の方へ</Link><Link href="/recruit/student">高校生・美容学生</Link><Link href="/recruit/newgrad">新卒採用</Link><Link href="/recruit/career">中途採用</Link><Link href="/workstyle">働き方（休み・教育）</Link><Link href="/visit">見学・体験の流れ</Link><a href={MATCH_URL} target="_blank" rel="noopener noreferrer">採用マッチング診断（7問）</a><Link href="/faq">よくある質問</Link></span><p className="footer-note">※給与の条件などは2027年4月からです。</p></footer>
    </div>
  );
}
