import json
from gitleaks_mcp.server import TOOLS, handle_rpc_request


def test_initialize_ping_and_tools():
    assert handle_rpc_request({"jsonrpc": "2.0", "id": 1, "method": "ping"})["result"] == {}
    tl = handle_rpc_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
    assert len(tl["result"]["tools"]) == len(TOOLS)


def test_gitleaks_dry_run(tmp_path):
    r = handle_rpc_request({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "gitleaks_detect", "arguments": {"source": str(tmp_path), "dry_run": True}}})
    d = json.loads(r["result"]["content"][0]["text"])
    assert d["dry_run"] is True and "gitleaks" in d["command"]
