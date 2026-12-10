<!-- This file is the Japanese translation of README.md. When you change either README, update the other so both languages stay in sync. -->

# webapi — HOOPS AI WebAPI (minimal sample)

**言語 / Languages:** [English](README.md) | 日本語

以下のエンドポイントを公開する FastAPI アプリケーションです。

| メソッド | パス | 説明 |
|----------|------|------|
| `POST` | `/files/upload` | CAD ファイルをアップロードし、`file_id` を返します（SHA-256 による重複排除） |
| `GET`  | `/files/` | アップロード済みのファイルを一覧します |
| `POST` | `/CAD/viewer` | CAD ファイルを HOOPS Web Viewer で開きます |
| `DELETE` | `/CAD/viewer` | 現在のセッションのビューアーを閉じます |
| `GET` | `/CAD/viewer/show` | Web Viewer の HTML ページを返します（`viewer_url` からアクセスします） |
| `GET` | `/CAD/viewer/colors` | MFR 可視化のための面の色データを返します |
| `POST` | `/MFR/inference` | Manufacturing Feature Recognition を実行します |
| `POST` | `/BRep/attributes` | 面ごと・エッジごとの B-rep 属性を抽出します |

## 前提条件

- Python 3.12
- 動作を確認した版: HOOPS AI 1.2.0（1.1 でも動作します）
- 同じ Python 環境にインストールされた HOOPS AI SDK
  （Tech Soft 3D の配布物から入手します。PyPI では提供されていません）
- 有効な HOOPS AI ライセンスキー
- 有効な HOOPS Visualize Web ライセンスキー（CAD ビューアーのエンドポイントに必要です）

## セットアップ

### 1. 依存関係のインストール

WebAPI の依存関係を **HOOPS AI の仮想環境** にインストールします。

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\pip.exe install -r requirements.txt
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/pip install -r requirements.txt
```

> Ubuntu 22.04 以降では、システムの Python は外部管理（PEP 668）となっており、素の `pip install` は拒否されます。
> HOOPS AI の venv の pip を使うと、この制限を回避できます。

### 2. `.env` の作成

**Windows:**
```bat
copy .env.example .env
```

**Linux:**
```bash
cp .env.example .env
```

`.env` を編集し、`HOOPS_AI_LICENSE`、`HOOPS_AI_TUTORIALS_DIR`、`HOOPS_AI_MFR_MODEL_NAME` などを設定します。

### 3. HOOPS Web Viewer の JS アセットを `static/` にコピー

HOOPS AI 1.2 では、バンドルのファイル名が `hoops-web-viewer-monolith.mjs` から `hoops-web-viewer-monolith.js` に変わりました（中身は ES モジュールのままです）。
Viewer のページは `/static/hoops-web-viewer-monolith.mjs` を読み込むため、保存名は常に `static/hoops-web-viewer-monolith.mjs` にします。

#### HOOPS AI 1.2 以降

**Windows:**
```bat
copy "<HOOPS_AI_INSTALL_DIR>\.venv\Lib\site-packages\hoops_viewer\static\javascript\communicator\web-viewer-monolith\hoops-web-viewer-monolith.js" "static\hoops-web-viewer-monolith.mjs"
```

**Linux:**
```bash
cp "<HOOPS_AI_INSTALL_DIR>/.venv/lib/python3.12/site-packages/hoops_viewer/static/javascript/communicator/web-viewer-monolith/hoops-web-viewer-monolith.js" "static/hoops-web-viewer-monolith.mjs"
```

#### HOOPS AI 1.1

**Windows:**
```bat
copy "<HOOPS_AI_INSTALL_DIR>\.venv\Lib\site-packages\hoops_viewer\static\javascript\communicator\web-viewer-monolith\hoops-web-viewer-monolith.mjs" "static\"
```

**Linux:**
```bash
cp "<HOOPS_AI_INSTALL_DIR>/.venv/lib/python3.12/site-packages/hoops_viewer/static/javascript/communicator/web-viewer-monolith/hoops-web-viewer-monolith.mjs" "static/"
```

## サーバーの起動

`webapi/` ディレクトリから、HOOPS AI の仮想環境の Python 実行ファイルを使って実行します。

同じ PC だけで使う場合は、既定のホスト `127.0.0.1` のままにします（別のマシンからは到達できません）。

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\python.exe main.py --port 8000
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/python main.py --port 8000
```

