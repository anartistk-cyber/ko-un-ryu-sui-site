# 記事の調査・分析ログ（実行のたびに追記する）

## 狙う検索語（地域×対象）
- 地域：泉大津／岸和田／高石／和泉／和泉府中／和泉中央／春木／羽衣／堺／泉佐野／貝塚／南大阪／泉州
- 対象：求職中の美容師／美容学生／美容師を目指す高校生／美容専門学生／新卒／中途／復職
- 学校：高津美容専門学校／関西美容専門学校／ヴェールルージュ美容専門学校／ルトーア美容専門学校／小出美容専門学校／西日本ヘアメイクカレッジ／ベルエベル美容専門学校／バンタン

## カバー済みテーマ（2026-10-31時点）
- taiken-guide（見学・体験と選考）／one-year-debut-curriculum（1年デビューの教育）／hayaban-osoban（早番・遅番）／shoninkyu-teate（初任給・手当）／student-baito（学生アルバイト）／salon-erabi-checklist（サロン選び）／tenshoku-point（転職のポイント）
- 固定ページ：/area /school /recruit/student /recruit/newgrad /recruit/career /jobs/*

## 未着手の候補
- 岸和田・和泉・堺から泉大津に通う美容師の働き方／高校生が美容師になるまでの道／美容学校の選び方と就職活動の時期／ブランクのある美容師の復職準備／固定残業代の見方／休日と有給の見方／美容師の1日の流れ（早番・遅番）／ヘッドスパ・髪質改善など技術を伸ばす学び方（教育の事実の範囲で）

## 実行ログ

## 週次サイト分析 2026-11-01（3サイト・初回ベースライン）
- 採用サイト: title/description/OGP/FAQ/JobPosting/HairSalon構造化データ・llms.txt・sitemap（22URL）・robots 良好。検索「泉大津 美容師 求人」上位は求人媒体（Job-medley/エン/Indeed等）が占め、ko-un-ryu-sui.com は上位10に未表示。→ ロングテール記事を継続。
- 実施: ①ブログ記事に目次（見出し3つ以上）を追加 ②4見出し以上の記事の中盤に見学/LINE CTAを挿入 ③llms.txtに /faq /workstyle /visit と記事一覧を追加 ④sitemap lastmodを更新
- セキュリティ: HSTS/nosniff/X-Frame/Referrer-Policy 設定済み。未設定: Content-Security-Policy、Permissions-Policy（HSTSにincludeSubDomains/preloadなし）→ 提案（サーバー設定のため要承認）。contact.php は Origin検証・IPレート制限あり。
- 次回: 記事1本追加の効果確認、画像重量（site/images 300KB超5枚）の圧縮、Search Console確認のお願い。

## 実行ログ 2026-11-01（追加分）
- 記事追加: tsukin-kishiwada-izumi-sakai ／ 狙い: 岸和田・和泉・堺 美容師 求人 通勤 ／ 切り口: 交通費・家賃補助(上限1万円・要相談)と早番遅番。通勤時間は未確認のため記載せず。
- カバー済みテーマに追加: tsukin-kishiwada-izumi-sakai
- 画像圧縮: 300KB超の写真7枚を幅1600以下・品質78に（計約2.4MB→約1.5MB）。
- server-files/htaccess-new-domain に Permissions-Policy を追記（※サーバーへの反映は藤津さんの手動アップロードが必要。CSPはGA/インラインスクリプトに影響するため未追加）。

## 実行ログ 2026-11-02（月）
- 調査: 「泉大津 美容師 求人 新卒」上位は求人媒体（キャリアマップ/Job-medley/エン/ハローワーク等）。ko-un-ryu-sui.com は上位に未表示。美容学生の就職活動検索は教育・PR記事が中心。→ ロングテール記事を継続。
- 記事追加: kyujitsu-yukyu-minikata ／ 狙い: 美容師 休日 有給 求人 見方 ／ 切り口: 年間休日104日・完全週休2日制とのちがい・有給取得率100%など確認済み事実のみ。
- カバー済みテーマに追加: kyujitsu-yukyu-minikata
- 既存記事改善: 今回は見送り（次回実施）。
- 改善（11/2・ユーザー指示）: ①tenshoku-point を FACTS/サイト本文と照合し、冒頭に結論・固定残業代の記載・内部リンクCTAを追加（dateは変更なし）②shoninkyu-teate/hayaban-osoban等3記事の ctas に kyujitsu-yukyu-minikata を追加 ③/faq の休日・有給項目に記事リンク、「有給は取れていますか」を追加（取得率100%・勤続6.0年は2025年度実績）。
- 訂正(11/2): 直前のコミットは faq.tsx の記述ミスでビルドが失敗したまま旧dist を公開していた（実害なし：旧版が残っただけ）。修正して再ビルド・ゲート通過後に再公開。教訓: ビルドは `| tail` に通さず終了コードで判定する。
- 記事追加(11/2・ユーザー指示で2本目): kotei-zangyo-minikata ／ 狙い: 美容師 固定残業代 見方 求人 ／ 切り口: 新卒27万(24万+3万・15時間分)とスタイリスト以上5万円(25時間分)の内訳、確認3点。時給換算などの計算は創作を避け記載せず。
- カバー済みテーマに追加: kyujitsu-yukyu-minikata／kotei-zangyo-minikata
- 引き継ぎメモ: autopost/HANDOFF_ホームページ最適化と移転_2026-11-02.md（◆ホームページ最適化と移転 のチャットはこの環境から見えず、メモをリポジトリに保存）。
- 2026-11-02 FAQ: 試用期間の表記をFACTSに合わせ統一（スタイリスト・アシスタントは試用期間なし・6か月有期）。給与例27万円はFACTSと整合を確認。

## 実行ログ 2026-11-04（水・自動実行）
- 準備: ローカルcloneがorigin/mainと無関係な履歴だったため、origin/mainから作業ブランチを作成して実施。
- 調査: 「泉大津 美容師 求人 新卒 美容学生」上位は求人媒体（Job-medley/キャリアマップ/エン/ハローワーク等）。「美容学生 就職活動 サロン見学」は進学情報サイト・就職支援の記事が中心で、見学時の質問リスト型は薄い。ko-un-ryu-sui.com は上位に未表示。
- 記事追加: gakusei-kengaku-kakunin ／ 狙い: 美容学生 サロン見学 確認 就職先選び ／ 切り口: 見学で聞く6項目（給与内訳・休み・勤務時間と練習・教育・選考・勤続）。事実はFACTS.mdのみ。
- カバー済みテーマに追加: gakusei-kengaku-kakunin
- 既存記事改善: 今回は見送り（次回実施）。金曜ではないため週次レビューなし。
- 検証: sitemap 26URL／vite build／prerender／publish-gate すべて成功。

## 実行ログ 2026-11-06（金・自動実行）
- 準備: リポジトリは既にclone済み・origin/mainと同期。add_repo/register_repo_rootのツールはこの環境に無く、スコープ済みのためそのまま作業。
- 調査: WebSearchはこの回は未実施（ツール未ロードのため）。11/1・11/4の調査結果（上位は求人媒体、ko-un-ryu-sui.comは未表示）を踏襲。
- 記事追加: fukushoku-salon-erabi ／ 狙い: 美容師 復職 ブランク サロン選び 泉大津 ／ 切り口: 働き方の形・勤務時間・練習の扱い・教育・体験の5つの確認点。パートの時給は FACTS.md に無いため記載せず（要相談）。事実はFACTS.mdのみ。
- カバー済みテーマに追加: fukushoku-salon-erabi
- 既存記事改善: salon-erabi-checklist に冒頭の結論文と関連記事CTA2件を追加（dateは変更なし、FACTSとのずれなし）。
- 検証: sitemap 27URL／vite build／prerender／publish-gate すべて成功（終了コード確認）。export-site.sh 75ファイル。

### 今週の振り返り（11/1〜11/6）
- 追加記事: tsukin-kishiwada-izumi-sakai／kyujitsu-yukyu-minikata／kotei-zangyo-minikata／gakusei-kengaku-kakunin／fukushoku-salon-erabi（計5本。ブログは合計12本）。
- 検索順位: 「泉大津 美容師 求人」系は求人媒体が上位で、自サイトは上位10に未表示。ロングテール（確認点・見方型）を継続。
- 来週の改善案: ①タイトルは「〜の見方」「確認したい◯つ」型を継続 ②高校生向け（美容師になるまでの道）と和泉・堺・高石の地域別記事が未着手 ③FAQに復職・ブランクの記事リンクを追加 ④パート条件（時給等）をFACTS.mdに追加するようオーナー確認を依頼 ⑤Search Consoleでの掲載順位確認（要オーナー）。
- 追記(11/6): オーナー確認によりパート時給はJrスタイリスト1,600円〜／スタイリスト1,800円〜が正。FACTS.mdに追記。サイト・記事の変更なし（復職記事は時給非掲載のまま）。

## 実行ログ 2026-11-07（土・藤津さん指示：3サイト分のブログ）
- 調査: 「奨学金 美容師 就職」で、奨学金を返済中の美容学生向けに就職先で確認する点を整理した記事は薄い（制度の解説・返還の相談先の記事が中心）。ko-un-ryu-sui.com は未表示。→ 確認点型でロングテールを狙う。
- 記事追加: shougakukin-hensai-salon-erabi ／ 狙い: 美容学生 奨学金 返済 就職先 確認 ／ 切り口: 月給の内訳・休みと勤務時間・交通費家賃補助・返済サポートの条件・練習と講習の費用の5つ。事実はFACTS.mdのみ（返済サポートは「あり・対象/金額/期間は要相談」とし、金額・条件は書かず）。奨学金制度そのものの数字・規則は書いていない。
- カバー済みテーマに追加: shougakukin-hensai-salon-erabi（給与・待遇）
- バナー: make-banner.mjs に タイトル中の `\n` を改行にする機能を追加（長い題名が「就職先／で」のように泣き別れるのを防ぐ）。
- 検証: sitemap 29URL／vite build／prerender／publish-gate すべて終了コード0。export-site.sh 83ファイル・manifest不一致0。
- 次回（月曜の自動実行）: 高校生向け（美容師になるまでの道）／和泉・堺・高石の地域別記事。効果は2〜4週間後に Search Console で「奨学金」を含む検索語の表示を確認。

## 実行ログ 2026-11-09（月・自動実行）
- 準備: ローカルcloneがorigin/mainと無関係な履歴だったため、origin/mainから作業ブランチを作成。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。
- 調査: 「高校生 美容師になるには」は進学情報サイト中心、「泉大津 美容師 求人 高校生 アルバイト」は求人媒体中心。ko-un-ryu-sui.com は上位10に未表示。→ 高校生向けに「進路を決める前にできること」型の記事を追加。
- 記事追加: koukousei-biyoushi-susumikata ／ 狙い: 美容師 高校生 進路 サロン 体験 ／ 切り口: 知る・体験する・学生アルバイト・条件を見る の4つ。事実はFACTS.mdのみ（学生アルバイトは高校1年生〜、時給1,300円〜はサイトの既存記事どおり）。
- カバー済みテーマに追加: koukousei-biyoushi-susumikata（高校生）
- 既存記事改善: student-baito（最古）をFACTSと照合しずれなし。ctasに新記事を追加（dateは変更なし）。
- 検証: sitemap 30URL／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 和泉・堺・高石の地域別記事。金曜ではないため週次レビューなし。

## 実行ログ 2026-11-11（水・自動実行）
- 準備: リポジトリはclone済み・origin/mainと同期。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施（node_modules未導入だったため）。
- 調査: 「高石 堺 美容師 求人 泉大津 通勤」上位は求人媒体（キャリアマップ/Job-medley/ハローワーク）。ko-un-ryu-sui.com は上位に未表示（Job-medleyにFLOWCLOUDのパート求人は表示）。地域×通勤は tsukin-kishiwada-izumi-sakai で既出のため、別の疑問へ切り替え。
- 記事追加: yuki-koyo-shiyo-kikan-minikata ／ 狙い: 美容師 求人 有期雇用 試用期間 見方 ／ 切り口: 試用期間の有無・契約期間とその先・休みと有給の始まり・社会保険と勤続の4点。事実はFACTS.mdのみ。契約更新の条件はFACTSに無いため「見学・相談時にご質問ください」とし書かず。
- カバー済みテーマに追加: yuki-koyo-shiyo-kikan-minikata（雇用形態）
- 既存記事改善: 11/9に実施済みのため今回は見送り（次回実施）。金曜ではないため週次レビューなし。
- 検証: sitemap 31URL／npm ci／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 和泉・堺・高石の地域別（通勤以外の切り口）／美容学校の選び方と就職活動の時期（時期の事実はFACTSに無いため要確認）。

## 実行ログ 2026-11-13（金・自動実行）
- 準備: リポジトリはclone済み・origin/mainと同期。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: 「美容学生 就職活動 いつから 見学 時期」は進学情報サイト中心、「泉大津 美容師 求人 和泉 堺」は求人媒体（Job-medley/キャリアマップ/Indeed）中心。ko-un-ryu-sui.com は上位に未表示（Job-medleyにFLOWCLOUDのパート求人は表示）。就職活動の時期はFACTSに無いため見送り。
- 記事追加: shouyo-minikata-biyoushi ／ 狙い: 美容師 求人 賞与 見方 ／ 切り口: 支給の時期と回数（年2回10月・4月）・支給条件（目標達成）・月給と手当との関係・有期雇用との関係の4点。事実はFACTS.mdのみ。賞与の金額・最初の賞与の時期・有期雇用での扱いはFACTSに無いため「見学・相談時にご質問ください」とし書かず。shoninkyu-teate（手当全体）との重複を避け、賞与に絞った。
- カバー済みテーマに追加: shouyo-minikata-biyoushi（給与・待遇／賞与）
- 既存記事改善: 最古の記事 tenshoku-point をFACTSと照合しずれなし。ctasに新記事を追加（dateは変更なし）。
- 検証: sitemap 32URL／npm ci／vite build／prerender／publish-gate すべて終了コード0。export-site.sh 89ファイル。

### 今週の振り返り（11/9〜11/13）
- 追加記事: koukousei-biyoushi-susumikata（11/9）／yuki-koyo-shiyo-kikan-minikata（11/11）／shouyo-minikata-biyoushi（11/13）の計3本。ブログは合計15本。
- 検索順位: 「泉大津 美容師 求人」系は求人媒体が上位で、自サイトは上位10に未表示。引き続きロングテール（見方・確認点型）で積む。
- 学び: 「〜の見方。確認したい◯つ」型は給与・待遇系（固定残業代・休日・有期雇用・賞与）で一通り揃った。次は地域別・対象別に広げる。
- 来週の改善案: ①和泉・堺・高石の地域別記事（通勤以外の切り口。通勤時間は未確認のため書かない） ②美容学校の選び方と就職活動の時期（時期の事実をオーナーに確認） ③FAQに賞与・有期雇用の記事リンク追加 ④在籍人数・平均年齢（FACTS 11/12）を使った「サロンの規模・雰囲気の見方」記事（平均年齢と平均勤続年数の組み合わせは誤解を招くため扱いに注意） ⑤Search Consoleでの掲載順位確認（要オーナー）。

## 実行ログ 2026-11-16（月・自動実行）
- 準備: リポジトリはclone済み・origin/mainと同期（HEADがdetachedだったためmainへ切替）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: 「美容師 就職 サロンの規模 人数 雰囲気」は進学情報サイト・求人媒体（Job-medley等）中心、「泉大津 美容師 求人 雰囲気 スタッフ人数」も求人媒体（キャリアマップ/Job-medley/エン/Indeed）中心。ko-un-ryu-sui.com は上位に未表示。人数の内訳と見学での見方を結ぶ記事は薄い。
- 記事追加: salon-ninzu-funiki-minikata ／ 狙い: 美容室 人数 雰囲気 見学 美容師 就職 ／ 切り口: 在籍人数と雇用形態の内訳・年齢層と先輩との距離・見学体験で見る・シフトと教育時間の4点。事実はFACTS.mdのみ（正社員5名・アルバイト8名・キャスト平均年齢23歳）。平均年齢と平均勤続年数は誤解を招くため同じ記事に並べず、店舗別人数・バックオフィス人数はFACTSに無いため「見学・相談時にご案内」とした。
- カバー済みテーマに追加: salon-ninzu-funiki-minikata（就職活動／サロンの規模・雰囲気）
- 既存記事改善: 11/13に実施済みのため今回は見送り（次回実施）。金曜ではないため週次レビューなし。
- 検証: sitemap 33URL／npm ci／vite build／prerender／publish-gate すべて終了コード0。export-site.sh 92ファイル。
- 次回: 和泉・堺・高石の地域別（通勤以外の切り口）／美容学校の選び方と就職活動の時期（時期の事実をオーナーに確認）。

## 実行ログ 2026-11-18（水・自動実行）
- 準備: リポジトリはclone済み・origin/mainと同期。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: 「美容師 就職 保護者 親 心配」は進学情報・転職媒体の一般論が中心、「泉大津 美容師 求人 新卒 美容学生 見学」は求人媒体（Job-medley/キャリアマップ/Indeed/エン）中心。ko-un-ryu-sui.com は上位に未表示。保護者視点で就職先の確認点をまとめた記事は薄く、自サイトにも未着手。
- 記事追加: hogosha-biyoushi-shuushoku-shinpai ／ 狙い: 美容師 就職 保護者 親 心配 サロン ／ 切り口: 休み・給与の内訳・社会保険と雇用・勤務時間と練習・通勤と環境の5点。事実はFACTS.mdのみ。契約更新の条件・保護者の見学同伴可否・通勤時間は未確認のため書かず「見学・相談時にご案内」とした。
- カバー済みテーマに追加: hogosha-biyoushi-shuushoku-shinpai（就職活動／保護者）
- 既存記事改善: 古い記事 salon-erabi-checklist をFACTSと照合しずれなし。ctasに新記事を追加（dateは変更なし）。
- 検証: sitemap 34URL／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 和泉・堺・高石の地域別（通勤以外の切り口）／美容学校の選び方と就職活動の時期（時期の事実をオーナーに確認）。金曜ではないため週次レビューなし。

### 運用変更 2026-11-18（藤津さん指示）
- 投稿日を 月・火・木・土・日 に変更。曜日テーマ（月 就職活動／火 教育・技術／木 働き方・待遇／土 体験・見学／日 地域・暮らし）とハッシュタグ（記事の `tags`）を導入。詳細は CONTENT_PLAN.md、手順は RUNBOOK.md。
- 画像・動画：人物が写ってもOK・店内の雰囲気が実際と同じならOK（FACTS.md更新）。scripts/make-video.mjs を追加（写真から約15秒の動画）、記事の本文に video ブロックを追加。
- コード：Post に tags、Blog.tsx で記事末尾に表示＋keywords。vite build／prerender／publish-gate OK。
- 初回のタグ付き記事：hogosha-biyoushi-shuushoku-shinpai（日曜テーマ寄りの内容）。Instagram下書きは autopost/sns/ に置いた（未投稿）。

## 実行ログ 2026-11-19（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／パート美容師の時給の見方。
- 準備: clone済み（HEAD detached→main・origin/mainと同期）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: 「美容師 パート 時給 求人 見方 泉大津」上位は求人媒体（Job-medley/エン/Indeed/タウンワーク）中心。ko-un-ryu-sui.com は上位に未表示（Job-medleyにFLOWCLOUDのパート求人は表示）。時給の読み方（区分・交通費・勤務条件）を整理した記事は薄い。
- 記事追加: part-biyoushi-jikyu-minikata ／ 狙い: 美容師 パート 時給 見方 復職 ／ 切り口: 時給の区分・交通費・勤務日数と時間帯・聞いておきたいことの4点。事実はFACTS.mdのみ（パートJr1,600円〜／スタイリスト1,800円〜、パート交通費は通勤圏外の方のみ上限10,000円）。パートの有給・社会保険・勤務日数は未確認のため「個別にご案内・要相談」とし、時給からの月収換算もしていない。
- タグ: 行雲流水／美容師求人／働き方／パート美容師／時給／泉大津美容師／復職（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（glow店内）＋動画1本（FLOWCLOUD店内・glow店内・シャンプーブローの写真から約15秒・241KB・AI生成なし）。
- Instagram下書き: autopost/sns/part-biyoushi-jikyu-minikata.md（未投稿）。
- カバー済みテーマに追加: part-biyoushi-jikyu-minikata（給与・待遇／パート）
- 既存記事改善: 11/18に実施済みのため今回は見送り。日曜ではないため週次レビューなし。
- 検証: sitemap 35URL／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 金曜は週次レビューのみ。土曜は体験・見学、日曜は地域・暮らし（和泉・堺・高石の地域別）。

## 実行ログ 2026-11-21（土・自動実行）
- 曜日／テーマ：土＝体験・見学／夜のレッスン体験（19:20〜20:20・開催日の違い）。
- 準備: clone済み（detached→main・origin/mainと同期）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲：上位は求人媒体、ko-un-ryu-sui.comは上位10に未表示）。taiken-guide（体験の全体像）と重複しないよう、レッスン体験に絞った。
- 記事追加: lesson-taiken-yoru-minikata ／ 狙い: 美容師 レッスン体験 サロン見学 美容学生 ／ 切り口: 開催日の違い・教育の枠（月25時間）・選考との関係・聞きたいことの4点。事実はFACTS.mdのみ。レッスンの具体的内容・持ち物・服装は未確認のため「申込み時にご案内／要相談」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／レッスン体験／美容学生／泉大津美容師（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（研修・ミーティング・シャンプーブースの写真から約15秒・243KB・AI生成なし）。
- Instagram下書き: autopost/sns/lesson-taiken-yoru-minikata.md（未投稿）。
- カバー済みテーマに追加: lesson-taiken-yoru-minikata（体験・見学／レッスン体験）
- 既存記事改善: 日曜ではないため週次レビューなし。
- 検証: sitemap 37URL／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 日曜は地域・暮らし（和泉・堺・高石の地域別）＋週次レビュー。

## 実行ログ 2026-11-22（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／泉大津で美容師として暮らし、働く（駅近・休み・住まい）。
- 準備: clone済み（detached→main・origin/mainと同期）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲：上位は求人媒体、ko-un-ryu-sui.comは上位10に未表示）。tsukin-kishiwada-izumi-sakai（通勤）・hayaban-osoban と重複しないよう、暮らし目線（駅近・休みのリズム・住まい補助・地元で見学）に絞った。
- 記事追加: izumiotsu-kurashi-hataraku-minikata ／ 狙い: 泉大津 美容師 働く 暮らし 地元 就職 保護者 ／ 切り口: 駅からの近さ・休みと勤務時間・住まいと通勤のサポート・地元で見学の4点。事実はFACTS.mdのみ。自宅からの通勤時間・周辺環境は未確認のため書かず「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／泉大津／泉州／泉大津美容師／地元で就職／保護者（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（FLOWCLOUD外観）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観の写真から約15秒・248KB・AI生成なし）。
- Instagram下書き: autopost/sns/izumiotsu-kurashi-hataraku-minikata.md（未投稿）。
- カバー済みテーマに追加: izumiotsu-kurashi-hataraku-minikata（地域・暮らし／泉大津で暮らし働く）
- 週次レビュー（既存記事の改善）: ①taiken-guide のctasに lesson-taiken-yoru-minikata・gakusei-kengaku-kakunin を追加 ②tsukin-kishiwada-izumi-sakai のctasに新記事を追加。FACTSとの照合：月20時間／90名／年中無休／19:00最終受付などの古い表記は全記事で該当なし。dateは変更なし。
- 検証: sitemap 38URL／vite build／prerender／publish-gate すべて終了コード0。export-site.sh 106ファイル。
- 数字（Search Console・GA4）はクラウドのみの実行のため「未取得」。推測しない。
- 次回: 月曜は就職活動、火曜は教育・技術。今週の軸（11/23〜）は BLOG_NETWORK の表のとおり「年末に向けて髪を整える」（採用は年末の繁忙期の働き方・FACTSの範囲）。

## 実行ログ 2026-11-23（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／サロン見学のあとの比べ方（今週の軸「年末に向けて」：年末年始休暇を比較例に使用）。
- 準備: clone済み（detached→origin/mainに揃えた）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: 「美容学生 就職活動 サロン選び 年末 見学 いつから」は進学情報サイト・求人媒体（rikunabi等）中心。見学後の比べ方（比較メモ）に絞った記事は薄い。ko-un-ryu-sui.com の表示は未確認。就活の時期はFACTSに無いため書かず。
- 記事追加: kengaku-hikaku-memo-minikata ／ 狙い: 美容学生 サロン見学 比較 就活 新卒 ／ 切り口: 項目をそろえる・数字は内訳まで・感じたことは別欄・暮らしで最後に比べる の4ステップ。事実はFACTS.mdのみ（新卒28万の内訳・年間休日104日・年末年始休暇4日・勤務時間・月25時間）。
- タグ: 行雲流水／美容師求人／美容学生／就活／サロン見学／比較／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（FLOWCLOUD店内）＋動画1本（FLOWCLOUD店内・glow店内・glow受付の写真から約15秒・262KB・AI生成なし）。
- カバー済みテーマに追加: kengaku-hikaku-memo-minikata（就職活動／見学後の比較）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram下書きは作らない（11/22指示）。
- 検証: sitemap／vite build／prerender／publish-gate すべて終了コード0。
- 次回: 火曜は教育・技術。

## 実行ログ 2026-11-24（火・自動実行）
- 曜日／テーマ：火＝教育・技術／入社1年目の冬（11〜3月）のカット理論とウィッグカットの練習（今週の軸「年末に向けて」に合わせ、冬の時期の学びに絞った）。
- 準備: clone済み（main・origin/mainと同期）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。one-year-debut-curriculum（年間の全体像）・lesson-taiken-yoru-minikata（夜のレッスン体験）と重複しないよう、冬の時期（カット理論11〜3月）と練習の枠の見方に絞った。他2サイトの直近タイトルとの被りなし。
- 記事追加: fuyu-cut-wig-renshu-minikata ／ 狙い: 美容師 新卒 教育 カット練習 ウィッグ 1年目 ／ 切り口: 理論の季節割り・ウィッグカット通年・月25時間とレッスンの種類・確認3点。事実はFACTS.mdのみ（理論の時期、2年目の60スタイル／80名、月25時間、コタアカデミー、勤務時間内、講習費）。冬の具体的な練習内容・1日の流れは未確認のため「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／カット理論／ウィッグカット／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（gallery-lesson-wig）＋動画1本（ウィッグ・カットのレッスン・研修サロンの写真から約15秒・296KB・AI生成なし）。
- カバー済みテーマに追加: fuyu-cut-wig-renshu-minikata（教育・技術／1年目の冬のカット理論）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 40URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-11-26（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／年末の忙しい時期の働き方の確かめ方（今週の軸「年末の繁忙期の働き方」）。
- 準備: main に ff 同期。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま作業。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。kyujitsu-yukyu-minikata・hayaban-osoban と重複しないよう、年末の時期に4点（営業時間と最終受付・定休と不定休・年末年始休暇・練習の扱い）を並べる切り口にした。
- 記事追加: nenmatsu-hataraku-kakunin-minikata ／ 狙い: 美容師 年末 働き方 勤務時間 休み 求人 ／ 事実はFACTS.mdのみ（営業9:00〜20:00・最終受付18:00・早番遅番・朝礼・月火定休・不定休・年末年始休暇4日・年間休日104日・有給・取得率100%・勤続6.0年・月25時間・練習は勤務時間内）。「年末は忙しくなりやすい」は一般論として書き、自社の繁忙の事実は書いていない。
- タグ: 行雲流水／美容師求人／働き方／年末年始／勤務時間／休み／転職（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（gallery-exterior）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観から約15秒・264KB・AI生成なし）。
- カバー済みテーマに追加: nenmatsu-hataraku-kakunin-minikata（働き方・待遇／年末の働き方の確認点）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 42URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得。
- 次回: 土曜は体験・見学。

## 実行ログ 2026-11-28（土・自動実行）
- 曜日／テーマ：土＝体験・見学／キャスト体験は1時間から（朝礼・準備・勤務の流れと体験の日をそろえる）。週の軸は「年末に向けて」の最終日。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。taiken-guide（体験全体）・lesson-taiken-yoru-minikata（夜のレッスン体験）・gakusei-kengaku-kakunin・kengaku-hikaku-memo-minikata と重複しないよう、昼間のキャスト体験に絞った。
- 記事追加: cast-taiken-1jikan-minikata ／ 狙い: 美容学生 サロン見学 キャスト体験 1時間 ／ 事実はFACTS.mdのみ（キャスト体験8:30〜17:30の間で1時間から・営業9:00〜20:00・早番遅番・朝礼8:40/11:15・準備朝礼片付け練習は勤務時間内・定休月火不定休・最終受付18:00・月25時間・選考は見学→面接→採用で説明会・採用試験は体験会参加者対象）。当日の内容・持ち物・服装は未確認のため「申込み時にご案内／要相談」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／キャスト体験／美容学生／泉大津美容師（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（FLOWCLOUD店内）＋動画1本（FLOWCLOUD店内・glow店内・glow受付の写真から約15秒・274KB・AI生成なし）。
- カバー済みテーマに追加: cast-taiken-1jikan-minikata（体験・見学／キャスト体験の1時間）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 43URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得。
- 次回: 日曜は地域・暮らし＋週次レビュー（既存記事の改善1〜2件）。

## 実行ログ 2026-11-29（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／実家から通う？一人暮らし？交通費と家賃補助の考え方（今週の軸「年末に向けて」の最終日。暮らし目線で切り口を新しくした）。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。izumiotsu-kurashi-hataraku-minikata（駅近・休み・住まい）・tsukin-kishiwada-izumi-sakai（通勤）と重複しないよう、暮らし方別（実家通勤／一人暮らし）に絞った。他2サイトの直近タイトルとの被りなし。
- 記事追加: kurashikata-kotsuhi-yachin-hojo-minikata ／ 狙い: 美容師 家賃補助 交通費 泉大津 新卒 一人暮らし ／ 事実はFACTS.mdのみ（新卒28万の内訳・交通費または家賃補助1万円一律・要相談・どちらか一方、パート/学生バイトの交通費は別、駅からの距離、早番遅番、月火定休）。家賃補助の手続き・物件・通勤時間は未確認のため書かず「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／泉大津／泉州／家賃補助／交通費／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（FLOWCLOUD外観）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観の写真から約15秒・279KB・AI生成なし）。
- カバー済みテーマに追加: kurashikata-kotsuhi-yachin-hojo-minikata（地域・暮らし／交通費と家賃補助の暮らし方別）
- 週次レビュー（既存記事の改善）: ①izumiotsu-kurashi-hataraku-minikata ②tsukin-kishiwada-izumi-sakai のctasに新記事を追加（内部リンク）。FACTSとの照合：月20時間／90名／19:00最終受付などの古い表記は全記事で該当なし（「年中無休」は注意喚起の文脈のみ）。dateは変更なし。
- Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 44URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。

### 今週の振り返り（11/23〜11/29）
- 追加記事: kengaku-hikaku-memo-minikata（月）／fuyu-cut-wig-renshu-minikata（火）／nenmatsu-hataraku-kakunin-minikata（木）／cast-taiken-1jikan-minikata（土）／kurashikata-kotsuhi-yachin-hojo-minikata（日）の計5本。曜日テーマ・タグ・画像1＋動画1を毎回付けた。
- 検索・閲覧の数字は未取得。次の週（11/30〜）の軸は「冬のうるおい・乾燥」（採用は冬のサロンの仕事：技術・シャンプー等、FACTSの範囲）。
- 来週の改善案: ①和泉・堺・高石の地域別（通勤時間は未確認のため暮らし・休み目線で） ②FAQに交通費・家賃補助の記事リンク ③Chrome接続時にSC・GA4を曜日テーマ別に集計。

## 実行ログ 2026-11-30（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／美容学生の就職活動の流れ（見学→面接→採用）と時期の確かめ方。週の軸「冬のうるおい・乾燥」は就活テーマに無理なく結べないため、冬のあいだの見学の動き方として軽く触れるにとどめた。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearch（standard）1回「美容学生 就職活動 いつから 時期」。上位は進学情報サイト・求人媒体で、一般的な時期の数字は記事に採用せず、自社FACTSの範囲のみで書いた。
- 記事追加: shuukatsu-nagare-jiki-minikata ／ 狙い: 美容学生 就職活動 いつから 流れ サロン見学 ／ 事実はFACTS.mdのみ（選考 見学→面接→採用・美容師免許〔取得見込み含む〕・履歴書・説明会/採用試験は体験会参加者対象・体験3種と料金・会社案内2027の第1次募集 5/1〜10/末 要相談・2027年度新卒3名・営業9:00〜20:00/定休月火不定休）。募集の最新状況・受付可否は断定せず「見学・相談／公式LINEで確認」とした。
- タグ: 行雲流水／美容師求人／美容学生／就活／就職活動の流れ／サロン見学／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（FLOWCLOUD店内）＋動画1本（FLOWCLOUD外観・店内・glow店内の写真から約15秒・288KB・AI生成なし）。
- カバー済みテーマに追加: shuukatsu-nagare-jiki-minikata（就職活動／流れと時期の見方）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 45URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得。
- 次回: 火曜は教育・技術。

## 実行ログ 2026-12-01（火・自動実行）
- 曜日／テーマ：火＝教育・技術／教育費の見方（講習費・ウィッグ・道具・コタアカデミー）。週の軸「冬のうるおい・乾燥」は教育テーマに無理なく結べないため、冬の学びの延長として扱った。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。fuyu-cut-wig-renshu-minikata（カット理論・ウィッグ）・one-year-debut-curriculum（教育全体）と重複しないよう、費用の負担に絞った。
- 記事追加: kyoiku-hiyo-koshuhi-minikata ／ 狙い: 美容師 教育 講習費 ウィッグ 道具 新卒 ／ 事実はFACTS.md・既存記事・Home.tsxの確認済み表記のみ（講習費は会社推進分は基本全額会社負担・ウィッグ/道具/モデル/外部講習の負担は要相談・月25時間レッスンは勤務時間内・コタアカデミー入社後1年間 週1日・COTA全商品取扱・奨学金返済サポート〔要相談〕）。金額・貸与の有無は未確認のため書かず「要相談／見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／講習費／コタアカデミー／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（研修サロン・FLOWCLOUD店内・glow店内の写真から約15秒・307KB・AI生成なし）。
- カバー済みテーマに追加: kyoiku-hiyo-koshuhi-minikata（教育・技術／教育費の負担の見方）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 46URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-12-03（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／手当と月給の読み方（9キレイ手当の区分）。今週の軸「冬のうるおい・乾燥」は待遇テーマに無理なく結べないため、年末に待遇を見直す時期として軽く触れるにとどめた。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。shoninkyu-teate（手当の全体）・kotei-zangyo-minikata（固定残業代）・shouyo-minikata-biyoushi（賞与）と重複しないよう、2026-12-01追加のFACTS（9キレイ手当の区分表）に絞った。他2サイトの直近タイトルとの被りなし。
- 記事追加: teate-9kirei-gekkyu-minikata ／ 狙い: 美容師 手当 9キレイ手当 月給 求人 ／ 事実はFACTS.mdのみ（基本給24万＋固定残業3万〈15時間〉=27万、区分は指名技術売上、C〜Aの代表区分の手当額と月給＝募集要項の給与表と一致、集計期間・判定・入社時の区分は要相談、エンゲージメント手当・賞与年2回）。売上区分の単位は未確定のため書かず、保証ではない旨を明記。
- タグ: 行雲流水／美容師求人／働き方／手当／9キレイ手当／月給／転職（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（サロンワーク）＋動画1本（サロンワーク・研修サロン・glow店内の写真から約15秒・274KB・AI生成なし）。
- カバー済みテーマに追加: teate-9kirei-gekkyu-minikata（働き方・待遇／手当と月給の読み方）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 47URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得。
- 次回: 土曜は体験・見学。

## 実行ログ 2026-12-05（土・自動実行）
- 曜日／テーマ：土＝体験・見学／ゲスト体験（お客様の立場でサロンを確かめる）。今週の軸「冬のうるおい・乾燥」は体験テーマに無理なく結べないため触れず、効果の言及もしていない。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。taiken-guide（体験の全体）・cast-taiken-1jikan-minikata（キャスト体験）・lesson-taiken-yoru-minikata（レッスン体験）と重複しないよう、未単独で扱っていないゲスト体験に絞った。他2サイトにゲスト体験の同テーマ記事なし。
- 記事追加: guest-taiken-okyakusama-no-tachiba-minikata ／ 狙い: 美容室 ゲスト体験 サロン見学 美容学生 高校生 ／ 事実はFACTS.mdのみ（ヘッドスパ＋ブロー7,700円・カラー＋ブロー7,700円〜・キャスト体験5時間/謝礼5,000円・レッスン体験19:20〜20:20・選考 見学→面接→採用・営業9:00〜20:00/定休月火不定休/最終受付18:00）。店舗・所要時間・予約方法・高校生の参加可否は未確認のため「見学・相談／公式LINEで案内」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／ゲスト体験／美容学生／高校生（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（glow受付）＋動画1本（glow受付・glow店内・FLOWCLOUD店内の写真から約15秒・251KB・AI生成なし）。
- カバー済みテーマに追加: guest-taiken-okyakusama-no-tachiba-minikata（体験・見学／ゲスト体験）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文でInstagram採用アカウントを案内。
- 検証: sitemap 48URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得。
- 次回: 日曜は地域・暮らし＋週次レビュー。

## 実行ログ 2026-12-06（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／月・火が定休の暮らし方（平日休みの見方）。今週の軸「冬のうるおい・乾燥」は暮らしテーマに無理なく結べないため触れていない。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。izumiotsu-kurashi-hataraku-minikata（駅近・休み・住まい）・kyujitsu-yukyu-minikata（休日・有給）・kurashikata-kotsuhi-yachin-hojo-minikata（交通費・家賃補助）と重複しないよう、定休（月・火）と平日休みの暮らし・家族への伝え方に絞った。
- 記事追加: getsuyou-kayou-teikyu-kurashi-minikata ／ 狙い: 美容師 定休日 平日休み 泉大津 求人 ／ 事実はFACTS.mdのみ（定休 毎週月・火〈不定休あり〉・完全週休2日制・年間休日104日・年末年始4日・有給6か月後10日〜・営業9:00〜20:00・最終受付18:00・早番遅番・駅からの距離・交通費または家賃補助1万円・社会保険完備・平均勤続6.0年・有給取得率100%〈2025年度〉）。休みの希望の出し方・運用は未確認のため「見学・相談時にご案内」とした。平日休みの良し悪しは一般論として「人それぞれ」にとどめ、断定していない。
- タグ: 行雲流水／美容師求人／泉大津／泉州／平日休み／定休日／保護者（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（夜の外観）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観の写真から約15秒・261KB・AI生成なし）。
- カバー済みテーマに追加: getsuyou-kayou-teikyu-kurashi-minikata（地域・暮らし／月火定休と平日休みの暮らし）
- 週次レビュー（既存記事の改善）: ①kyujitsu-yukyu-minikata ②nenmatsu-hataraku-kakunin-minikata のctasに新記事を追加（内部リンク）。FACTSとの照合：月20時間／90名／19:00最終受付などの古い表記は記事本文に該当なし（「年中無休」は注意喚起の文脈のみ）。dateは変更なし。
- EFFECT_CHECKS: 今回は判定日が来た行の判定に必要なSearch Console・GA4の数字が未取得（クラウドのみの実行）。判定は行わず「判断保留」扱いで、Chrome接続の回に取り直す。新記事の1行を同表に追加。
- Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagram（@ko_un_ryu_sui.recruit）を案内。
- 検証: sitemap 49URL／vite build／prerender／publish-gate すべて終了コード0。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。

### 今週の振り返り（11/30〜12/6）
- 追加記事: shuukatsu-nagare-jiki-minikata（月）／kyoiku-hiyo-koshuhi-minikata（火）／teate-9kirei-gekkyu-minikata（木）／guest-taiken-okyakusama-no-tachiba-minikata（土）／getsuyou-kayou-teikyu-kurashi-minikata（日）の計5本。曜日テーマ・タグ・画像1＋動画1を毎回付けた。
- 検索・閲覧の数字は未取得。次の週（12/7〜）の軸は「年末年始の予約と営業」（採用は年末年始の休み・働き方：FACTSにある範囲）。
- 来週の改善案: ①年末年始休暇4日・営業の記事は既存の nenmatsu-hataraku-kakunin-minikata と被らない切り口に ②FAQに定休・平日休みの記事リンク ③Chrome接続時にSC・GA4を曜日テーマ別に集計し、EFFECT_CHECKSの判定日が来た行を判定。

## 実行ログ 2026-12-07（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／免許が取得見込みの段階での就活（国家試験の前に見学・体験から動く考え方）。今週の軸「年末年始の予約と営業」は就活テーマに無理なく結べないため触れていない（既存の shuukatsu-nagare・kengaku-hikaku-memo と被らない切り口）。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。他2サイトの直近タイトルと被りなし。
- 記事追加: menkyo-shutoku-mikomi-shuukatsu-minikata ／ 狙い: 美容学生 国家試験 前 就職活動 取得見込み サロン見学 ／ 事実はFACTS.mdのみ（応募資格 美容師免許〔取得見込みを含む〕・選考 見学→面接→採用・履歴書・説明会/採用試験は体験会参加者対象・体験の内容と謝礼・2027年度新卒3名・営業9:00〜20:00/定休月火不定休・年間休日104日・早番遅番・新卒月給の内訳）。国家試験の日程・取得見込みでの手続き・入社時期との関わりは未確認のため書かず「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容学生／就活／取得見込み／国家試験／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（研修サロン・FLOWCLOUD店内・glow店内の写真から約15秒・315KB・AI生成なし）。
- カバー済みテーマに追加: menkyo-shutoku-mikomi-shuukatsu-minikata（就職活動／免許が取得見込みの段階での進め方）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 50URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。
- 次回: 火曜は教育・技術。

## 実行ログ 2026-12-08（火・自動実行）
- 曜日／テーマ：火＝教育・技術／美容師2年目の学び（ウィッグデザインカット60スタイル・新規モニター80名・月25時間）。今週の軸「年末年始の予約と営業」は教育テーマに無理なく結べないため触れていない。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま）。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。one-year-debut-curriculum／fuyu-cut-wig-renshu-minikata／kyoiku-hiyo-koshuhi-minikata と被らないよう、2年目の課題の数と内訳に絞った。
- 記事追加: nenme-wig-60-monitor-80-minikata ／ 狙い: 美容師 2年目 教育 ウィッグ モニター 新卒 ／ 事実はFACTS.mdのみ（1年目・2年目とも月25時間・2年目はウィッグでデザインカット60スタイル〈ロング〜ミディアム30・ショート〜刈り上げ30〉＋新規モニター80名〈カット30・カラーカット30・パーマカット20〉・準備朝礼片付け練習は勤務時間内・講習費は基本全額会社負担・ウィッグ道具モデル外部講習は要相談・デビューは目標で保証ではない）。モニターの集め方・1日の進め方は未確認のため「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／2年目／ウィッグ／モニター（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ウィッグ練習）＋動画1本（ウィッグ・カットのレッスン・研修サロンの写真から約15秒・267KB・AI生成なし）。
- カバー済みテーマに追加: nenme-wig-60-monitor-80-minikata（教育・技術／2年目の課題の数と内訳）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 51URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-12-10（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／パート美容師の「週3日〜・平日のみOK」の見方。今週の軸「年末年始の予約と営業」は nenmatsu-hataraku-kakunin-minikata（11/26）と被るため触れず、FACTSの最新（12/10 01:05 藤津さん：パートは週3日〜・平日のみOK）に絞った。
- 準備: origin/main に揃えて作業（detached HEAD だったため main に切り替え・ff）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。part-biyoushi-jikyu-minikata（時給）・fukushoku-salon-erabi・getsuyou-kayou-teikyu-kurashi-minikata と被らないよう、勤務日数・曜日・時間帯に絞った。
- 記事追加: part-biyoushi-shuu3nichi-heijitsu-minikata ／ 狙い: パート 美容師 週3日 平日のみ 泉大津 ／ 事実はFACTS.mdのみ（パート週3日〜・平日のみOK・条件はFLOWCLOUD/glow共通・時給 Jr1,600円〜/S1,800円〜・営業9:00〜20:00/定休月火不定休/最終受付18:00・応募資格 免許〈取得見込み含む〉・選考 見学→面接→採用・履歴書・パート交通費 通勤圏外のみ上限10,000円）。1日の時間・時間帯・有給/社会保険のパートの扱いは未確認のため「見学・相談時にご案内」。2027年の時給条件（上限2,500円・下限1,500円）は「今の求人には載せない」指示のため不記載。
- タグ: 行雲流水／美容師求人／働き方／パート美容師／週3日／平日のみ／復職（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（glow店内）＋動画1本（FLOWCLOUD店内・glow店内・シャンプーブースの写真から約15秒・247KB・AI生成なし）。
- カバー済みテーマに追加: part-biyoushi-shuu3nichi-heijitsu-minikata（働き方・待遇／パートの日数・曜日・時間帯）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 52URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 土曜は体験・見学。

## 実行ログ 2026-12-12（土・自動実行）
- 曜日／テーマ：土＝体験・見学／体験・見学の日程の選び方（学校帰り＝夜のレッスン体験、休みの日＝キャスト体験、定休 月・火を避ける）。taiken-guide・guest-taiken・lesson-taiken-yoru・cast-taiken と被らないよう「日程・時間帯」に絞った。
- 準備: origin/main に揃えて作業（detached HEAD だったため main に切り替え）。add_repo/register_repo_rootのツールは無く、スコープ済みのためそのまま。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: taiken-kengaku-nittei-erabikata ／ 狙い: サロン見学 体験 日程 学校帰り 美容学生 高校生 ／ 事実はFACTS.mdのみ（営業9:00〜20:00・定休月火不定休・最終受付18:00・レッスン体験19:20〜20:20〈第2土曜コミュニケーション/第3土曜ケア/第4日曜合同〉・キャスト体験8:30〜20:30の間5時間・謝礼5,000円・早番遅番・選考 見学→面接→採用・説明会/採用試験は体験会参加者対象）。持ち物・参加条件・日程の細部は「見学・相談時にご案内」。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／体験の日程／美容学生／高校生（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（FLOWCLOUD外観・研修サロン・ミーティングの写真から約15秒・285KB・AI生成なし）。
- カバー済みテーマに追加: taiken-kengaku-nittei-erabikata（体験・見学／日程・時間帯の選び方）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 53URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 日曜は地域・暮らし＋週次レビュー。

## 実行ログ 2026-12-13（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／見学に行く前の下調べ（泉大津駅からFLOWCLOUD 徒歩約3分・glow 東口 徒歩約1分・お車の考え方）。今週の軸「年末年始の予約と営業」は地域テーマに無理なく結べないため触れていない。izumiotsu-kurashi-hataraku・tsukin-kishiwada-izumi-sakai・taiken-kengaku-nittei-erabikata と被らないよう「行き方・駐車場」に絞った。
- 準備: origin/main に揃えて作業（add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み）。`npm ci` を実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: ekikara-kengaku-ikikata-shitashirabe ／ 狙い: 泉大津駅 美容室 見学 行き方 駐車場 美容学生 保護者 ／ 事実はFACTS.mdのみ（FLOWCLOUD 泉大津市東雲町1-20・〒595-0026・駅徒歩約3分／glow 旭町18-3 いずみおおつCITY 1F・〒595-0025・東口徒歩約1分／FLOWCLOUD駐車場 敷地内・無料・4台／glow アルザ地下駐車場・営業9:00〜20:00・定休月火不定休・選考 見学→面接→採用）。見学者の駐車可否・台数以外の条件・所要時間は未確認のため「申し込み時に相談」とした。
- タグ: 行雲流水／美容師求人／泉大津／泉州／泉大津駅／見学／保護者（7個）。
- 画像・動画: バナー（make-banner）＋本文写真2枚（FLOWCLOUD外観・glow受付）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観の写真から約15秒・282KB・AI生成なし）。
- カバー済みテーマに追加: ekikara-kengaku-ikikata-shitashirabe（地域・暮らし／見学前の行き方・駐車場の下調べ）
- 既存記事改善（日曜の週次レビュー）: ①salon-erabi-checklist の ctas に「体験・見学の日程の選び方」「見学の行き方の下調べ」を追加 ②student-baito の ctas に「体験・見学の日程の選び方」を追加。給与の書き方（基本給23万円＋固定残業代4万円・24時間分）は全記事で12/9の指示どおりそろっていることを grep で確認。student-baito の時給1,300円〜は FACTS.md に無いため、藤津さんに確認が必要（直していない）。
- EFFECT_CHECKS の判定: 数字（Search Console・GA4）が取れないクラウド実行のため判定せず（推測しない）。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 54URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。
- 次回: 月曜は就職活動の見方（今週の軸「新しい年の準備」＝新年の就活・転職の準備）。

## 実行ログ 2026-12-14（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／冬休みにできる就活準備（履歴書の下書き・自分の言葉メモ・見学で聞きたいことの整理）。今週の軸「新しい年の準備」＝新年の就活の準備。shuukatsu-nagare-jiki・kengaku-hikaku-memo・gakusei-kengaku-kakunin と被らないよう「休みのあいだの準備」に絞った。
- 準備: main に切り替え・ff（origin/main と同じ）。`npm ci` 実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: fuyuyasumi-shuukatsu-junbi-rirekisho-minikata ／ 狙い: 美容学生 就活 冬休み 履歴書 新卒 ／ 事実はFACTS.mdのみ（選考 見学→面接→採用・提出書類 履歴書・応募資格 美容師免許〈取得見込み含む〉・営業9:00〜20:00/定休月火不定休）。年末年始の営業日・募集状況は変わるため「公式LINE・見学相談で確認」とした。履歴書の書式・面接の質問内容は未確認のため断定せず。
- タグ: 行雲流水／美容師求人／美容学生／就活／履歴書／冬休み／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ミーティング）＋動画1本（FLOWCLOUD店内・glow店内・ミーティングの写真から約15秒・271KB・AI生成なし）。
- カバー済みテーマに追加: fuyuyasumi-shuukatsu-junbi-rirekisho-minikata（就職活動／冬休みの就活準備・履歴書下書き）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 55URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 火曜は教育・技術。

## 実行ログ 2026-12-15（火・自動実行）
- 曜日／テーマ：火＝教育・技術／入社1年目の春から夏の学び（受付・電話、アイロン4〜6月、カラー理論5〜7月、カラー5〜9月）。冬の fuyu-cut-wig-renshu・one-year-debut-curriculum・kyoiku-hiyo-koshuhi と被らないよう「春〜夏の時期別の流れ」に絞った。今週の軸「新しい年の準備」＝入社前に見通しを持つ。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: nyusha-1nenme-haru-natsu-color-iron-minikata ／ 狙い: 美容師 新卒 1年目 カラー理論 アイロン 教育 ／ 事実はFACTS.mdと既存記事の教育カリキュラム（月25時間・レッスンの種類・コタアカデミー週1日・講習費基本全額会社負担）のみ。春夏の1日の進め方・具体的な練習内容は「見学・相談時にご案内」。デビューは目標で保証ではない。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／カラー理論／アイロン／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（研修サロン・シャンプーブース・glow店内の写真から約15秒・261KB・AI生成なし）。
- カバー済みテーマに追加: nyusha-1nenme-haru-natsu-color-iron-minikata（教育・技術／1年目の春〜夏の学び）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 56URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-12-17（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／中途スタイリストの月給の見方（基本給＋固定残業代は共通・区分ごとの差はスタイリスト手当・区分と手当額）。kotei-zangyo・tenshoku-point・shouyo と被らないよう「区分とスタイリスト手当の読み方・転職前に聞くこと」に絞った。今週の軸「新しい年の準備」＝転職の準備。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: chuto-stylist-gekkyu-kubun-teate-minikata ／ 狙い: 美容師 中途 スタイリスト 月給 区分 手当 ／ 事実はFACTS.mdのみ（基本給230,000円＋固定残業代40,000円・24時間分／スタイリスト手当 Jr20,000・S50,000・Top120,000・Great250,000・アーティスト350,000／月給 Jr290,000〜…アーティスト620,000〜／交通費または家賃補助1万円・要相談／区分は指名技術売上〈税抜〉等の評価基準・入社時の等級は要相談／応募資格 免許〈取得見込み含む〉・選考 見学→面接→採用）。「最低保証額」の扱いは媒体ごとに記載が割れているため記事では触れず、手当の支給条件は「評価基準による／見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／働き方／中途／スタイリスト手当／月給の見方／泉大津美容師（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ミーティング）＋動画1本（FLOWCLOUD店内・glow店内・ミーティングの写真から約15秒・257KB・AI生成なし）。
- カバー済みテーマに追加: chuto-stylist-gekkyu-kubun-teate-minikata（働き方・待遇／中途スタイリストの月給の区分と手当）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 57URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 土曜は体験・見学。

## 実行ログ 2026-12-19（土・自動実行）
- 曜日／テーマ：土＝体験・見学／冬休みの見学・体験（年末年始の休み 12/31・1/1〜1/5・1/6から通常営業、定休月・火、キャスト体験・レッスン体験の使い分け）。taiken-kengaku-nittei-erabikata と被らないよう「冬休み・年末年始をはさむ日程」に絞った。今週の軸「新しい年の準備」。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` 実施。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: fuyuyasumi-taiken-kengaku-nenmatsunenshi-minikata ／ 狙い: サロン見学 体験 冬休み 年末年始 美容学生 高校生 ／ 事実はFACTS.mdのみ（年末年始休業 12/31・1/1〜1/5〈藤津さん12/15確認〉・1/6通常営業・営業9:00〜20:00・定休月火不定休・最終受付18:00・キャスト体験5時間8:30〜20:30・謝礼5,000円・レッスン体験19:20〜20:20・選考 見学→面接→採用）。体験の年末年始の実施日・持ち物・参加条件は「公式LINEで確認／見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／冬休み／年末年始／高校生（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（レッスン相談）＋動画1本（FLOWCLOUD外観・レッスン相談・glow受付の写真から約15秒・279KB・AI生成なし）。
- カバー済みテーマに追加: fuyuyasumi-taiken-kengaku-nenmatsunenshi-minikata（体験・見学／冬休み・年末年始をはさむ日程）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 58URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 日曜は地域・暮らし＋週次レビュー。

## 実行ログ 2026-12-20（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／泉大津へ通える範囲（泉州・南大阪のどこから通うか。確かめる3つ＝経路・早番遅番・交通費または家賃補助）。tsukin-kishiwada-izumi-sakai・izumiotsu-kurashi-hataraku-minikata・ekikara-kengaku-ikikata-shitashirabe と被らないよう「通える範囲の考え方と見学前の確認」に絞った。保護者目線も1節。
- 準備: main に切り替え・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。
- 調査: WebSearchはこの回は未実施（無人実行・既存の調査結果を踏襲）。
- 記事追加: tsukin-hanni-izumi-nankai-erabikata ／ 狙い: 泉大津 通える範囲 泉州 南大阪 美容師 通勤 保護者 ／ 事実はFACTS.mdのみ（来てもらえる地域の並び〔12/15 藤津さん〕・和泉大宮は南海本線の駅・FLOWCLOUD徒歩約3分／glow東口徒歩約1分・早番8:30〜17:30/遅番11:30〜20:30・営業9:00〜20:00・定休月火不定休・交通費または家賃補助1万円〔新卒〕・パート/学生アルバイトの交通費は通勤圏外のみ上限10,000円・FLOWCLOUD駐車場4台/glowアルザ地下駐車場・選考 見学→面接→採用・キャスト体験5時間/謝礼5,000円）。各駅からの所要時間・乗り換え・路線の細部は未確認のため書かず「地図アプリで確認／見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／泉大津／泉州／南大阪／通勤／保護者（7個）。
- 画像・動画: バナー（make-banner）＋本文写真2枚（glow受付・FLOWCLOUD夜の外観）＋動画1本（FLOWCLOUD外観・glow受付・夜の外観の写真から約15秒・272KB・AI生成なし）。
- カバー済みテーマに追加: tsukin-hanni-izumi-nankai-erabikata（地域・暮らし／泉大津へ通える範囲と確かめる3つ）
- 週次レビュー（既存記事の改善）: ①tsukin-kishiwada-izumi-sakai ②izumiotsu-kurashi-hataraku-minikata のctasに新記事を追加（内部リンク）。FACTSとの照合：基本給・固定残業代・歩合手当などの古い表記は posts.ts に該当なし（grep）。学生アルバイトの「時給1,300円〜」はサイト（JobPosting.tsx・Home.tsx）と記事で一致しているが FACTS.md に無い → 引き続き藤津さんに確認が必要（直していない）。
- EFFECT_CHECKS: 判定日が来た行はあるが、Search Console・GA4の数字がクラウド実行では取れないため判定せず（判断保留・推測しない）。Chrome接続の回で取り直す。同表に新記事の1行は足さない（記事追加のみで改善施策ではないため）。
- 要注意（藤津さんの操作）: 旧ドメイン ko-unryu-sui.com の Manus 解約は 12/24 までに藤津さんが行う（EFFECT_CHECKS 12/18行）。この回では済んだか確認できない。
- Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagram（@ko_un_ryu_sui.recruit）を案内。
- 検証: sitemap 59URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。

### 今週の振り返り（12/14〜12/20）
- 追加記事: fuyuyasumi-shuukatsu-junbi-rirekisho-minikata（月）／nyusha-1nenme-haru-natsu-color-iron-minikata（火）／chuto-stylist-gekkyu-kubun-teate-minikata（木）／fuyuyasumi-taiken-kengaku-nenmatsunenshi-minikata（土）／tsukin-hanni-izumi-nankai-erabikata（日）の計5本。毎回 画像＋動画（日曜は写真2＋動画1）。
- 来週（12/21〜）の改善案: ①12/31〜1/5の休み前後の記事は重ねない ②FAQに「通える範囲」の記事リンク ③Chrome接続時に SC・GA4 を曜日テーマ別に集計し、EFFECT_CHECKS の判定日が来た行を判定 ④学生アルバイト時給の確認。
- 追記 2026-12-20：藤津さんが「学生アルバイトの時給1,300円〜はあってる」と確認。FACTS.md に反映済み（記事・サイトの修正は不要）。

## 実行ログ 2026-12-21（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／サロン見学の申し込みで伝えること（公式LINE・フォームの書き方）。今週の軸「年内の締めくくりと新年の予定づくり」を BLOG_NETWORK.md に追加。冬休み履歴書・見学で確認する6項目・日程の選び方と被らないよう「最初の連絡の書き方」に絞った。
- 調査（WebSearch standard）：「サロン見学 申し込み 美容学生 LINE 例文」はサロンの集客向けLINE解説が中心。「泉大津 美容師 求人 新卒 美容学生 サロン見学」は求人媒体（job-medley・careermap）が中心で、ko-un-ryu-sui.com は返った結果に無い。
- 記事追加: kengaku-moushikomi-tsutaeru-koto-minikata ／ 狙い: サロン見学 申し込み LINE 書き方 美容学生 ／ 事実は FACTS.md と、サイトの申し込みフォーム（client/src/components/ContactForm.tsx）の実際の項目。LINEの文は「書き方の例」として〇の穴埋めで掲載（体験談・発言ではない）。
- タグ: 行雲流水／美容師求人／美容学生／就活／サロン見学／見学の申し込み／公式LINE（7個）。
- 画像・動画: バナー（make-banner）＋本文写真2枚（FLOWCLOUD店内・glow受付）＋動画1本（FLOWCLOUD店内・glow受付・ミーティングの写真から約15秒・247KB・AI生成なし）。
- カバー済みテーマに追加: kengaku-moushikomi-tsutaeru-koto-minikata（就職活動／見学の申し込みの書き方）
- 既存記事改善: gakusei-kengaku-kakunin の ctas に新記事へのリンクを追加。
- EFFECT_CHECKS: この回はブログ投稿のため判定なし。Instagram投稿・下書きは作らない（11/22指示）。
- 検証: sitemap 60URL／vite build／prerender／publish-gate すべて通過。

## 実行ログ 2026-12-22（火・自動実行）
- 曜日／テーマ：火＝教育・技術／入社1年目の夏の終わりから秋（8〜10月パーマ理論・パーマ、9月までのカラーとの重なり）。春夏・冬・2年目の記事と被らないよう、未カバーだった「秋」に絞った（これで1年目の4季節がそろう）。今週の軸「年内の締めくくりと新年の予定づくり」。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。
- 調査（WebSearch standard）：「美容師 新卒 1年目 パーマ 練習 いつから 美容学生 サロン選び 教育」は学校・公的資料（進学ネット・厚労省PDF等）が中心で、ko-un-ryu-sui.com は返った結果に無い。切り口の新しい情報は得られず、既存の調査を踏襲。
- 記事追加: nyusha-1nenme-aki-perm-rironto-minikata ／ 狙い: 美容師 新卒 1年目 パーマ 教育 カリキュラム ／ 事実はFACTS.mdのみ（カリキュラムの時期・月25時間・コタアカデミー週1日・講習費基本全額会社負担・デビューは目標）。秋の具体的な練習内容・1日の進め方は「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／パーマ理論／パーマ／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真2枚（研修サロン・シャンプーブース）＋動画1本（研修・シャンプーブース・サロンワークの写真から約15秒・220KB・AI生成なし）。
- カバー済みテーマに追加: nyusha-1nenme-aki-perm-rironto-minikata（教育・技術／1年目の秋：パーマ）
- 既存記事改善: 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 61URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-12-24（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／求人に書かれにくい職場のルール（喫煙・休憩・朝礼と終礼の時刻・練習の扱いを見学で確かめる）。手当・月給・賞与・固定残業代・有期雇用・休日は既出のため、未カバーだった「喫煙ルール・朝礼と終礼の時刻」を軸にした。給与の数字は FACTS.md に食い違う版が複数あるため、この回は給与額を載せない構成にした。今週の軸「年内の締めくくりと新年の予定づくり」（見学の日程は年末年始休み12/31〜1/5・定休月火を添えた）。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査（WebSearch standard）：「美容師 求人 職場環境 喫煙 休憩 朝礼 見学で確認 泉大津」は求人媒体（job-medley・careermap）が中心で、ko-un-ryu-sui.com は返った結果に無い。切り口の新しい情報は得られず既存の調査を踏襲。
- 記事追加: shokuba-rule-kitsuen-kyukei-chorei-minikata ／ 狙い: 美容師 求人 職場環境 喫煙 休憩 朝礼 見学 ／ 事実はFACTS.mdのみ（基本禁煙・喫煙は屋外／休憩60分／早番8:30〜17:30・遅番11:30〜20:30／朝礼 早番8:40・遅番11:15／終礼 早番17:25・遅番20:25〔12/9 藤津さん〕／準備・朝礼・片付け・練習は勤務時間内／月25時間のレッスン枠／営業9:00〜20:00・最終受付18:00／定休月火・年末年始12/31〜1/5）。「始業の15分前に集合」は朝礼8:40と合わないため使わなかった。
- タグ: 行雲流水／美容師求人／働き方／職場環境／禁煙／朝礼／休憩（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（夜の外観）＋動画1本（FLOWCLOUD店内・glow受付・サロンワークの写真から約15秒・268KB・AI生成なし）。
- カバー済みテーマに追加: shokuba-rule-kitsuen-kyukei-chorei-minikata（働き方・待遇／職場のルールの確かめ方）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 要確認（藤津さん）：①Job-medley の glow 掲載の検索結果タイトルに「【2026年03月01日オープン】」が出ている（FACTS は 2026年4月1日。12/10 に施設情報は直した記録あり。検索表示が古いだけか要確認）。②FACTS の「始業の15分前に集合」と「朝礼 早番8:40（始業8:30）」が合わない。
- 検証: sitemap 62URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 土曜は体験・見学。

## 実行ログ 2026-12-26（土・自動実行）
- 曜日／テーマ：土＝体験・見学／見学では聞く前に「見る」（入口と受付・お客様への声かけ・キャスト同士・練習の場所と時間・休憩と片付けの5場面）。gakusei-kengaku-kakunin（聞く6項目）・kengaku-hikaku-memo（比べるメモ）・taiken-kengaku-nittei（日程）・kengaku-moushikomi（申し込み）と被らないよう「目で確かめる場面」に絞った。今週の軸「年内の締めくくりと新年の予定づくり」（年末年始の休み12/31〜1/5・1/6から通常営業を末尾に添えた）。
- 準備: HEADが分離していたため main に切り替え origin/main と同じ状態から作業。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査: WebSearch は今回の環境では未実行（直近の調査〔12/21・12/24〕で、検索上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済みで、切り口の新情報なし。既存の調査を踏襲）。
- 記事追加: kengaku-mirumono-kikumae-ni-minikata ／ 狙い: サロン見学 見るポイント 美容学生 高校生 ／ 事実はFACTS.mdのみ（営業9:00〜20:00・定休月火不定休・最終受付18:00・早番8:30〜17:30/遅番11:30〜20:30・休憩60分・朝礼8:40/11:15・準備朝礼片付け練習は勤務時間内・月25時間・FLOWCLOUD徒歩約3分/glow東口徒歩約1分・年末年始休12/31〜1/5・選考 見学→面接→採用）。見学で見られる範囲・練習内容・持ち物・服装は未確認のため「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／見学のポイント／美容学生／高校生（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（glow受付）＋動画1本（FLOWCLOUD店内・glow受付・サロンワークの写真から約15秒・256KB・AI生成なし）。
- カバー済みテーマに追加: kengaku-mirumono-kikumae-ni-minikata（体験・見学／見学で目で確かめる5場面）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 63URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 日曜は地域・暮らし＋週次レビュー。

## 実行ログ 2026-12-27（日・自動実行）
- 曜日／テーマ：日＝地域・暮らし／お正月に家族と話す美容師の就職先（休み・帰りの時間・給与の内訳・技術・長く働けるかの5つの質問に確認済みの事実で答える）。通勤範囲・行き方・実家/一人暮らし・定休の暮らし・保護者の5点の記事と被らないよう「帰省・新年に家族へ説明する話し方」に絞った。今週の軸「年内の締めくくりと新年の予定づくり」（年末年始の休み12/31〜1/5・1/6から通常営業を末尾に添えた）。
- 準備: main に切り替え origin/main と同じ状態から作業。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。他2サイトの直近タイトル（FC 12/25 寒い日の美容室／glow 12/26 ボブ・ショート）と被りなし。
- 調査: WebSearch は今回未実行（直近の調査で上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済み。既存の調査を踏襲）。
- 記事追加: oshogatsu-kazoku-hanashi-shuushoku-kikareyasui-shitsumon ／ 狙い: 美容師 就職先 家族 保護者 帰省 ／ 事実はFACTS.mdのみ（完全週休2日・年間休日104日・有給10日〜・取得率100%〔2025年度〕・早番8:30〜17:30/遅番11:30〜20:30・終礼17:25/20:25・営業9:00〜20:00最終受付18:00・月25時間・練習は勤務時間内・平均勤続6.0年・社会保険完備・6か月有期→更新後期間の定めなし・禁煙・交通費/家賃補助1万円要相談・奨学金返済サポート要相談）。給与額は版が複数あるため載せず、内訳の見方のみ。講習費の全額負担はFACTS.mdに無いため書かなかった。通勤時間は未確認のため書かず、地図アプリで確かめる案内とした。
- タグ: 行雲流水／美容師求人／泉大津／泉州／保護者／お正月／家族（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（夜の外観）＋動画1本（FLOWCLOUD店内・ミーティング・研修サロンの写真から約15秒・283KB・AI生成なし）。
- カバー済みテーマに追加: oshogatsu-kazoku-hanashi-shuushoku-kikareyasui-shitsumon（地域・暮らし／家族に話す就職先の5つの質問）
- 週次レビュー（既存記事の改善2件）: ①tenshoku-point：パートは週3日〜・平日のみ応募可（FACTS 12/10）を追記、ctas に中途スタイリスト月給・パート週3日〜の記事を追加（dateは変更なし）。②student-baito：ctas に見学の申し込み記事を追加。給与・時給（1,300円〜）はFACTSとずれなし。
- EFFECT_CHECKS: 判定日が来た行の判定には Search Console／GA4 の数字が必要だが、クラウドのみの実行のため「未取得」。推測せず、結果欄は更新していない（PCが使える回で判定）。
- Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 64URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得。推測しない。
- 次回: 月曜は就職活動。

## 実行ログ 2026-12-28（月・自動実行）
- 曜日／テーマ：月＝就職活動の見方／見学のあと、面接の前に（見たこと・聞いたこと・まだ分からないことの3つに分けるメモ）。見学の確認点（gakusei-kengaku-kakunin）・比べるメモ（kengaku-hikaku-memo）・見学で見る場面・冬休みの履歴書準備と被らないよう「見学後〜面接前の整理」に絞った。今週の軸「新年の準備」（年末年始の休み12/31〜1/5・1/6から通常営業・定休月火を末尾に添えた）。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査: WebSearch は今回未実行（直近の調査で上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済み。既存の調査を踏襲）。
- 記事追加: kengaku-ato-mensetsu-mae-memo-minikata ／ 狙い: 見学 面接 前 メモ 美容学生 就活 ／ 事実はFACTS.mdのみ（選考 見学→面接→採用・応募資格 美容師免許〔取得見込み含む〕・提出書類 履歴書・早番8:30〜17:30/遅番11:30〜20:30・休憩60分・月25時間・練習は勤務時間内・完全週休2日・定休月火・年末年始休12/31〜1/5）。面接の内容・時間・持ち物は未確認のため「見学・相談時にご案内」とした。
- タグ: 行雲流水／美容師求人／美容学生／就活／面接／見学メモ／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ミーティング）＋動画1本（FLOWCLOUD店内・glow受付・レッスン写真から約15秒・267KB・AI生成なし）。
- カバー済みテーマに追加: kengaku-ato-mensetsu-mae-memo-minikata（就職活動／見学後・面接前の3分類メモ）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 65URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。
- 次回: 火曜は教育・技術。

## 実行ログ 2026-12-29（火・自動実行）
- 曜日／テーマ：火＝教育・技術／月25時間のレッスンは1か月のどこに入る？（営業中・早番の夜・遅番の朝・月1回の合同・コタアカデミー週1の組み合わせ方と、見学で聞く3点）。1年目の春夏・秋・冬、2年目、教育費、デビューカリキュラムと被らないよう「月25時間を1週間・1日に置き直す見方」に絞った。今週の軸「年末年始の過ごし方・新年のスタート」（年末年始の休み12/31〜1/5・1/6から通常営業・定休月火を末尾に添えた）。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査: WebSearch は今回未実行（直近の調査で上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済み。既存の調査を踏襲）。
- 記事追加: getsu25jikan-lesson-ichikagetsu-minikata ／ 狙い: 美容師 教育 レッスン 月25時間 新卒 ／ 事実はFACTS.mdのみ（1年目・2年目とも月25時間・営業中/早番の夜/遅番の朝/月1回の合同・入社後1年間は営業中に週1日コタアカデミー・準備朝礼片付け練習は勤務時間内・早番8:30〜17:30/遅番11:30〜20:30・自主練習は任意で早番18:00〜20:00/遅番9:00〜11:00がおすすめ・年末年始休12/31〜1/5）。「週あたり約6時間」は25÷4の単純計算で目安と明記。コタアカデミーの時間が25時間に含まれるかは未確認のため「要相談」とした。
- タグ: 行雲流水／美容師求人／美容師の成長／レッスン／月25時間／教育／新卒（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（研修サロン）＋動画1本（研修サロン・レッスンカット・レッスンカウンセリングの写真から約15秒・274KB・AI生成なし）。
- カバー済みテーマに追加: getsu25jikan-lesson-ichikagetsu-minikata（教育・技術／月25時間のレッスンの入り方）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 検証: sitemap 66URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。EFFECT_CHECKS の判定も数字が要るため更新せず。
- 次回: 木曜は働き方・待遇。

## 実行ログ 2026-12-31（木・自動実行）
- 曜日／テーマ：木＝働き方・待遇／求人の「月給29万円〜」の下限は何を指すか（スタイリスト最低保証290,000円の内訳：基本給230,000円＋固定残業代40,000円〈24時間分〉＋歩合手当20,000円以上、職種ごとの下限、区分表との分け方、見学で聞く4点）。中途スタイリストの月給（区分・手当）・固定残業代・賞与の記事と被らないよう「下限＝最低保証」に絞った。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査: WebSearch は今回未実行（直近の調査で上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済み。既存の調査を踏襲）。
- 記事追加: gekkyu-kagen-saitei-hosho-290000-minikata ／ 狙い: 美容師 求人 月給 下限 最低保証 スタイリスト ／ 事実はFACTS.mdのみ（12/14 18:29 藤津さん最低保証290,000円・基本給230,000円＋固定残業代40,000円〈24時間分〉＋歩合手当20,000円以上・アシスタント270,000円〜・区分表 Jr290,000/S320,000/Top390,000/Great520,000/アーティスト620,000円〜・交通費または家賃補助1万円・賞与年2回10月4月・年末年始休み12/31〜1/5）。「給与の保証」にならないよう、「求人上の下限額と条件の説明・約束ではない」と本文に明記。
- タグ: 行雲流水／美容師求人／働き方／給与／最低保証／月給の見方／中途（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ミーティング）＋動画1本（FLOWCLOUD店内・ミーティング・glow受付の写真から約15秒・264KB・AI生成なし）。
- カバー済みテーマに追加: gekkyu-kagen-saitei-hosho-290000-minikata（働き方・待遇／月給の下限と最低保証の見方）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 要確認（藤津さん）：最低保証290,000円の「対象の雇用形態・適用条件」は FACTS に詳細が無いため、本文では「見学・相談で確認」と書いた。
- 検証: sitemap 67URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。EFFECT_CHECKS の判定も数字が要るため更新せず。
- 次回: 土曜は体験・見学（1/2。年始休業中）。

## 実行ログ 2027-01-02（土・自動実行）
- 曜日／テーマ：土＝体験・見学／見学のあと、次はどの体験？（キャスト体験＝働く一日・レッスン体験＝教え方と先輩の距離・ゲスト体験＝お客様の立場、を「知りたいこと」から選ぶ）。既存の体験記事（taiken-guide・cast-taiken・lesson-taiken・guest-taiken・taiken-kengaku-nittei）と被らないよう「目的から体験を選ぶ」に絞った。今週の軸「年末年始の過ごし方・新年のスタート」（年末年始の休み12/31〜1/5・1/6から通常営業・定休月火を冒頭に添えた）。
- 準備: main・origin/main と同じ。add_repo/register_repo_rootのツールは無く、スコープ済みのままclone済み。`npm ci` から実行。
- 調査: WebSearch は今回未実行（直近の調査で上位は求人媒体中心・ko-un-ryu-sui.com は上位に未表示と確認済み。既存の調査を踏襲）。
- 記事追加: kengaku-ato-tsugi-no-taiken-shiritai-koto-kara-erabu ／ 狙い: サロン見学 体験 選び方 キャスト体験 レッスン体験 ゲスト体験 ／ 事実はFACTS.mdのみ（キャスト体験 8:30〜20:30の間5時間・謝礼5,000円／レッスン体験 19:20〜20:20・第2土曜コミュニケーション/第3土曜ケア/第4日曜合同／ゲスト体験 ヘッドスパ＋ブロー7,700円・カラー＋ブロー7,700円〜／朝礼 早番8:40・遅番11:15・営業9:00〜20:00／月25時間／選考 見学→面接→採用・説明会と採用試験は体験会参加者対象／年末年始休12/31〜1/5）。2027年1月のレッスン体験の日付（1/9・1/16・1/24）はカレンダー上の数え方で、「日付の目安・実施の有無と内容は申込み時に案内」と明記。持ち物・服装・参加条件・高校生可否・体験の必須/任意は未確認のため「要相談」とした。
- タグ: 行雲流水／美容師求人／サロン見学／美容師体験／体験の選び方／美容学生／泉大津美容師（7個）。
- 画像・動画: バナー（make-banner）＋本文写真1枚（ミーティング）＋動画1本（ミーティング・研修サロン・glow受付の写真から約15秒・263KB・AI生成なし）。
- カバー済みテーマに追加: kengaku-ato-tsugi-no-taiken-shiritai-koto-kara-erabu（体験・見学／見学のあとの体験の選び方）
- 日曜ではないため週次レビューなし。Instagram投稿・下書きは作らない（11/22指示）。本文で採用Instagramを案内。
- 要確認（藤津さん）：1月のレッスン体験（1/9・1/16・1/24）が実際に実施されるか（年始の扱い）。本文は「目安・実施は申込み時に案内」としている。
- 検証: sitemap 68URL／vite build／prerender／publish-gate すべて通過。
- 数字（Search Console・GA4）は未取得（クラウドのみの実行）。推測しない。EFFECT_CHECKS の判定も数字が要るため更新せず。
- 次回: 日曜は地域・暮らし＋週次レビュー（既存記事の改善1〜2件）。
