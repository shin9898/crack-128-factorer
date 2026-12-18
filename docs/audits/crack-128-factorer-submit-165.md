# Crack 128 Big Numbers 提出 — チケット 165 レポート（157・162 の再々提出、`--prompt-origin other` ＋ `--prompt-via`）

- slug: `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb`
- 報酬: $2 USDC、締切 2026-12-19 10:00 JST（`deadlines.entries_close` = `2026-12-19T01:00:00.000Z`）
- 作業 worktree: `/Users/apple/claude-queue/worktrees/165`、ブランチ `maint/crack-128-factorer-submit-165`
- 作業ファイル（リポジトリ外・mode 700）: `/Users/apple/claude-queue/artifacts/crack-128-factorer-165/`
- 再々提出の根拠: 157 は bundle dry-run で `missing: the parent chats` のため停止（submit 0 回）。162 は `--prompt-origin other` で `--prompt-via` 必須の引数エラーのため停止（submit 0 回）。いずれも submission id 未発行。本人が 2026-12-18 16:14 に「`--prompt-via` を指定して再々提出」を決定。本チケットの submit がこの版への初回の提出になる。

## 結論

**bundle 作成と kit check（全 pass）まで完了したが、submit は認証段階で停止した。make.fun に保存された API キーが 2026-12-17T06:03:46.818Z に失効しており、CLI は何もアップロードする前に止まった。submission id は発行されていない。提出枠（この版への初回提出）は未使用のまま。**

失効キーの修復は `register --keypair <file>`（新しい wallet-only アカウントを作る＝提出アカウントが変わる別経路）か、対話的 `login`（本人のアカウント再接続）のいずれか。どちらも本チケットの範囲外（コード変更・アカウント変更・対話的 login の禁止、別経路回避の禁止）にあたるため、非機能要件どおりここで止め、原文を引用して報告する。再試行はしていない。締切 2026-12-19 10:00 JST 前に、本人がキーを再発行してから submit のみ再投入すれば提出できる見込み（bundle・check は全 pass 済み）。

| 段階 | 結果 |
|---|---|
| 0. gh auth / 資格情報の存在確認 | OK |
| 1. 提出対象コミット | OK: `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在） |
| 2. requirements / kit 照合 | OK: open・entry_fee null・bundle_sha256 3 者一致 |
| 3. bundle（dry-run → 本番） | OK: 構築 2 セッションを `--session` で追加、本番 bundle 作成 |
| 4. kit check | OK: 17 passed / 0 failed / 5 skipped / 5 at-submission |
| 5. submit | **停止**: API キー失効（2026-12-17T06:03:46.818Z）、アップロード前に停止、id なし、枠未使用 |

## 0. gh auth と資格情報

- `/usr/local/bin/gh auth status` → `shin9898`（Active account: true）、token scopes `gist, read:org, repo, workflow`
- 資格情報は `ls -la` で存在と mode のみ確認（中身は開いていない）:

| ファイル | mode | bytes |
|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 458 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 |
| `~/claude-queue/assets/makefun/prompt-free0.txt` | 644 | 128 |
| `~/claude-queue/assets/makefun/redact.txt` | 644 | 54 |

## 1. 提出対象コミット

- ブランチ: `maint/crack-128-factorer-build-156`
- `git ls-remote origin refs/heads/maint/crack-128-factorer-build-156` → `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在）
- `git fetch origin` 後の `FETCH_HEAD` も同じ SHA。157・162 の記録と同一（構築ブランチは 157 以降動いていない）
- repo-url（submit に渡す値）: `https://github.com/shin9898/crack-128-factorer`

## 2. requirements と kit

- `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`（受付中）
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-19T01:00:00.000Z`。確認時点（07:28Z）で締切前
  - `quota.max_entries_per_account` = 40、`max_per_day` = 5
  - requirements にトップレベルの `bundle_sha256` は無い（`escrow.hashes.rules_sha256` を照合に使う）
- `GET https://make.fun/api/competitions/<slug>/kit` → HTTP 200
- `GET https://make.fun/c/<slug>/kit` → HTTP 200、application/gzip、9,030,127 bytes（157・162 と同サイズ）
- 展開した `cli/makefun.mjs` sha256 `fafba713b42dc5272c7e0d0428c5702c432d1360e2d2cfb56183100f8ec84473`（157・162 と同一）、node v22.18.0

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |

