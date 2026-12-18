# Crack 128 Big Numbers 構築レポート（チケット156）

- slug: u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb
- ブランチ: maint/crack-128-factorer-build-156
- 実施日: 2026-12-18
- 状態: 構築完了（bundle 作成・kit check・submit は未実施。後続チケット **157** の担当）

## 段階記録

1. レポート作成: 完了（雛形コミット `fd44b3d`）
2. gh 認証: `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
3. 資格情報: `~/claude-queue/.makefun/credentials` は存在する（`test -e` のみ。中身は開いていない）
4. requirements 確認（`GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200）
   - `competition.status` = `open`、harness = `program/v1`
   - `entry_fee` = `null`（参加費 $0、変更なし）
   - `deadlines.entries_close` = `2026-12-19T01:00:00.000Z`（= 2026-12-19 10:00 JST、指示書と一致）
   - 提出物（deliverables）: repo_url / commit_sha / bundle / transcripts（任意）/ title / entry_message / entry_signature / LICENSE（OSI 承認）/ main.py（リポジトリ直下、python3.13）/ `.makefun/owner.json`（GitHub owner がアカウントの login と異なる場合のみ）
5. kit 再取得と照合（`GET https://make.fun/c/<slug>/kit` → HTTP 200、application/gzip、9,030,127 bytes、tarball sha256 `51a256d757c0de6d3cf523a76e25f426b9c8b6989003f2c2c966d430e9ec2ce2`）
   - kit 側 `kit.json` の `bundle_sha256`: `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a`
   - サイト側 requirements の `escrow.hashes.rules_sha256`: `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a`
   - 判定: **一致**
   - 補足: requirements JSON に `bundle_sha256` という名前のキーは無く、同じ値が `rules_sha256` として載っている（153 と同じ構造）
6. kit の仕様（competition.yaml / RULES.txt から）
   - 実行: `python3 -P -s /bot/main.py`、Python 3.13、標準ライブラリのみ、ネットワーク無し。`/input/<id>.in`（唯一のファイル）を読み `/output/<id>.out` を書く。標準入力は閉じられている
   - 入力: 1 行目 N（1〜128）、続く N 行に X（2 ≤ X ≤ 2^62−1）
   - 出力: 1 行 1 数、素因数を非降順・単一スペース区切り
   - 制限: 各テスト wall 0.75 秒（Python 起動込み）、1 CPU、1024 MB、2 回実行で同一バイト必須。順位は CPU 時間
   - スターター: kit に starter ディレクトリは無い（`examples/` と `program/scorer/` のみ）
   - compress: kit は Python entrypoint の `makefun compress` を任意機能として記述しているだけで必須ではない。main.py は素のソースのまま提出するため、正典R11の compress 手順は**対象外**
7. 提出物の構築（構築コミット `cc6d1896b7fe6b621533bfb3df0cb393a4183bcf`）
   - `main.py`（実装コミット `ab5ec43`）: 素数 1,000 未満での試し割り → 決定的 Miller-Rabin（n < 2^64 で正確な 7 基底。小さい n には証明済みの小さい基底集合）→ `math.isqrt` による完全平方判定 → Pollard's rho（Brent の周期探索、gcd を 128 ステップごとに一括）。rho の定数は固定で、出力は決定的。重複入力はキャッシュ。`/input` が無い環境用に `main.py <in> [<out>]` のローカル実行も受け付ける
   - `LICENSE`: 1 行目 `SPDX-License-Identifier: MIT`、MIT 本文
   - `README.md`: requirements の `how_to_submit.readme_template` に沿ったバッジ 3 つ（owner/repo は `shin9898/crack-128-factorer`。`{referral_code}` は値が無いため ref パラメータごと外した）、手法、実行方法
8. 観測（ローカル: Python 3.13.2、`python3.13 -P -s main.py`）
   - 公開サンプル（3 / 360 / 999999937 / 1000000016000000063 を標準入力から渡し、competition.yaml の確認スクリプトと同じ比較）: **`Sample passed`**（`['2 2 2 3 3 5', '999999937', '1000000007 1000000009']`）
   - kit の公開例 4 件を参照出力と行比較（行末空白・末尾空行は無視。採点規則どおり）:

     | case | 結果 | 行数 | wall（`/usr/bin/time -p`） |
     |---|---|---|---|
     | ex1-brief | PASS | 3 | 0.02s |
     | ex2-edges | PASS | 15 | 0.04s |
     | p1-practice | PASS | 89 | 0.04s |
     | p2-full | PASS | 128 | 0.04s |

   - 決定性: p2-full を 2 回実行し `cmp` でバイト一致（sha256 `1126bd8c61ca134513239f2e7781b653d84eb941c6348947657e887e7322a3d4`）
   - ランダム検証（`$TMPDIR` の使い捨てスクリプト。13 基底 MR による独立判定で、積の一致・非降順・各因数の素数性を確認）: 3,858 件で不一致 0。一様乱数 3,000、半素数 500、3 素数積 300、強擬素数・Carmichael 数・2^62−1 等の端値、31 ビット素数の平方、20 ビット素数の立方を含む
   - 時間（CPU、`time.process_time`）:
     - 隠しテスト相当の構成（2^30 超の 2 素数積 5 個 + 2^24 超の 2 素数積 11 個 + 一様乱数 112 個）: **0.107 秒**
     - 最悪側の合成（31 ビット素数 2 つの積を 128 個）: 1.440 秒（1 個 0.011 秒）。brief は「2^28 超の 2 素数積は 1 テスト最大約 5 個」と定めているため隠しテストではこの構成は出ない
   - 大きな合成数 1000000016000000063 を含むケースは 0.02 秒で終了

## ブランチの差分（`99408f0` からのファイル一覧）

| ファイル | 内容 |
|---|---|
| `main.py` | 新規。素因数分解の entrypoint |
| `LICENSE` | 1 行目に SPDX 行を追加 |
| `README.md` | 書き換え。バッジ・手法・実行方法 |
| `docs/audits/crack-128-factorer-report-156.md` | 新規。本レポート |

## 後続チケット157への引き継ぎ

- bundle 作成（`node cli/makefun.mjs bundle ...`）、kit check、署名つき submit は**このチケットでは実施していない**。後続チケット **157** の担当
- 提出対象は watcher が push したこのブランチのコミット。構築コミットは `cc6d1896b7fe6b621533bfb3df0cb393a4183bcf`（レポート更新コミットはこの後に積まれるので、157 は push 後の HEAD を参照する）
- 157 で bundle_sha256 を再照合すること（今回の値: `07f87036d57c3cf04e94e29043e83515e502204a9d2e5ac4eeda53757ff1726a`）
- 157 で要確認: requirements の `repo_about` チェック（GitHub About の description・homepage `https://make.fun/bounty/<slug>`・topics `makefun,ai-agents,bounties,code`）。155 で設定済みと記録されているが、description の文言がテンプレートどおりかは 157 で確認する。`gh repo edit` は外部への変更なので本チケットでは実施していない
- 157 で可能なら `grade-local`（kit RULES.txt 記載）で公開例を通すと、採点環境との差を確かめられる
- 締切: 2026-12-19T01:00:00Z（10:00 JST）

## 資格情報の扱い

- `~/claude-queue/.makefun/credentials` は `test -e` で存在のみ確認。読み取り・出力・コピーはしていない
- 本レポートに資格情報の値は含まれない
