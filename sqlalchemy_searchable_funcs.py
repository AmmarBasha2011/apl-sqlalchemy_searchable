"""مولّد تلقائياً — مكتبة sqlalchemy_searchable لـ APL.

مكتبة sqlalchemy_searchable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_searchable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_SEARCHABLE_FUNCS = {
    "سقلالتشيمي_سيرتشابل_SQL_كونستروكت": "sqlalchemy_searchable.SQLConstruct",
    "سقلالتشيمي_سيرتشابل_SQL_كونستروكت_سيرتش_فيكتور": "sqlalchemy_searchable.SQLConstruct.search_vector",
    "سقلالتشيمي_سيرتشابل_SQL_كونستروكت_كولومن_فيكتور": "sqlalchemy_searchable.SQLConstruct.column_vector",
    "سقلالتشيمي_سيرتشابل_أسقط_تريجير": "sqlalchemy_searchable.drop_trigger",
    "سقلالتشيمي_سيرتشابل_أسقط_سيرتش_تريجير_SQL": "sqlalchemy_searchable.DropSearchTriggerSQL",
    "سقلالتشيمي_سيرتشابل_أسقط_سيرتش_فونكتيون_SQL": "sqlalchemy_searchable.DropSearchFunctionSQL",
    "سقلالتشيمي_سيرتشابل_إنشاء_سيرتش_تريجير_SQL": "sqlalchemy_searchable.CreateSearchTriggerSQL",
    "سقلالتشيمي_سيرتشابل_إنشاء_سيرتش_فونكتيون_SQL": "sqlalchemy_searchable.CreateSearchFunctionSQL",
    "سقلالتشيمي_سيرتشابل_احذف_ليستينيرس": "sqlalchemy_searchable.remove_listeners",
    "سقلالتشيمي_سيرتشابل_تزامن_تريجير": "sqlalchemy_searchable.sync_trigger",
    "سقلالتشيمي_سيرتشابل_سيرتش": "sqlalchemy_searchable.search",
    "سقلالتشيمي_سيرتشابل_سيرتش_خيارات": "sqlalchemy_searchable.SearchOptions",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير": "sqlalchemy_searchable.SearchManager",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_أضف_ليستينير": "sqlalchemy_searchable.SearchManager.add_listener",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_ألحق_فهرس": "sqlalchemy_searchable.SearchManager.append_index",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_اتاتش_دل_ليستينيرس": "sqlalchemy_searchable.SearchManager.attach_ddl_listeners",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_احذف_ليستينيرس": "sqlalchemy_searchable.SearchManager.remove_listeners",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_بروسيس_مابير": "sqlalchemy_searchable.SearchManager.process_mapper",
    "سقلالتشيمي_سيرتشابل_سيرتش_ماناجير_ينسبيكت_كولومنس": "sqlalchemy_searchable.SearchManager.inspect_columns",
    "سقلالتشيمي_سيرتشابل_فيكتوريزيرس_فيكتوريزير": "sqlalchemy_searchable.vectorizers.Vectorizer",
    "سقلالتشيمي_سيرتشابل_فيكتوريزيرس_فيكتوريزير_امسح": "sqlalchemy_searchable.vectorizers.Vectorizer.clear",
    "سقلالتشيمي_سيرتشابل_فيكتوريزيرس_فيكتوريزير_يحتوي_تسفيكتور": "sqlalchemy_searchable.vectorizers.Vectorizer.contains_tsvector",
    "سقلالتشيمي_سيرتشابل_كومبيل_أسقط_سيرتش_تريجير_سقل": "sqlalchemy_searchable.compile_drop_search_trigger_sql",
    "سقلالتشيمي_سيرتشابل_كومبيل_أسقط_سيرتش_فونكتيون_سقل": "sqlalchemy_searchable.compile_drop_search_function_sql",
    "سقلالتشيمي_سيرتشابل_كومبيل_إنشاء_سيرتش_تريجير_سقل": "sqlalchemy_searchable.compile_create_search_trigger_sql",
    "سقلالتشيمي_سيرتشابل_كومبيل_إنشاء_سيرتش_فونكتيون_سقل": "sqlalchemy_searchable.compile_create_search_function_sql",
    "سقلالتشيمي_سيرتشابل_ماك_سيرتشابل": "sqlalchemy_searchable.make_searchable",
    "سقلالتشيمي_سيرتشابل_ينسبيكت_سيرتش_فيكتورس": "sqlalchemy_searchable.inspect_search_vectors",
}

SQLALCHEMY_SEARCHABLE_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_searchable', 'sqlalchemy_searchable.vectorizers']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_searchable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_SEARCHABLE_HELP = [
    "# sqlalchemy_searchable - مكتبة sqlalchemy_searchable للغة APL",
]

_SQLALCHEMY_SEARCHABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_searchable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_SEARCHABLE_CONSTS:
        return SQLALCHEMY_SEARCHABLE_CONSTS[word]
    if word in SQLALCHEMY_SEARCHABLE_FUNCS:
        return SQLALCHEMY_SEARCHABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_SEARCHABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_SEARCHABLE_TOKEN.sub(_sqlalchemy_searchable_replace, text)