別のマシンからサーバーにアクセスするには、すべてのインターフェイスにバインドします。

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\python.exe main.py --host 0.0.0.0 --port 8000
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/python main.py --host 0.0.0.0 --port 8000
```

> ⚠️ **API の公開:** `0.0.0.0` にバインドすると、この認証のない API がネットワークに公開され、ポートに到達できる誰もが呼び出せるようになります。同じ PC だけで使う場合は既定の `127.0.0.1` のままにし、より広いインターフェイスにバインドするのは信頼できるネットワーク内に限ってください。
>
> **注意（Linux）:** 別のマシンからサーバーに到達できない場合は、ファイアウォールを確認してください。`ufw` を有効にした Ubuntu では、次のコマンドでポートを開放します。
> ```bash
> sudo ufw allow 8000/tcp
> ```
>
> ヘッドレスの Ubuntu サーバー（GPU なし、モニターなし）で HOOPS AI を動かす手順については、[コミュニティフォーラムの記事](https://forum.techsoft3d.com/t/i-tried-running-hoops-ai-v1-1-headless-on-ubuntu-24-04-ec2/5165) を参照してください。

対話的な API ドキュメントは <http://127.0.0.1:8000/docs> で利用できます。

## 環境変数（`.env`）

| 変数 | 説明 |
|------|------|
| `HOOPS_AI_LICENSE` | HOOPS AI と Visualize Web のライセンスキー |
| `HOOPS_AI_TUTORIALS_DIR` | [HOOPS-AI-tutorials](https://github.com/techsoft3d/HOOPS-AI-tutorials)（`notebooks`）とそのデータパッケージ（`packages`。[チュートリアル](https://docs.techsoft3d.com/hoops/ai/tutorials/index.html)を参照）を置いたフォルダーの絶対パス。`packages` が `notebooks` の隣に来るように置きます。チェックポイントは `packages/trained_ml_models` から読み、MFR の出力は `notebooks/out` に書き込みます。例: `C:/SDK/HOOPS_AI/V1.2/HOOPS-AI-tutorials`。これが未設定のときは、以前の名前 `HOOPS_AI_SDK_DIR` も読みます（非推奨。警告がログに出ます）。 |
| `HOOPS_AI_MFR_MODEL_NAME` | 学習済み MFR モデルのチェックポイントのファイル名 |

## 注意

- `uploads/` と `out/` のディレクトリは初回起動時に自動的に作成されます。
- `static/*.mjs` はバージョン管理から除外されています。手動でコピーしてください（上記のセットアップを参照）。
- これは**最小構成のサンプル**であり、本番環境向けではありません。

### 同時リクエスト

すべての HOOPS 呼び出し（ビューアーの作成、MFR 推論、B-rep 抽出）は 1 つのロックで直列化されるため、
サーバーは一度に 1 つのリクエストを処理します。別のリクエストの処理中に到着したリクエストは、順番待ちになります。

### Windows の電力スロットリング

Windows 11 では、サーバーのコンソールウィンドウが非表示または最小化されていると、OS が EcoQoS の電力
スロットリングを適用し、処理を効率コアにスケジュールすることがあり、処理が遅くなる場合があります。これを
無効にする 1 つの方法については、
[`power_throttling.py`](https://github.com/toshi-bata/hoops_ai_similarity_search_server/blob/f7211a4/power_throttling.py)
を参照してください。
