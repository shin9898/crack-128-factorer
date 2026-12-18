# Crack 128 Big Numbers 提出 — チケット 157 レポート

- slug: `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb`
- 報酬: $2 USDC、締切 2026-12-19 10:00 JST（`deadlines.entries_close` = `2026-12-19T01:00:00.000Z`）
- 実施: 2026-12-18（JST, 約 13:18〜13:21 / 04:18〜04:21 UTC）、worktree `/Users/apple/claude-queue/worktrees/157`、ブランチ `maint/crack-128-factorer-submit-157`
- 作業ファイル: `/Users/apple/claude-queue/artifacts/crack-128-factorer-157/`（mode 700、リポジトリ外）

## 結論

**bundle の段で止めた。kit check と submit は実行していない。submission id はない。提出枠は未使用。**

kit の dry-run が `missing: the parent chats` を出した。prompt の origin が `handed-off` なのに、koki がプロンプトを打ち込んだ親チャットまでの鎖を bundle が持っていない。kit はこの状態では bundle を書かない（原文: "writes no bundle while a link is missing"）。親チャットのファイルは指示書に無く、推測で `--parent-session` を足すのは別経路の回避（非機能要件・禁止事項に反する）なので、ここで止めた。これは直前のチケット 154（Sofa Fluff Denial、同じ `--prompt-origin handed-off` 構成）と同一の停止理由。

| 段階 | 結果 |
|---|---|
| 1. 資格情報の存在確認 | OK（存在と mode のみ。中身は開いていない） |
| 2. 提出対象コミット | OK: `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在） |
| 3. requirements / kit 照合 | OK: 受付中（open）、entry_fee null、bundle_sha256 一致 |
| 4. bundle（dry-run） | **停止**: 親チャットが不足（run record の `missing`） |
| 5. kit check | 未実施（bundle が作れないため） |
| 6. submit | 未実施（0 回） |

## 1. 資格情報

`ls -la` で存在と mode だけ確認した。中身は開いていない。

| ファイル | mode | bytes |
|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 458 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 |
| `~/claude-queue/assets/makefun/prompt-free0.txt` | 644 | 128 |
| `~/claude-queue/assets/makefun/redact.txt` | 644 | 54 |

`/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true。

## 2. 提出対象コミット

- ブランチ: `maint/crack-128-factorer-build-156`
- `git ls-remote origin refs/heads/maint/crack-128-factorer-build-156` → `1ab88ebdd9cf2f79db9d7336e7e5cd89505b4127`（origin に存在）
- ローカルの `origin/maint/crack-128-factorer-build-156` も同じ SHA
- repo-url（submit 予定だった値）: `https://github.com/shin9898/crack-128-factorer`

## 3. requirements と kit

- `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`（受付中）
  - `entry_fee` = `null`（参加費 $0）
  - `deadlines.entries_close` = `2026-12-19T01:00:00.000Z`（10:00 JST）。確認時点 04:18Z で締切前
  - `quota.max_entries_per_account` = 40、`max_per_day` = 5
- `GET https://make.fun/c/<slug>/kit` → HTTP 200、application/gzip、9,030,127 bytes
- `cli/makefun.mjs` sha256 `fafba713b42dc5272c7e0d0428c5702c432d1360e2d2cfb56183100f8ec84473`、node v22.18.0

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |
| サイト側（requirements の `escrow.hashes.rules_sha256`。requirements にトップレベルの `bundle_sha256` は無い） | `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a` |

**一致**。

## 4. bundle（dry-run）

### 1 回目: discovery のみ

```
node cli/makefun.mjs bundle --repo /Users/apple/claude-queue/worktrees/157 \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin handed-off \
  --prompt-via "folder-queue hand-off: brief written by the orchestrator and picked up by the claude-queue watcher" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --out <dry-run> --dry-run
```

discovery が見つけたのは本セッション（157、`7b04fe70-5bb2-4415-8536-b812456b5274`）1 本だけ。構築セッション（worktree 156 は削除済み）は見つからなかった。

### 2 回目: 構築セッションを `--session` で指定（指示書の手順 5 どおり）

上に `--session` を 2 本足した（`~/.claude/projects/-Users-apple-claude-queue-worktrees-156/` の `a5245cc1-45b6-45fb-ae2b-dd6316e7d8fa.jsonl` と `dba9af88-7680-49a7-aee4-99fa06670bae.jsonl`）。

両回とも結果は同じ（rc=0、`dry run: nothing written`）:

