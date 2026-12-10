<!-- A Japanese translation is maintained in README_ja.md. When you change either README, update the other so both languages stay in sync. -->

# webapi — HOOPS AI WebAPI (minimal sample)

**Languages:** English | [日本語](README_ja.md)

FastAPI application that exposes the following endpoints:

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/files/upload` | Upload a CAD file; returns `file_id` (SHA-256 dedup) |
| `GET`  | `/files/` | List uploaded files |
| `POST` | `/CAD/viewer` | Open a CAD file in the HOOPS Web Viewer |
| `DELETE` | `/CAD/viewer` | Close viewer(s) for the current session |
| `GET` | `/CAD/viewer/show` | Serve the Web Viewer HTML page (accessed via `viewer_url`) |
| `GET` | `/CAD/viewer/colors` | Return face color data for MFR visualization |
| `POST` | `/MFR/inference` | Run Manufacturing Feature Recognition |
| `POST` | `/BRep/attributes` | Extract per-face and per-edge B-rep attributes |

## Prerequisites

- Python 3.12
- Tested with HOOPS AI 1.2.0 (also works with 1.1)
- HOOPS AI SDK installed in the same Python environment
  (obtain from your Tech Soft 3D distribution; not available on PyPI)
- A valid HOOPS AI license key
- A valid HOOPS Visualize Web license key (required for the CAD viewer endpoints)

## Setup

### 1. Install dependencies

Install the WebAPI dependencies into the **HOOPS AI virtual environment**:

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\pip.exe install -r requirements.txt
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/pip install -r requirements.txt
```

> On Ubuntu 22.04+ the system Python is externally managed (PEP 668) and will reject bare `pip install`.
> Using the HOOPS AI venv's pip avoids this restriction.

### 2. Create `.env`

**Windows:**
```bat
copy .env.example .env
```

**Linux:**
```bash
cp .env.example .env
```

Edit `.env` — set `HOOPS_AI_LICENSE`, `HOOPS_AI_TUTORIALS_DIR`, `HOOPS_AI_MFR_MODEL_NAME`, etc.

### 3. Copy the HOOPS Web Viewer JS asset into `static/`

In HOOPS AI 1.2 the bundle was renamed from `hoops-web-viewer-monolith.mjs` to `hoops-web-viewer-monolith.js` (still an ES module).
The viewer page loads `/static/hoops-web-viewer-monolith.mjs`, so always save it as `static/hoops-web-viewer-monolith.mjs`.

#### HOOPS AI 1.2 or later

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

## Start the server

Run from the `webapi/` directory using the Python executable from your HOOPS AI virtual environment.

For same-PC use, keep the default host `127.0.0.1` (not reachable from other machines):

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\python.exe main.py --port 8000
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/python main.py --port 8000
```

To reach the server from another machine, bind to all interfaces:

**Windows:**
```bat
<HOOPS_AI_INSTALL_DIR>\.venv\Scripts\python.exe main.py --host 0.0.0.0 --port 8000
```

**Linux:**
```bash
<HOOPS_AI_INSTALL_DIR>/.venv/bin/python main.py --host 0.0.0.0 --port 8000
```

> ⚠️ **Exposing the API:** Binding to `0.0.0.0` publishes this unauthenticated API on the network, where anyone who can reach the port can call it. For same-PC use keep the default `127.0.0.1`; only bind to a wider interface inside a trusted network.
>
> **Note (Linux):** If the server is not reachable from other machines, check the firewall. On Ubuntu with `ufw` enabled, open the port with:
> ```bash
> sudo ufw allow 8000/tcp
> ```
>
> For running HOOPS AI on a headless Ubuntu server (no GPU, no monitor), refer to the [community forum post](https://forum.techsoft3d.com/t/i-tried-running-hoops-ai-v1-1-headless-on-ubuntu-24-04-ec2/5165) for step-by-step instructions.

Interactive API docs are available at <http://127.0.0.1:8000/docs>.

## Environment variables (`.env`)

| Variable | Description |
|----------|-------------|
| `HOOPS_AI_LICENSE` | Your HOOPS AI & Visualize Web license key |
| `HOOPS_AI_TUTORIALS_DIR` | Absolute path to the folder where you placed [HOOPS-AI-tutorials](https://github.com/techsoft3d/HOOPS-AI-tutorials) (`notebooks`) and its data package (`packages`, see the [tutorials](https://docs.techsoft3d.com/hoops/ai/tutorials/index.html)), so that `packages` sits next to `notebooks`. Checkpoints are read from `packages/trained_ml_models` and MFR output is written to `notebooks/out`. E.g. `C:/SDK/HOOPS_AI/V1.2/HOOPS-AI-tutorials`. The former name `HOOPS_AI_SDK_DIR` is still read when this is unset (deprecated; a warning is logged). |
| `HOOPS_AI_MFR_MODEL_NAME` | Filename of the trained MFR model checkpoint |

## Notes

- The `uploads/` and `out/` directories are created automatically on first run.
- `static/*.mjs` is excluded from version control — copy it manually (see Setup above).
- This is a **minimal sample** — it is not production-ready.

### Concurrent requests

All HOOPS calls (viewer creation, MFR inference and B-rep extraction) are
serialized with a single lock, so the server handles one request at a time;
requests that arrive while another is running simply wait their turn.

### Windows power throttling

On Windows 11, if the server's console window is hidden or minimized, the OS may
apply EcoQoS power throttling and schedule the work onto the efficiency cores,
which can slow processing down. For one way to opt out, see
[`power_throttling.py`](https://github.com/toshi-bata/hoops_ai_similarity_search_server/blob/f7211a4/power_throttling.py).
