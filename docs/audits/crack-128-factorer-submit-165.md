# Crack 128 Big Numbers 提出 — チケット 165 レポート（157・162 の再々提出、`--prompt-origin other` ＋ `--prompt-via`）

- slug: `u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb`
- 報酬: $2 USDC、締切 2026-12-19 10:00 JST（`deadlines.entries_close` = `2026-12-19T01:00:00.000Z`）
- 作業 worktree: `/Users/apple/claude-queue/worktrees/165`、ブランチ `maint/crack-128-factorer-submit-165`
- 作業ファイル（リポジトリ外・mode 700）: `/Users/apple/claude-queue/artifacts/crack-128-factorer-165/`
- 再々提出の根拠: 157 は bundle dry-run で `missing: the parent chats` のため停止（submit 0 回）。162 は `--prompt-origin other` で `--prompt-via` 必須の引数エラーのため停止（submit 0 回）。いずれも submission id 未発行。本人が 2026-12-18 16:14 に「`--prompt-via` を指定して再々提出」を決定。本チケットの submit がこの版への初回の提出になる。

## 結論

（最終化は末尾で更新する。この見出しより下は段階ごとの観測記録。）

| 段階 | 結果 |
|---|---|
| 0. gh auth / 資格情報の存在確認 | 進行中 |
| 1. 提出対象コミット | — |
| 2. requirements / kit 照合 | — |
| 3. bundle（dry-run → 本番） | — |
| 4. kit check | — |
| 5. submit | — |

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

（記録予定）

## 3. bundle

（記録予定）

## 4. kit check

（記録予定）

## 5. submit

（記録予定）

## 資格情報の扱い

credentials と keypair.json は存在と mode のみ確認。読み取り・出力・コピーはしていない。本レポートに資格情報の値や redact 対象語は含まない。
