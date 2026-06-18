# CadQuery MCP Server

Connects Claude Desktop to CQ-editor.
Claude generates CadQuery 3D scripts and sends them directly into CQ-editor for instant rendering.

---

## How It Works

```
Claude Desktop  -->  server.py  -->  cadquery_live.py  -->  CQ-editor
   (CLIENT)          (SERVER)          (live file)          (renders)
```

1. You ask Claude to create a 3D shape
2. Claude generates a CadQuery Python script
3. server.py writes the script to cadquery_live.py
4. CQ-editor detects the change and renders the 3D shape

---

## Files

| File | Purpose |
|------|---------|
| server.py | MCP server — the bridge between Claude and CQ-editor |
| claude_desktop_config.json | Claude Desktop configuration |
| README.md | This documentation |

---

## Tools

### send_to_cqeditor(script)
Writes a CadQuery script to CQ-editor's live file.
CQ-editor renders it instantly.

### read_from_cqeditor()
Reads the current script loaded in CQ-editor.
Useful when asking Claude to modify the existing shape.

---

## Installation (This Machine)

Already installed. Python 3.10 and MCP SDK are ready.

---

## Installation (New Machine) — Step by Step

### 1. Install Python 3.10
- Download from https://www.python.org/downloads/release/python-3100/
- Check "Add Python to PATH" during install

### 2. Install CadQuery
```
pip install cadquery
pip install "pyparsing>=3.1.0"
```

### 3. Install MCP SDK
```
pip install "mcp[cli]"
```

### 4. Copy this folder to the new machine

### 5. Edit server.py
Change the LIVE_FILE path to match the new machine username:
```python
LIVE_FILE = r"C:\Users\YOUR_USERNAME\cadquery_live.py"
```

### 6. Install Claude Desktop
Download from https://claude.ai/download

### 7. Configure Claude Desktop
- Open Claude Desktop
- Go to Settings -> Developer -> Edit Config
- Copy the contents of claude_desktop_config.json into the config
- Update the python.exe path and server.py path to match the new machine
- Find Python path by running: where python  (in Command Prompt)

### 8. Restart Claude Desktop
The cadquery server will show as "running" in Developer settings.

### 9. Open CQ-editor
- Open CQ-editor
- Open the file: cadquery_live.py (created automatically on first use)
- Enable auto-reload so it refreshes when Claude writes to it

---

## Usage

In Claude Desktop chat, type:
- "Create a simple box and send it to CQ-editor"
- "Make a cylinder with a hole through the top"
- "Design a bracket 50x30x20mm with mounting holes"
- "Modify the current shape and add fillets to all edges"

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Server not showing "running" | Fully quit and restart Claude Desktop |
| Script not appearing in CQ-editor | Press F5 in CQ-editor to reload |
| Claude showing code as text | Say "send it to CQ-editor" explicitly |
| Server error on startup | Check Python path in claude_desktop_config.json |

---

## Client and Server Explained

- CLIENT = Claude Desktop (sends requests, calls tools)
- SERVER = server.py (listens, executes tools, writes files)
- Claude Desktop starts server.py automatically on launch
- They communicate via stdio (standard input/output)
