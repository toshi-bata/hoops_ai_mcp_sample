<!-- A Japanese translation is maintained in README_ja.md. When you change either README, update the other so both languages stay in sync. -->

# hoops_ai_mcp_sample

**Languages:** English | [日本語](README_ja.md)

**A minimal sample that exposes HOOPS AI as a FastAPI WebAPI and calls it from Claude Desktop via MCP.**
Created as a simple, self-contained example for a forum article.

For the background and design behind this sample, see the forum post
[Putting an AI Agent in Front of HOOPS AI via MCP](https://forum.techsoft3d.com/t/putting-an-ai-agent-in-front-of-hoops-ai-via-mcp/5179).
For the WebAPI layer specifically, see
[Wrapping HOOPS AI as a REST API with FastAPI](https://forum.techsoft3d.com/t/wrapping-hoops-ai-as-a-rest-api-with-fastapi/5168).

> ⚠️ This is a minimal sample for article purposes — it is not production-ready.
> Error handling and security are intentionally kept minimal.

---

## Overview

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

Four feature groups are implemented:

| Feature | WebAPI endpoint | MCP tool |
|---------|-----------------|----------|
| File upload | `POST /files/upload` | `upload_cad_model` |
| CAD viewer | `POST /CAD/viewer` | `open_cad_viewer` |
| MFR inference | `POST /MFR/inference` | `run_mfr_inference` |
| BRep attributes | `POST /BRep/attributes` | `get_brep_attributes` |

> No sample CAD files are included. Try it with your own 3D CAD files.

---

## What is not included

The MIT license covers only the code in this repository. Not included, and not
redistributed here:

- the HOOPS AI SDK (installed separately with your own HOOPS AI license key);
- the pretrained MFR checkpoint (`ts3d_162k_mfr.ckpt`);
- the HOOPS Web Viewer JavaScript (`hoops-web-viewer-monolith.mjs`; in HOOPS AI 1.2 copy `hoops-web-viewer-monolith.js` under the `.mjs` name — see `webapi/README.md`);
- any CAD data.

The HOOPS AI SDK, the trained models and the HOOPS Web Viewer are governed by
your own agreement with Tech Soft 3D; what you may redistribute depends on those
terms. This sample uses the viewer JavaScript bundled with the HOOPS AI
distribution; a production, end-user-facing viewer requires a separate HOOPS
Visualize Web license.

## MFR model training data

The default model `ts3d_162k_mfr.ckpt` is included in the HOOPS AI tutorial data
(`packages/trained_ml_models/`); according to the HOOPS AI 1.1 tutorial
(`5a_infer_features_using_cad_as_input.ipynb`) it was trained on data built from
the public CADSynth and MFInstSeg datasets. In HOOPS AI 1.2 it is described in
`10_recognize_machining_features.ipynb`.

> Zhang, Shuming (2024). CADSynth: A Dataset for Machining Feature Recognition in B-rep Models. V1.
> Science Data Bank. https://doi.org/10.57760/sciencedb.17011
>
> MFInstSeg: https://aistudio.baidu.com/datasetdetail/211864?lang=en

---

## Getting started

1. Set up the WebAPI server → see [`webapi/README.md`](webapi/README.md)
2. Register the MCP server with Claude Desktop → see [`mcp_server/README.md`](mcp_server/README.md)

---

## Repository layout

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