**3 者一致**。（`kit.tgz` ファイル自体の sha256 は `51a256d757c0de6d3cf523a76e25f426b9c8b6989003f2c2c966d430e9ec2ce2`。これは bundle_sha256 とは別物で、照合対象は上表の `bundle_sha256`。）

## 3. bundle

正典 R11 レシピ（`--prompt-origin other` ＋ `--prompt-via` 指定）で作成した。

実行コマンド（kit ディレクトリから、`$VIA` は下記 via 文字列）:

```
node cli/makefun.mjs bundle --repo /Users/apple/claude-queue/worktrees/165 \
  --session <build-156>/a5245cc1-...jsonl \
  --session <build-156>/dba9af88-...jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "$VIA" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt \
  --out .../bundle.tar.gz
```

- `--prompt-via` の値（本人の 2026-12-18 の決定）: `the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session`
- `--parent-session` は付けていない（指示書どおり）。
- **構築セッションの扱い**: 最初に `--session` 無しで dry-run したところ、discovery が拾ったのは submit セッション（162×2・165×1）だけで構築セッションが入らなかった。構築 worktree `/Users/apple/claude-queue/worktrees/156` は既に削除済みで、cwd が解決できず discovery が repo 所属を確認できないため。指示書手順 5「discovery で見つからなければ `--session` で実ファイルを指定」に従い、構築 worktree の project dir（`/Users/apple/.claude/projects/-Users-apple-claude-queue-worktrees-156/`）にある非 sidechain セッション 2 本を `--session` で追加した。両方とも cwd=worktree-156・gitBranch=`maint/crack-128-factorer-build-156`・isSidechain=false の、この構築ブランチの作業セッション。
- 157 で停止した `missing: the parent chats` も、162 で停止した `--prompt-via` 必須エラーも出なかった。
- bundle に含まれた 5 セッション: build-156 の `a5245cc1`（whole file）・`dba9af88`（whole file）、submit 側 `3a77e1ee`(162)・`92856736`(162)・`5eae3f7a`(165)。
- 出力: `bundle.tar.gz`（1,290,923 bytes、sha256 `77442b6e82ef53733fb8e640fc7bb913a70ea1be82e159368964e16953f29397`）。
- 警告は Warp のローカル会話検索が 20s で終わらずスキップした旨のみ（この構築は Warp 不使用）。redact は個人情報のみ除去（email 15・home paths 2817・usernames 1377・credentials 36・個人詳細 10）。

## 4. kit check

実行コマンド:

```
MAKEFUN_CREDENTIALS=~/claude-queue/.makefun/credentials \
node cli/makefun.mjs check --kit . --repo /Users/apple/claude-queue/worktrees/165 \
  --commit 1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127 \
  --transcripts .../bundle.tar.gz
```

結果: **`17 passed, 0 failed, 5 skipped, 5 checked at submission`** / `ok: every check run here passes`。rc=0。

| check | 結果 | 補足 |
|---|---|---|
| competition_open | pass | 受付中（opening 2026-12-15T03:14:02Z 〜 deadline 2026-12-19T01:00:00Z） |
| snapshot | pass | 4 files, 15,393 bytes、intake caps 内 |
| license_osi | pass | LICENSE が SPDX `MIT` |
| entrypoint | pass | root `main.py` が python3.13 を選択 |
| strategy_note | skip | 競技が strategy note を要求しない |
| repo_readme | pass | README に make.fun バッジ 3 種とリンク |
| entry_size | pass | 4 files 15,393 bytes、cap 1 MiB 内 |
| entry_source | pass | 4 files 全てソーステキスト |
| committed_secret | skip | `--dotenv` 未指定（submit 時にサイトが履歴走査） |
| transcripts_present | pass | 5 claude-code セッション |
| transcripts_recorded | pass | 5 セッション全て harness 記録 |
| thinking_wellformed | pass | 169 messages、タイムスタンプ整合 |
| thinking_in_window | pass | 222 timestamps 全て opening〜receipt の間（157 で指摘の混入は解消） |
| thinking_committed | skip | 未署名（submit --keypair が署名する） |
| thinking_reproduces | pass | 92.6%（≥30% 必要）、main.py は 146 authored lines |
| thinking_on_task | skip | harness が task terms を持たない |
| thinking_turns | pass | 26 assistant turns（≥5） |
| thinking_priced | pass | 73 usage records、既知モデルで価格付け |
| thinking_revised | pass | report-156.md は 2 messages、main.py は 1（≥2 必要・report が満たす） |
| thinking_fresh | skip | GitHub repo のため beacon root 無し |
| transcripts_run_record | pass | run record が upload と一致（other prompt・instruction files 55・MCP なし） |
| thinking_own_work | pass | 217 行中 201 行がエージェント自身の記述 |
| repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | at submission | サイトが submit 時に検査（下記）|

