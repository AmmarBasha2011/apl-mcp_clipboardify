# مكتبة mcp_clipboardify للغة APL

مكتبة mcp_clipboard_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_clipboard_server`.

## التثبيت

```
عمار مكتبة تحميل mcp_clipboardify
```

أو من داخل مشروعك:

```apl
استورد mcp_clipboard_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_clipboard_server`، فلازم تكون متسطبة:

```
pip install mcp-clipboardify
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 29، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_كليبورد_سيرفير_بروتوكول_إنشاء_باتش_ريسبونس` | `mcp_clipboard_server.protocol.create_batch_response` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_إنشاء_خطأ_ريسبونس` | `mcp_clipboard_server.protocol.create_error_response` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_إنشاء_سوكسيس_ريسبونس` | `mcp_clipboard_server.protocol.create_success_response` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_بارس_جسون_ربك_ميساج` | `mcp_clipboard_server.protocol.parse_json_rpc_message` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_خطأ` | `mcp_clipboard_server.protocol.JsonRpcError` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_خطأ_إلى_قاموس` | `mcp_clipboard_server.protocol.JsonRpcError.to_dict` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريسبونس` | `mcp_clipboard_server.protocol.JsonRpcResponse` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريسبونس_إلى_قاموس` | `mcp_clipboard_server.protocol.JsonRpcResponse.to_dict` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريكويست` | `mcp_clipboard_server.protocol.JsonRpcRequest` | دالة |
| `مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريكويست_فروم_قاموس` | `mcp_clipboard_server.protocol.JsonRpcRequest.from_dict` | دالة |
| `مكب_كليبورد_سيرفير_تولس_جلب_تول_خطأ_كود` | `mcp_clipboard_server.tools.get_tool_error_code` | دالة |
| `مكب_كليبورد_سيرفير_تولس_فاليدات_تول_بارامس` | `mcp_clipboard_server.tools.validate_tool_params` | دالة |
| `مكب_كليبورد_سيرفير_تولس_قائمة_تولس` | `mcp_clipboard_server.tools.list_tools` | دالة |
| `مكب_كليبورد_سيرفير_تولس_يكسيكوت_تول` | `mcp_clipboard_server.tools.execute_tool` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير` | `mcp_clipboard_server.server.MCPServer` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_باتش_ريكويستس` | `mcp_clipboard_server.server.MCPServer.handle_batch_requests` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_بينج` | `mcp_clipboard_server.server.MCPServer.handle_ping` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_تولس_استدعاء` | `mcp_clipboard_server.server.MCPServer.handle_tools_call` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_تولس_قائمة` | `mcp_clipboard_server.server.MCPServer.handle_tools_list` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_ريكويست` | `mcp_clipboard_server.server.MCPServer.handle_request` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_ينيتياليز` | `mcp_clipboard_server.server.MCPServer.handle_initialize` | دالة |
| `مكب_كليبورد_سيرفير_سيرفير_شغّل_سيرفير` | `mcp_clipboard_server.server.run_server` | دالة |
| `مكب_كليبورد_سيرفير_كلي_إنشاء_بارسير` | `mcp_clipboard_server.cli.create_parser` | دالة |
| `مكب_كليبورد_سيرفير_كلي_جلب_باكاج_فيرسيون` | `mcp_clipboard_server.cli.get_package_version` | دالة |
| `مكب_كليبورد_سيرفير_كلي_سيتوب_سيجنال_هاندليرس` | `mcp_clipboard_server.cli.setup_signal_handlers` | دالة |
| `مكب_كليبورد_سيرفير_كلي_سيجنال_هاندلير` | `mcp_clipboard_server.cli.signal_handler` | دالة |
| `مكب_كليبورد_سيرفير_كلي_مين` | `mcp_clipboard_server.cli.main` | دالة |
| `مكب_كليبورد_سيرفير_كليبورد_جلب_كليبورد` | `mcp_clipboard_server.clipboard.get_clipboard` | دالة |
| `مكب_كليبورد_سيرفير_كليبورد_ضبط_كليبورد` | `mcp_clipboard_server.clipboard.set_clipboard` | دالة |
