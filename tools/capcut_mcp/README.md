# CapCut Desktop MCP (Windows)

1. Ekstrak, lalu: `pip install -r requirements.txt`
2. Tambahkan ke claude_desktop_config.json (sesuaikan path):

```json
{"mcpServers": {"capcut": {"command": "python",
  "args": ["C:\\capcut_mcp\\server.py"]}}}
```

3. Restart Claude Desktop, lalu coba: "Buka CapCut dan lihat layarnya".

Catatan:
- Pakai monitor utama, jendela CapCut dimaksimalkan.
- Darurat: geser mouse ke pojok kiri atas layar.
- Screenshot dikirim ke model AI, jadi jangan tampilkan data sensitif.
- Uji di proyek salinan dulu.
