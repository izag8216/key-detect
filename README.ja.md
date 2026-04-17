<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:1a1a2e,100:7B2FBE&height=220&section=header&text=key-detect&fontSize=60&fontAlignY=42&desc=%E6%A5%BD%E6%9B%B2%E3%82%AD%E3%83%BC%E6%A4%9C%E5%87%BA%20CLI&descSize=18&descAlignY=62&fontColor=ffffff&descColor=ccccff" />

  [![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
  [![Tests](https://img.shields.io/badge/Tests-57%20passing-2EA043?style=for-the-badge&logo=pytest&logoColor=white)](https://github.com/izag8216/key-detect)
  [![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](https://github.com/izag8216/key-detect/blob/main/LICENSE)

  **[English](README.md)** | **[日本語](#機能)**

</div>

---

**Krumhansl-Schmuckler アルゴリズム**による楽曲キー検出 CLI。librosa のクロマ特徴量抽出を使用。API キー不要、オフライン動作、完全無料。

## 機能

- **単一ファイル検出** -- `key-detect detect song.wav`
- **一括処理** -- `key-detect batch ./music/ --recursive`
- **Camelot ホイール表記** -- DJ ハーモニックミックスに最適
- **複数出力形式** -- テキスト、JSON、Rich テーブル
- **信頼度スコア** -- 検出確実性を数値化
- **チューニング推定** -- ピッチ偏差を検出
- **トップ3代替キー** -- 次点のキーを確認

## インストール

```bash
pip install key-detect
```

## 使い方

```bash
# 単一ファイルのキー検出
key-detect detect song.wav

# 詳細出力（代替キー付き）
key-detect detect song.wav -v

# JSON 出力
key-detect detect song.wav --format json

# ディレクトリの一括分析
key-detect batch ./samples/

# 再帰的バッチ + JSON
key-detect batch ./music/ -r --format json

# 信頼度フィルタ
key-detect batch ./music/ --min-confidence 0.7 --sort confidence

# Camelot ホイール参照
key-detect keys
```

## 対応フォーマット

WAV, MP3, FLAC, OGG, AIFF, AU, M4A, WMA, AAC, OPUS

## Python API

```python
from key_detect.core import analyze_file, analyze_batch

# 単一ファイル
result = analyze_file("song.wav")
print(f"{result.key} {result.mode} ({result.camelot}) - {result.confidence:.1%}")

# 一括処理
results = analyze_batch("./music/", recursive=True, min_confidence=0.5)
for r in results:
    print(f"{r.path}: {r.key} {r.mode}")
```

## アルゴリズム

1. **読み込み** -- librosa で音声を読み込み（元のサンプルレート維持）
2. **分離** -- ハーモニック成分を打楽器から分離
3. **抽出** -- CQT でクロマ特徴量を抽出
4. **相関** -- 24 の Krumhansl-Kessler キープロファイルと相関計算
5. **マッピング** -- 最良一致を Camelot ホイール表記に変換
6. **推定** -- A440 からのチューニング偏差を推定

## ライセンス

MIT License -- [LICENSE](LICENSE) を参照。

---

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=venom&color=0:1a1a2e,100:7B2FBE&height=120&section=footer" />
</div>
