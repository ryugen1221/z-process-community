# 本机开发接口

使用兼容 Z Process 1.7.0 的工作站，先启动应用。客户端仅需 Python 3 标准库。工作站在本机回环地址提供 HTTP 接口，每次启动更新令牌。客户端从本机数据目录的 AI/endpoint.json 读取地址和令牌，通过 X-Session-Token 请求头传递。可用 ZPROCESS_DATA_ROOT 指定数据目录。不要把令牌或 endpoint.json 发给他人。

列出当前可用工具和步骤

```sh
python3 clients/zp_client.py tools
```

检查并运行一份 JSON 配方。请在仓库根目录执行，替换输入和输出路径。Windows 可用 py 启动 Python。

```sh
python3 run.py workflows/soft-film.json
python3 run.py workflows/soft-film.json --out ./exports photo.jpg
```

| 路由 | 用途 |
| --- | --- |
| GET /api/tools | 当前工具、参数与步骤 |
| POST /api/tools/run | 请求体示例 `{"tool":"modules.list","args":{}}` |
| GET /api/workflows | 内置和已保存的模板 |
| POST /api/workflows/check | 校验步骤和依赖，传入 `{"workflow": ...}` |
| POST /api/workflows/run | 执行已核对的工作流，传入 workflow、inputs、output_folder |

## 接入 AI 助手

在支持 MCP stdio 的客户端配置本机 Python 和脚本的绝对路径。启动工作站后调用 tools/list。示例桥会把 modules.list 映射为 modules_list。桥接允许读写本机照片和导出文件，限可信客户端使用。不要开放网络端口。

```json
{"mcpServers":{"zprocess":{"command":"python3","args":["/absolute/path/to/clients/zp_mcp_bridge.py"]}}}
```

## 编写模块

查看 [注册入口](hello_pack/python/subject_hello.py) 和 [清单](hello_pack/module.json)。register(api) 注册 hello.warm 调色步骤、hello.ping 工具、GET /api/hello 路由。扩展使用独立命名空间，不替换本体工具。

Mac 预览引擎使用 CPython 3.10，Windows x64 使用 CPython 3.13。用对应解释器运行 `python hello_pack/build_zpm.py`，无需工作站源码。在工作站「模块」中从文件安装生成的 .zpm 并重启。调用 hello.ping 应返回 pong 为 true。停用并重启后示例工具应消失。Windows 的示例包已验证可构建，尚待实机安装验证。
