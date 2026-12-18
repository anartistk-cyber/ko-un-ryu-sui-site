import { useEffect, useState } from "react";

// 年末年始（2026/12/31〜2027/1/5 休み・1/6 から通常営業。autopost/FACTS.md）の期間限定のお知らせ。
// 公開済みHTMLには入れておき（表示の食い違いを避けるため最初の描画は常に表示）、
// 1/6 になったら画面を開いた時点で自動で消える。コード自体は 1/6 に外す（EFFECT_CHECKS）。
const END_MS = Date.parse("2027-01-05T23:59:59+09:00");

export function YearEndNotice({ left = false }: { left?: boolean }) {
  const [show, setShow] = useState(true);
  useEffect(() => {
    if (Date.now() > END_MS) setShow(false);
  }, []);
  if (!show) return null;
  return (
    <p className={left ? "yearend-notice is-left" : "yearend-notice"} role="note">
      <strong>年末年始のお知らせ</strong>
      12/31〜1/5はお休みをいただきます。この間のご連絡は、1/6（水）以降にお返事します。
    </p>
  );
}
