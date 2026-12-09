<!-- This file is the Japanese translation of README.md. When you change either README, update the other so both languages stay in sync. -->

# hoops_ai_mcp_sample

**言語 / Languages:** [English](README.md) | 日本語

**HOOPS AI を FastAPI の WebAPI として公開し、MCP 経由で Claude Desktop から呼び出す最小構成のサンプルです。**
フォーラム記事のための、シンプルで自己完結したサンプルとして作成しました。

> ⚠️ これは記事のための最小構成のサンプルであり、本番環境向けではありません。
> エラー処理とセキュリティは意図的に最小限にとどめています。

このサンプルの背景と設計については、フォーラム記事
[Putting an AI Agent in Front of HOOPS AI via MCP](https://forum.techsoft3d.com/t/putting-an-ai-agent-in-front-of-hoops-ai-via-mcp/5179)
を参照してください。
WebAPI 層そのものについては、
[Wrapping HOOPS AI as a REST API with FastAPI](https://forum.techsoft3d.com/t/wrapping-hoops-ai-as-a-rest-api-with-fastapi/5168)
を参照してください。

---

## 概要

```
Claude Desktop
    │  MCP (stdio)
    ▼
mcp_server/server.py   — FastMCP, 4 MCP tools
    │  HTTP (httpx)
    ▼
webapi/main.py         — FastAPI, 4 endpoint groups
    │  Python API
    ▼
HOOPS AI SDK           — CAD loading / SCS export / MFR inference
```

4 つの機能グループを実装しています。

| 機能 | WebAPI エンドポイント | MCP ツール |
|------|-----------------------|------------|
| ファイルアップロード | `POST /files/upload` | `upload_cad_model` |
| CAD ビューアー | `POST /CAD/viewer` | `open_cad_viewer` |
| MFR 推論 | `POST /MFR/inference` | `run_mfr_inference` |
| BRep 属性 | `POST /BRep/attributes` | `get_brep_attributes` |

> サンプルの CAD ファイルは含まれていません。ご自身の 3D CAD ファイルでお試しください。

---

## 含まれていないもの

MIT ライセンスが対象とするのは、このリポジトリのコードだけです。以下のものは含まれておらず、
このリポジトリでは再配布していません。

- HOOPS AI SDK（ご自身の HOOPS AI ライセンスキーで別途インストールします）
- 学習済みの MFR チェックポイント（`ts3d_162k_mfr.ckpt`）
- HOOPS Web Viewer の JavaScript（`hoops-web-viewer-monolith.mjs`。HOOPS AI 1.2 では `hoops-web-viewer-monolith.js` を `.mjs` の名前でコピーします。詳細は `webapi/README_ja.md` を参照）
- CAD データ

HOOPS AI SDK、学習済みモデル、HOOPS Web Viewer は、ご自身と Tech Soft 3D との契約条件に従います。
再配布できる範囲はその契約条件によります。このサンプルは HOOPS AI の配布物に同梱されているビューアーの
JavaScript を使用していますが、エンドユーザー向けの本番のビューアーには HOOPS Visualize Web のライセンスが
別途必要になります。

## MFR モデルの学習データ

既定のモデル `ts3d_162k_mfr.ckpt` は HOOPS AI のチュートリアル用データ（`packages/trained_ml_models/`）に
含まれています。HOOPS AI 1.1 のチュートリアル（`5a_infer_features_using_cad_as_input.ipynb`）によると、
公開データセットの CADSynth と MFInstSeg から構築されたデータで学習されています。HOOPS AI 1.2 では
`10_recognize_machining_features.ipynb` に説明があります。

> Zhang, Shuming (2024). CADSynth: A Dataset for Machining Feature Recognition in B-rep Models. V1.
> Science Data Bank. https://doi.org/10.57760/sciencedb.17011
>
> MFInstSeg: https://aistudio.baidu.com/datasetdetail/211864?lang=en

---

## はじめに

1. WebAPI サーバーをセットアップします → [`webapi/README.md`](webapi/README.md) を参照してください
2. MCP サーバーを Claude Desktop に登録します → [`mcp_server/README.md`](mcp_server/README.md) を参照してください

---

## リポジトリ構成

```
hoops_ai_mcp_sample/
├── webapi/
│   ├── main.py              # FastAPI app — license init via lifespan
│   ├── core.py              # file_id management, CAD viewer, MFR inference, BRep attributes
│   ├── routers/
│   │   ├── files.py         # POST /files/upload, GET /files/
│   │   ├── cad.py           # POST /CAD/viewer, DELETE /CAD/viewer
│   │   ├── mfr.py           # POST /MFR/inference
│   │   └── brep.py          # POST /BRep/attributes
│   ├── static/              # place hoops-web-viewer-monolith.mjs here (not tracked)
│   ├── requirements.txt
│   ├── README.md            # WebAPI setup
│   └── README_ja.md         # WebAPI setup (Japanese)
├── mcp_server/
│   ├── server.py            # FastMCP — 4 tools
│   ├── pyproject.toml
│   ├── README.md            # MCP server setup
│   └── README_ja.md         # MCP server setup (Japanese)
├── README.md                # this file
└── README_ja.md             # this file (Japanese)
```
