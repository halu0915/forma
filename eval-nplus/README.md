# N+Star 內部評測腳本（2026-12-05）

在 nplus-box（Ubuntu、4 核心）上評測 Forma 0.4.5 用的腳本，不打算送回上游。

- task_a：雙板堆疊外殼，Forma（stack.forma）和 build123d（stack_b123d.py）兩版，加上 OCCT 回讀 STEP 的 readback.py
- task_b：DXF 牆線轉 Forma（make_dxf.py 產生測試圖，dxf2forma.py 負責轉換），把牆擠出 3D 並加上消防管線
- task_c：用 stdio 驅動 forma-mcp 的 JSON-RPC 請求