at-submission の 5 項目はサイト側検査。`commit_in_repo` は構築 SHA が origin に push 済みのため満たす見込み。`repo_owner` は repo owner（GitHub `shin9898`）と提出アカウントの GitHub ログインが同一である前提（prompt-013 ブリーフ）で満たす見込み。注記 2 件（gitleaks 未インストール・grading は grade-local の担当）。

## 5. submit

正典どおり署名つき submit を 1 回実行した。

実行コマンド:

```
MAKEFUN_CREDENTIALS=~/claude-queue/.makefun/credentials \
node cli/makefun.mjs submit --competition <slug> \
  --repo-url https://github.com/shin9898/crack-128-factorer \
  --commit 1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127 \
  --bundle .../bundle.tar.gz \
  --keypair ~/claude-queue/.makefun/keypair.json --kit .
```

**結果: 認証段階で停止。何もアップロードされていない。submission id なし。提出枠は未使用。**

エラー原文（wallet アドレスは公開識別子だが保守的に伏せる）:

> makefun submit: the API key stored for https://make.fun (wallet <公開 wallet アドレス・伏せ字>) expired at 2026-12-17T06:03:46.818Z: run register --keypair <file> again, or login if it came from a person's account
> (makefun submit --help for usage)

- 停止位置: submit は quota 確認・署名・アップロードの前に、保存済み API キーの失効で止まった。help の仕様どおり「the submit stops before anything is built or uploaded」に該当し、**rejected entry にもならない**ため day の提出数にもカウントされない。
- fix 文（原文）: `run register --keypair <file> again, or login if it came from a person's account`。
  - `register --keypair` は新しい wallet-only アカウントを作る経路で、提出アカウントが本人のアカウントから変わる。これは別経路回避にあたり、かつアカウント変更は範囲外。
  - `login` は本人のアカウントへの対話的な再接続（承認ページでコード承認が必要）。対話的 login は範囲外（このセッションは非対話）。
- したがって非機能要件「別経路で回避しない」「check fail / 外部呼び出し失敗ではその段階で止める」に従い、再試行せずここで停止した。
- 本人（koki）が締切 2026-12-19 10:00 JST 前に API キーを再発行（`login` で本人アカウント再接続、または運用上正しい再認証）すれば、同じ bundle（sha256 `77442b6e…`）と構築 SHA で submit のみ再実行して提出できる見込み。bundle・check は全 pass 済みで、残るのは認証だけ。

## 受け入れ基準の達否

| AC | 判定 | 根拠 |
|---|---|---|
| 1. 提出対象 = push 済み構築先端・SHA 記録 | 達 | `1ab88ebd…`、`git ls-remote origin` で origin 存在確認 |
| 2. kit 再取得・bundle_sha256 一致 | 達 | kit.json / kitapi / rules_sha256 の 3 者が `07f87036…1726a` で一致 |
| 3. 正典 R11 レシピで bundle・check 全 pass | 達 | `--prompt-origin other` ＋ `--prompt-via`、check 17 pass / 0 fail |
| 4. 署名つき submit 1 回完了・id 取得 | **未達（正当な停止）** | API キー失効でアップロード前に停止、id なし、枠未使用。範囲外の再認証が前提となるため停止 |
| 5. レポートが docs/audits にコミット | 達 | 本ファイル。初版コミット後に最終化を追記コミット |

## 資格情報の扱い

credentials と keypair.json は存在と mode のみ確認。読み取り・出力・コピーはしていない。本レポートに資格情報の値や redact 対象語は含まない。
