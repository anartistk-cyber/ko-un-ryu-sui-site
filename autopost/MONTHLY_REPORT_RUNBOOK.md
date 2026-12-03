# 3サイト月次レポートの作り方（月末の「取り込んで」のあとに続けて作る）

2026-12-03 藤津さん決定。定期タスク「3サイト月次レポート（毎月2〜10日 8:37／20:37）」は廃止した。
月次レポートは、藤津さんが「■10日・15日・20日・月末 数字出力」のページから**月末の確定値**を出力し、「取り込んで」と送った回に、取り込みに続けて作る。
流れ：月末の数字を取り込む → 3サイトの前月の数字を読む → 分析する → 直せるところは直す → レポートを出す（レポートは1つ）。
この文書は、廃止した定期タスクの指示を引き継いだもの。数字の取り方・形は `autopost/REPORT_RUNBOOK.md`（「数字の精度を保つ決まり」も）に従う。

## 0. 絶対に守ること
- サロンアンサー（salonanswer.com。公開の予約ページも含む）には、どの手段でもアクセスしない（2026-11-21〜）。数字は、取り込んだシートと記録だけから使う。
- パスワードは入力しない。ログインが切れていたら「未取得（理由）」と書く。数字を推測・創作しない。
- 客数・売上の金額、お客様の名前、キャストの個人名はレポートに書かない。「スタッフ」ではなく「キャスト」、「FLOWCLOUD」はスペースなし。事実は `autopost/FACTS.md` のみ。

## 1. 作るかどうかの確認
1. `autopost/reports/` に今月の日付の `*_monthly.md` があれば作成済み。作り直さない（藤津さんが「作り直して」と言ったときだけ）。
2. 材料がそろっているかを見る。
   - (a) スプレッドシート「行雲流水成績表_総評ログ」（id `1jGe6VWLiPHX1a9-K7ktWmiQLxEc82zOM8WXshnerzjs`）の「SalonAnswer月次_店舗指標」に、前月（「2026-11」の形）の FLOWCLOUD・glow の行があり、新規リピート率と来店動機_新規合計が入っている（＝月末の「取り込んで」の E で入る）。
   - (b) `autopost/reports/` に今月の日付の `*_hpb_salonanswer.md` があり、両店のHPB（クーポン別ネット予約数、または PV・ACR・予約数）が記録されている（＝毎月1日の「来店・予約の月次」一次・二重チェックで入る）。
3. (b) が無いときは、藤津さんに「HPBの数字がまだです。SALON BOARD にログインして『HPBの数字を読んで』と送ってください。先に、あるものだけで作りますか？」と聞く。あるものだけで作るときは、足りない項目を「未着」と明記する。
4. 二重チェックが済んでいない数字（記録に「二重チェック済」が無い）は「一次の値」と明記する。

## 2. 読むもの
`CLAUDE.md`、`autopost/REPORT_RUNBOOK.md`、`autopost/FACTS.md`、`autopost/reports/` の基準（2026-11-05_baseline.md、2026-11-05_rank_ai_speed_baseline.md、2026-11-05_hpb_coupon_review.md）と前月以降の週次・月次・今月の `*_hpb_salonanswer.md`、`autopost/UTM_LINKS.md`、`autopost/EFFECT_CHECKS.md`、`autopost/IMPROVEMENT_LOG.md` の前回の月次以降。

## 3. 数字の取得（期間はすべて前月1日〜末日にそろえる）
ログイン済みの Chrome（Claude in Chrome。使えなければアプリ内のブラウザ）で読む。自分で作ったタブだけ使い、終わったら閉じる。
- Search Console（3サイト）：`start_date=YYYYMMDD&end_date=YYYYMMDD` で期間を指定（できなければ直近28日を読み、その旨を明記）。クリック・表示回数・CTR・平均掲載順位、検索語とページの上位。`&metrics=CLICKS%2CIMPRESSIONS%2CPOSITION`・行数250で検索語ごとの順位を読み、基準の「固定キーワード表」を同じ語で更新して前回と並べる（新しく出てきた重要語は足す）。
- Search Console の生成AI機能レポート：3サイトの合計表示回数と上位ページ。旧ブログ記事が出ていれば古い価格・情報が無いか確認（/14644/ の対応の状態も）。
- GA4（プロパティ a55864419p561701981）：ページ別（ページ タイトルでサイトを分ける）、滞在時間、チャネル別・参照元/メディア別、キーイベントの種類別（cta_net_reserve／cta_tel／cta_line／cta_hotpepper／recruit_lead_saved）、AI経由の参照元（chatgpt.com／perplexity／claude.ai／gemini）の有無、UTMリンクごとのセッションとキーイベント、採用（recruit_form_start・recruit_lead_saved）。GA4 のタブではスクリーンショットを撮らない。海外のアクセスは判断から外す。値は「項目 -> 値 / 」の形で返す。
- 表示速度（PageSpeed Insights・スマホ）：3サイトの点数・LCP・FCP・TBT・CLS。前回と比べる。LCP 2.5秒超・性能90点未満なら原因を調べる。
- ヒートマップ（Microsoft Clarity・3プロジェクト・読み取りのみ）：クリックの多い要素、スクロールの深さ、デッドクリック／レイジクリック。
- Googleビジネスプロフィール（FLOWCLOUD・glow・行雲流水）：「パフォーマンス」の表示回数・通話・ルート検索・ウェブサイトのクリック。前月比。
- 来店・予約：今月の `*_hpb_salonanswer.md` から転記（HPB・ChatGPT成果。「未受領」ならそう書く）。新規の来店動機（人数と割合）と店舗全体の新規リピート率は、共有シート「SalonAnswer月次_店舗指標」の前月・前々月の行を Google_Sheets の get_values で読む（読み取りのみ）。記録と食い違うときは記録日時が新しいほうを使い、食い違いを報告に書く。

