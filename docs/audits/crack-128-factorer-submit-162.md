# Crack 128 Big Numbers 提出 — チケット 162 レポート（157 の再提出、`--prompt-origin other`）

- slug: `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb`
- 報酬: $2 USDC、締切 2026-12-19 10:00 JST（`deadlines.entries_close` = `2026-12-19T01:00:00.000Z`）
- 実施: 2026-12-18 14:36〜14:37 JST（05:36〜05:37 UTC）、worktree `/Users/apple/claude-queue/worktrees/162`、ブランチ `maint/crack-128-factorer-submit-162`
- 作業ファイル: `/Users/apple/claude-queue/artifacts/crack-128-factorer-162/`（mode 700、リポジトリ外）

## 結論

**bundle の dry-run で止めた。kit check と submit は実行していない。submission id はない。提出枠は未使用のまま。**

指示書どおり `--prompt-origin other` を付け、`--prompt-via` は付けずに dry-run を実行した。kit CLI は引数の検査で拒否し、rc=1 で終了した（下に原文）。今の kit では `other` に `--prompt-via` が必須で、指示書の「--prompt-via は付けない」と両立しない。via の一行を推測で書いて進めるのは別経路の回避（非機能要件・禁止事項）にあたり、提出物の出所の申告でもあるため、ここで止めた。直前のチケット 161（Sofa Fluff Denial、同じ構成）と同じ停止理由。

| 段階 | 結果 |
|---|---|
| 1. 資格情報の存在確認 | OK（存在と mode のみ。中身は開いていない） |
| 2. 提出対象コミット | OK: `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在） |
| 3. requirements / kit 照合 | OK: 受付中（open）、entry_fee null、bundle_sha256 一致 |
| 4. bundle（dry-run） | **停止**: CLI が引数エラー（`--prompt-via` 必須）、rc=1、何も書かれていない |
| 5. kit check | 未実施（bundle が無いため） |
| 6. submit | 未実施（0 回） |

## 1. 資格情報

`ls -la` で存在と mode だけ確認した。中身は開いていない。

| ファイル | mode | bytes |
|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 458 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 |
| `~/claude-queue/assets/makefun/prompt-free0.txt` | 644 | 128 |
| `~/claude-queue/assets/makefun/redact.txt` | 644 | 54 |

`/usr/local/bin/gh auth status` → 指示書が指定するアカウントでログイン済み（Active account: true）。

## 2. 提出対象コミット

- ブランチ: `maint/crack-128-factorer-build-156`
- `git ls-remote origin refs/heads/maint/crack-128-factorer-build-156` → `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在）
- `git fetch origin` 後のローカル `origin/maint/crack-128-factorer-build-156` も同じ SHA
- 157 の記録と同じ SHA（157 以降、構築ブランチは動いていない）
- repo-url（submit 予定だった値）: `https://github.com/shin9898/crack-128-factorer`

## 3. requirements と kit

- `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`（受付中）
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-19T01:00:00.000Z`。確認時点 05:36Z で締切前
  - `quota.max_entries_per_account` = 40、`max_per_day` = 5
- `GET https://make.fun/api/competitions/<slug>/kit` → HTTP 200
- `GET https://make.fun/c/<slug>/kit` → HTTP 200、application/gzip、9,030,127 bytes（157 と同サイズ）
- `cli/makefun.mjs` sha256 `fafba713b42dc5272c7e0d0428c5702c432d1360e2d2cfb56183100f8ec84473`（157 と同じ）、node v22.18.0

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（requirements の `escrow.hashes.rules_sha256`。requirements にトップレベルの `bundle_sha256` は無い） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |

**一致**。

## 4. bundle（dry-run）

実行したコマンド（kit ディレクトリで実行）:

```
node cli/makefun.mjs bundle --repo /Users/apple/claude-queue/worktrees/162 \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --redact-file ~/claude-queue/assets/makefun/redact.txt \
  --out /Users/apple/claude-queue/artifacts/crack-128-factorer-162/bundle-dry --dry-run
```

`--prompt-via` と `--parent-session` は指示書どおり付けていない。

**結果: rc=1。エラー原文:**

> makefun bundle: --prompt-origin other names what started the run with --prompt-via "<what started it>"

（ほかは node の `ExperimentalWarning: SQLite is an experimental feature` のみ。）引数検査の段で止まったため、セッションの discovery までは進んでいない。`--out` のディレクトリも作られていない。構築セッションを `--session` で足すかどうかは discovery の結果を見て判断する手順だったが、その前で止まったので試していない。

`bundle --help` の該当原文（prompt の説明部）:

> Otherwise pass the person's words in a file with --prompt-file <file>, say how they reached you with --prompt-origin typed|scheduled|handed-off|other and, unless they were typed, say in one line what started the run with --prompt-via "<what started it>".

つまり `typed` 以外（`other` を含む）では via が必須。

## 5〜6. kit check と submit

未実施。bundle が無いため check に渡すものが無い。submit は 0 回で、この版への提出枠は未使用。

## koki が判断・対応すること（締切 2026-12-19 10:00 JST）

1. **`--prompt-via` に書く一行を決める。** プロンプト（prompt-free0.txt）がどこから来て、何がこの実行を始めたかを一行で書く。例として 157 の dry-run で使われた形は「folder-queue hand-off: brief written by the orchestrator and picked up by the claude-queue watcher」だが、これは `handed-off` 用の文面。`other` の意味（人がどのセッションにも打ち込んでいない、別アプリで書いた・ファイルで渡した、など。157 の fix 文参照）に合う文面かどうかは koki の判断。
2. 指示書手順 5 の「`--prompt-via` は付けない（other/typed 系では CLI が via 併用を拒否する前例）」を修正する。今の kit では逆で、`typed` だけが via 不要、`other` は via 必須。
3. 上を反映した提出チケットを締切前に再投入する。bundle → check → submit は署名の有効期間内に続けて流す。
4. 157 で指摘した構築側の `thinking_in_window` 警告（`/Users/apple/tools` 由来ファイルを書いたセッションが競技開始前）は未解消のまま。via を直しても check や採点で問題になりうるので、再投入前に扱いを決めておく。

## 矛盾・気づき

- **指示書手順 5 と kit CLI が食い違っている。** 指示書は「originのother/typed系ではCLIがvia併用を拒否する前例があるため via を付けない」とするが、この kit（`makefun.mjs` sha256 `fafba713…`、157・161 と同一）は `other` で via を要求する。161 の結果ファイルでも同じ矛盾が指摘されていたが、本チケットに反映されないまま投入されている。
- 157 で出た「親チャット不足」（`handed-off` の場合の停止理由）が `other` で解消されるかは、今回は引数検査の手前で止まったため確かめられていない。

## 資格情報の扱い

credentials と keypair.json は `ls -la` で存在と mode を見ただけ。読み取り・出力・コピーはしていない。本レポートに資格情報の値や redact 対象語は含まない。
