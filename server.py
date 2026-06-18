"""
CadQuery MCP Server

Bridges Claude Desktop and CQ-editor.
Claude generates CadQuery scripts — this server writes them directly
into CQ-editor's live file so they render instantly.

Usage
-----
1. Open C:\\Users\\YOUR_USERNAME\\cadquery_live.py in CQ-editor
2. Enable auto-reload in CQ-editor (or press F5 after each change)
3. Ask Claude: "Create a box 30x20x10mm and send it to CQ-editor"
"""

import os
from mcp.server.fastmcp import FastMCP

# ---------------------------------------------------------------
# EDIT THIS PATH to match the username on your machine
# This is the file CQ-editor has open and watches for changes
# ---------------------------------------------------------------
LIVE_FILE = r"C:\Users\vbu7\cadquery_live.py"

mcp = FastMCP(
    "cadquery",
    instructions=(
        "You are connected to CQ-editor, a CadQuery 3D modelling IDE. "
        "Whenever the user asks to create, design, model, or generate any 3D shape or part, "
        "you MUST generate a complete CadQuery Python script and call send_to_cqeditor to send it. "
        "NEVER just display the script as text — always call send_to_cqeditor. "
        "The script must always end with show_object(result) so CQ-editor can render it."
    ),
)


@mcp.tool()
def send_to_cqeditor(script: str) -> str:
    """Send a CadQuery Python script to CQ-editor. It will render the 3D shape immediately.

    ALWAYS call this tool when generating any CadQuery script.
    Never show the script as plain text — always send it here.

    Rules for the script:
    - Import cadquery at the top: import cadquery as cq
    - Assign the final shape to a variable named `result`
    - End with: show_object(result)

    Example:
        import cadquery as cq
        result = cq.Workplane("XY").box(30, 20, 10)
        show_object(result)

    Args:
        script: Complete CadQuery Python script.

    Returns a confirmation that the script was sent to CQ-editor.
    """
    try:
        with open(LIVE_FILE, "w", encoding="utf-8") as f:
            f.write(script)
        lines = script.strip().count("\n") + 1
        return (
            f"Sent to CQ-editor successfully ({lines} lines).\n"
            f"File: {LIVE_FILE}\n"
            "CQ-editor will render the shape automatically. Press F5 if it does not reload."
        )
    except Exception as e:
        return f"ERROR: Could not write to CQ-editor file — {e}"


@mcp.tool()
def read_from_cqeditor() -> str:
    """Read the current CadQuery script open in CQ-editor.

    Use this to see what is currently loaded in CQ-editor before making changes.

    Returns the current script content, or an error if the file cannot be read.
    """
    try:
        with open(LIVE_FILE, "r", encoding="utf-8") as f:
            content = f.read()
        if not content.strip():
            return "CQ-editor file is empty."
        return f"Current script in CQ-editor:\n\n{content}"
    except FileNotFoundError:
        return f"ERROR: Live file not found at {LIVE_FILE}"
    except Exception as e:
        return f"ERROR: Could not read CQ-editor file — {e}"


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