- run record: prompt (`handed-off`)、system prompt in-session、instruction files collected（55 files）、MCP servers none used
- **run record の `missing`（原文）**:

  > missing: the parent chats: its prompt is marked handed-off, so the upload must carry its parent chats, every session of the chain that started the run up to the one where the person typed the prompt, its opening or a later message of theirs in a chat they opened (a prompt the person typed into no session the upload can carry, written in another app or handed over as a file, was handed off by no session: pass it with --prompt-file, --prompt-origin other and a --prompt-via line saying where it came from), but no chain it carries reaches that one: sessions/claude/7b04fe70-5bb2-4415-8536-b812456b5274.jsonl carries none; sessions/claude/a5245cc1-45b6-45fb-ae2b-dd6316e7d8fa.jsonl carries none; sessions/claude/dba9af88-7680-49a7-aee4-99fa06670bae.jsonl carries none

- **fix 文（原文、抜粋）**:

  > to fix: If another session started the one you build in (an agent's hand-off or brief, an orchestrator's task, or a conversation you resumed), the upload carries its parent chats: the session that started yours, the one that started that, and so on up to the session where the person you work for typed the prompt, up to four links. bundle finds them on the machine that ran them and carries each beside the sessions, and writes no bundle while a link is missing; name one it cannot find with --parent-session <file>, repeated nearest parent first. [...] Where transcripts are required, an entry received from 18 November 2026 (12:00 UTC) whose run another session started and that does not carry every link up to the person's prompt is rejected.

- prompt の本文（run record に表示されたもの）: `handed-off`、via `folder-queue hand-off`、prompt-free0.txt 由来
- 自動除去: email 6、home path 706、username 427、credential 34
- `--redact-file` の 5 語はいずれも「matched nothing」（定型の note。警告ではない）

### 2 つ目の独立した拒否リスク（thinking_in_window、構築側の問題）

dry-run は警告も出した（原文の要旨）: 構築が `/Users/apple/tools`（workbench）から読んだファイルを書いた Claude Code セッション 7 本が、いずれも**競技開始（2026-12-15T03:14:02Z）より前**に始まっているため evidence から除外された。原文の該当部:

> a session that wrote files this build read from /Users/apple/tools, was left out: its first record (...) is from before the competition opened (2026-12-15T03:14:02.000Z), and any record from before the opening gets the entry rejected (thinking_in_window), so it cannot go up as the build's evidence, and naming it with --session gets the entry rejected the same way.

これは bundle が書けない根本原因（親チャット不足）とは別の、構築側（156）に属する懸念であり本チケットの範囲外。ただし仮に親チャットが揃っても、構築コミットがこれらの外部ファイル由来コードを含む場合は authorship（`thinking_reproduces`）に不利に働きうる。

## 5〜6. kit check と submit

未実施。bundle が書けないため check に渡す bundle が無い。submit は 0 回で、この版への提出枠は未使用のまま。

## koki が判断・対応すること（締切 2026-12-19 10:00 JST）

1. **プロンプト「gameシリーズに限らず、参加費$0のものは片っ端から進めてほしい。参加費なしの回だけ出して」を打ち込んだチャットを特定する。** そのチャットから本キューの指示書が渡った鎖のファイルを、近い順に `--parent-session` で指示書に書く。Muse アプリのチャットなら書き出しファイル（過去に `parent-muse.jsonl` が `chat-log` として受理された実績あり）。
2. ローカルに残るセッションでない場合（別アプリで書いた、ファイルで渡した等）は、fix 文のとおり `--prompt-origin other` と出所を書いた `--prompt-via` に切り替えるかを決める。指示書は `handed-off` 指定なので、変えるかどうかは koki の判断。
3. 構築側の `thinking_in_window` / `thinking_reproduces` リスク（`/Users/apple/tools` 由来コード）を、提出前に構築 156 側で解消するか判断する。
4. 上を反映した提出チケットを再投入する。bundle → check → submit は署名有効期間内に続けて流す。bundle と check は HOME を上書きせず、submit だけ `HOME=/Users/apple/claude-queue` を付ける運用（過去実績）。

## 矛盾・気づき（CLAUDE.md: 発見した矛盾を報告する）

- **指示書の手順 5 は親チャットを扱っていない。** `--prompt-origin handed-off` を指定する一方で `--parent-session` が無いため、kit は bundle を書かない。2026-11-18 以降の規則（親チャットの鎖が無い handed-off の entry は拒否）と合わない。直前のチケット 154 が同一の停止理由で止まっており、その学び（親チャットの特定が未解決）が本チケット 157 に反映されないまま再投入されている。
- 構築セッションは discovery で見つからなかった（worktree 156 削除済みのため）。`--session` で補ったが、停止理由は変わらない。

## 資格情報の扱い

credentials と keypair.json は `ls -la` で存在と mode を見ただけ。読み取り・出力・コピーはしていない。本レポートに資格情報の値や redact 対象語は含まない。
