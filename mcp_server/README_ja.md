<!-- This file is the Japanese translation of README.md. When you change either README, update the other so both languages stay in sync. -->

# mcp_server — HOOPS AI MCP Server (minimal sample)

**言語 / Languages:** [English](README.md) | 日本語

Claude Desktop が 4 つのツールを通じて HOOPS AI を呼び出せるようにする FastMCP サーバーです。

| ツール | 説明 |
|--------|------|
| `upload_cad_model` | ローカルの CAD ファイルをアップロードし、`file_id` を返します |
| `open_cad_viewer` | CAD ファイルを HOOPS Web Viewer で開きます |
| `run_mfr_inference` | Manufacturing Feature Recognition を実行します |
| `get_brep_attributes` | 面ごと・エッジごとの B-rep 属性を抽出します |

## 前提条件

- Python 3.12
- [uv](https://docs.astral.sh/uv/)（推奨）または pip
- 起動していて、このマシンからアクセスできる WebAPI サーバー
  （`../webapi/README.md` を参照）
  - 同じマシン: `http://127.0.0.1:8000`
  - リモートサーバー: `http://<server-ip-or-hostname>:8000`

## セットアップ

```bash
# Install dependencies with uv
cd mcp_server
uv sync

# Or with pip
pip install httpx "mcp[cli]>=1.0.0,<2"
```

mcp 2.x では `mcp.server.fastmcp` から `FastMCP` を import できないため、`mcp` の依存には 2 未満という上限を付けています。

## Claude Desktop への登録

`claude_desktop_config.json` を編集し、`mcpServers` の下に次のエントリを追加します。

- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux:** `~/.config/Claude/claude_desktop_config.json`

**Windows:**
```json
{
  "mcpServers": {
    "hoops-ai-sample": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\path\\to\\hoops_ai_mcp_sample\\mcp_server",
        "run",
        "server.py"
      ],
      "env": {
        "HOOPS_WEBAPI_URL": "http://127.0.0.1:8000"
      }
    }
  }
}
```

**Linux / macOS:**
```json
{
  "mcpServers": {
    "hoops-ai-sample": {
      "command": "uv",
      "args": [
        "--directory",
        "/path/to/hoops_ai_mcp_sample/mcp_server",
        "run",
        "server.py"
      ],
      "env": {
        "HOOPS_WEBAPI_URL": "http://127.0.0.1:8000"
      }
    }
  }
}
```

> リモートの WebAPI サーバーの場合は、`http://127.0.0.1:8000` を `http://<server-ip-or-hostname>:8000` に置き換えてください。

> **トラブルシューティング — `uv` が見つからない場合:** Claude Desktop は限られた PATH で起動するため、ターミナルでは動作していても `uv` が見つからないことがあります。
> MCP サーバーが Claude Desktop に表示されない場合は、`"uv"` の代わりに `uv` の**フルパス**を使ってください。
>
> **Windows:**
> ```powershell
> where.exe uv   # e.g. C:\Users\<you>\.local\bin\uv.exe
> ```
>
> **Linux / macOS:**
> ```bash
> which uv   # e.g. /home/<you>/.local/bin/uv
> ```
>
> 上で見つかったフルパスで、設定の `"command"` を更新してください。

> **uv ではなく素の Python venv を使う場合**は、`"command": "uv"` とその `args` を、
> Python インタープリターと `server.py` のフルパスに置き換えてください。
>
> **Windows:**
> ```json
> "command": "C:/path/to/.venv/Scripts/python.exe",
> "args": ["C:/path/to/hoops_ai_mcp_sample/mcp_server/server.py"]
> ```
>
> **Linux / macOS:**
> ```json
> "command": "/path/to/.venv/bin/python",
> "args": ["/path/to/hoops_ai_mcp_sample/mcp_server/server.py"]
> ```

## Claude Desktop で試す

1. WebAPI サーバーを起動します（`../webapi/README.md` を参照）。
2. `claude_desktop_config.json` を編集したら、Claude Desktop を再起動します。
3. チャットで、ローカルの CAD ファイルのパスを渡します。例:

   > "Run MFR inference on C:/parts/bracket.step"

   Claude が自動的に `upload_cad_model` を呼び出し、続いて `run_mfr_inference` を呼び出します。