## 4. 分析して、直せるところは直す
- 見るもの：前月比、週次レポートで積み上げた気づき（`*_weekly.md`・EFFECT_CHECKS の判定）、HPBのACR・予約数と同条件の平均、新規の来店動機、流入元、検索語、表示速度、ヒートマップ。小さい数は「参考」と書き、断定しない。
- リポジトリ内で完結する改善（3サイトの文言・導線・構造化データ・llms.txt・表示速度）は、その場で実装して公開してよい（2026-11-17 藤津さん了承。ビルドと公開ゲートが通ったときのみ。手順は CLAUDE.md と各サイトの RUNBOOK）。入れた改善は EFFECT_CHECKS に1行足す。
- 外へ影響すること（GBP・HPB・SNS・LINE・サーバー・DNS・GA4/Search Console の設定・クーポンの変更）は実行しない。下書きを作り、`autopost/APPROVALS.md` の「OK待ち」に入れて、藤津さんの「OK 番号」を待つ。
- サイトの数字の更新（REPORT_RUNBOOK「周期」の4）：口コミ評価 `ratings` と休業日 `closed` の点検もこの回で行う。

## 5. レポート（1つ）
A. Docs「行雲流水 3サイト 分析レポート」（https://claude.ai/artifact/ApUHDmVrX3xZFbVVT3ncD4）の先頭、見出し直下に「YYYY年M月 本レポート」を追加する。
- 最初に「今月のまとめ（1ページ）」：①ひとこと ②今月の数字（HPBのACR・予約数と同条件の平均、新規の来店動機、店舗全体の新規リピート率、流入、検索、表示速度。前月比。表でよい）③修正した内容 ④新たにやること（優先順。誰が決めるか・効果をどう見るか）⑤クーポンの提案。
- まとめの最後に、一文「ここから下は、詳しい分析です。」を必ず置く（PDFの合体がこの一文を目印にする。変えない）。
- そのあとに詳しい分析（REPORT_RUNBOOK の形）。1・4・7・10月は四半期の見直し案も付ける。
- 編集は Claude_Docs の guide（topic.index・topic.editing。表や図は topic.charts）を読んでから update。

B. PDF（まとめ → グラフ → 詳しい分析 の1つ）：`autopost/tools/summary_pdf/README.md`「1つのPDFにする手順」に従う。Docs を PDF に書き出す → `data/*.json` を今月の数字に差し替えて `CHARTS_ONLY=1 bash render.sh <データのフォルダ> charts.pdf` → `python3 merge_report.py docs.pdf charts.pdf 行雲流水_分析レポート_YYYY-MM.pdf`。ページ数と各ページの先頭を確かめてから藤津さんへ送る（幹部への共有用）。PDF はコミットしない。

C. 2026-11-05 の非公開ページ「行雲流水 来店・予約まとめ」は更新しない。

## 6. 記録
1. `autopost/reports/YYYY-MM-DD_monthly.md`（今日の日付。これが「今月は作成済み」の目印）に数字の要約を保存（固定キーワード表・AI検索・表示速度・流入元・来店予約も）。
2. `autopost/IMPROVEMENT_LOG.md` に要約と「次にやる上位3つ」を追記。
3. `git fetch origin main` → `merge --ff-only FETCH_HEAD` → `push origin HEAD:main` → HEAD と FETCH_HEAD の一致を確認。パスワード・トークン・個人情報はコミットしない。

## 7. 報告（短く）
今月のひとこと、前月比の主な変化、実施した改善、次にやること、OK待ちに入れたもの、未取得・未着の項目、Docs の場所、PDF を送れたか。

## 抜けを防ぐ見張り
毎週日曜の定期タスク「3サイトレポート＆改善」が、5日を過ぎても今月の `*_monthly.md` が無いときに「月次がまだです」と通知する（その回では月次を作らない）。
