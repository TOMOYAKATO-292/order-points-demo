# order-points-demo

注文の明細ごとにポイントを計算する、小さなデモです。データはすべて架空です。

- `app/points.py` ポイントの計算
- `app/db.py` テーブルの定義
- `scripts/backfill_points.py` 日用品に付いていたポイントを過去の明細から取り消す
- `tests/` テスト

```bash
python3 -m unittest discover -s tests -t .
```
