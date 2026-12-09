// デジタルパンフレット（2028年4月入社の方向け・WEB版。藤津さん作成の外部ページ。2026-12-09 藤津さん「このサイトにもとぶようにできる？」）
//
// サイトには、外部ページのURLではなく「自社ドメインの入口」BOOK_ENTRY（/book/）だけを載せる（診断の /match/ と同じ作り）。
// 外部ページのURLが変わったり止まったりしても、リンク切れにならないための仕組み。
//   ・URLが変わったとき：BOOK_APP_URL をここで1か所だけ直す（公開は次の毎時の取り込み）。
export const BOOK_ENTRY = "/book/";
export const BOOK_APP_URL = "https://kounryusui-recruit-2028-book.flowcloudcast.chatgpt.site/";
// 表示名（リンクの文言をここにそろえる）
export const BOOK_LABEL = "デジタルパンフレット（2028年4月入社・WEB版）";
