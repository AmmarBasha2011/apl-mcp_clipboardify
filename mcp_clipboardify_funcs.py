"""مولّد تلقائياً — مكتبة mcp_clipboardify لـ APL.

مكتبة mcp_clipboard_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_clipboard_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_CLIPBOARDIFY_FUNCS = {
    "مكب_كليبورد_سيرفير_بروتوكول_إنشاء_باتش_ريسبونس": "mcp_clipboard_server.protocol.create_batch_response",
    "مكب_كليبورد_سيرفير_بروتوكول_إنشاء_خطأ_ريسبونس": "mcp_clipboard_server.protocol.create_error_response",
    "مكب_كليبورد_سيرفير_بروتوكول_إنشاء_سوكسيس_ريسبونس": "mcp_clipboard_server.protocol.create_success_response",
    "مكب_كليبورد_سيرفير_بروتوكول_بارس_جسون_ربك_ميساج": "mcp_clipboard_server.protocol.parse_json_rpc_message",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_خطأ": "mcp_clipboard_server.protocol.JsonRpcError",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_خطأ_إلى_قاموس": "mcp_clipboard_server.protocol.JsonRpcError.to_dict",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريسبونس": "mcp_clipboard_server.protocol.JsonRpcResponse",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريسبونس_إلى_قاموس": "mcp_clipboard_server.protocol.JsonRpcResponse.to_dict",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريكويست": "mcp_clipboard_server.protocol.JsonRpcRequest",
    "مكب_كليبورد_سيرفير_بروتوكول_جسون_ربك_ريكويست_فروم_قاموس": "mcp_clipboard_server.protocol.JsonRpcRequest.from_dict",
    "مكب_كليبورد_سيرفير_تولس_جلب_تول_خطأ_كود": "mcp_clipboard_server.tools.get_tool_error_code",
    "مكب_كليبورد_سيرفير_تولس_فاليدات_تول_بارامس": "mcp_clipboard_server.tools.validate_tool_params",
    "مكب_كليبورد_سيرفير_تولس_قائمة_تولس": "mcp_clipboard_server.tools.list_tools",
    "مكب_كليبورد_سيرفير_تولس_يكسيكوت_تول": "mcp_clipboard_server.tools.execute_tool",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير": "mcp_clipboard_server.server.MCPServer",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_باتش_ريكويستس": "mcp_clipboard_server.server.MCPServer.handle_batch_requests",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_بينج": "mcp_clipboard_server.server.MCPServer.handle_ping",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_تولس_استدعاء": "mcp_clipboard_server.server.MCPServer.handle_tools_call",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_تولس_قائمة": "mcp_clipboard_server.server.MCPServer.handle_tools_list",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_ريكويست": "mcp_clipboard_server.server.MCPServer.handle_request",
    "مكب_كليبورد_سيرفير_سيرفير_MCP_سيرفير_هاندل_ينيتياليز": "mcp_clipboard_server.server.MCPServer.handle_initialize",
    "مكب_كليبورد_سيرفير_سيرفير_شغّل_سيرفير": "mcp_clipboard_server.server.run_server",
    "مكب_كليبورد_سيرفير_كلي_إنشاء_بارسير": "mcp_clipboard_server.cli.create_parser",
    "مكب_كليبورد_سيرفير_كلي_جلب_باكاج_فيرسيون": "mcp_clipboard_server.cli.get_package_version",
    "مكب_كليبورد_سيرفير_كلي_سيتوب_سيجنال_هاندليرس": "mcp_clipboard_server.cli.setup_signal_handlers",
    "مكب_كليبورد_سيرفير_كلي_سيجنال_هاندلير": "mcp_clipboard_server.cli.signal_handler",
    "مكب_كليبورد_سيرفير_كلي_مين": "mcp_clipboard_server.cli.main",
    "مكب_كليبورد_سيرفير_كليبورد_جلب_كليبورد": "mcp_clipboard_server.clipboard.get_clipboard",
    "مكب_كليبورد_سيرفير_كليبورد_ضبط_كليبورد": "mcp_clipboard_server.clipboard.set_clipboard",
}

MCP_CLIPBOARDIFY_CONSTS = {
}

IMPORT_MODULES = ['mcp_clipboard_server', 'mcp_clipboard_server.cli', 'mcp_clipboard_server.clipboard', 'mcp_clipboard_server.protocol', 'mcp_clipboard_server.server', 'mcp_clipboard_server.tools']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_clipboard_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_CLIPBOARDIFY_HELP = [
    "# mcp_clipboardify - مكتبة mcp_clipboard_server للغة APL",
]

_MCP_CLIPBOARDIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_clipboardify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_CLIPBOARDIFY_CONSTS:
        return MCP_CLIPBOARDIFY_CONSTS[word]
    if word in MCP_CLIPBOARDIFY_FUNCS:
        return MCP_CLIPBOARDIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_CLIPBOARDIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_CLIPBOARDIFY_TOKEN.sub(_mcp_clipboardify_replace, text)
