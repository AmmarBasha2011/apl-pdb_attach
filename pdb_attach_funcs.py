"""مولّد تلقائياً — مكتبة pdb_attach لـ APL.

مكتبة pdb_attach للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdb_attach، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDB_ATTACH_FUNCS = {
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف": "pdb_attach.pdb_socket.PdbIOWrapper",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_أغلق": "pdb_attach.pdb_socket.PdbIOWrapper.close",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اقرأ": "pdb_attach.pdb_socket.PdbIOWrapper.read",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اقرأ_برومبت": "pdb_attach.pdb_socket.PdbIOWrapper.read_prompt",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_اكتب": "pdb_attach.pdb_socket.PdbIOWrapper.write",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_ريدلين": "pdb_attach.pdb_socket.PdbIOWrapper.readline",
    "بدب_اتاتش_بدب_سوكيت_بدب_IO_غلاف_ريس_يوفيرور": "pdb_attach.pdb_socket.PdbIOWrapper.raise_eoferror",
    "بدب_اتاتش_بدب_سوكيت_بدب_سيرفير": "pdb_attach.pdb_socket.PdbServer",
    "بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_أغلق": "pdb_attach.pdb_socket.PdbServer.close",
    "بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_دو_ينتيراكت": "pdb_attach.pdb_socket.PdbServer.do_interact",
    "بدب_اتاتش_بدب_سوكيت_بدب_سيرفير_ضبط_تراك": "pdb_attach.pdb_socket.PdbServer.set_trace",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت": "pdb_attach.pdb_socket.PdbClient",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_ريس_يوفيرور": "pdb_attach.pdb_socket.PdbClient.raise_eoferror",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_ريكف": "pdb_attach.pdb_socket.PdbClient.recv",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند": "pdb_attach.pdb_socket.PdbClient.send",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند_اند_ريكف": "pdb_attach.pdb_socket.PdbClient.send_and_recv",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_سيند_كمد": "pdb_attach.pdb_socket.PdbClient.send_cmd",
    "بدب_اتاتش_بدب_سوكيت_بدب_كلينت_كونيكت": "pdb_attach.pdb_socket.PdbClient.connect",
    "بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول": "pdb_attach.pdb_socket.PdbInteractiveConsole",
    "بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول_اكتب": "pdb_attach.pdb_socket.PdbInteractiveConsole.write",
    "بدب_اتاتش_بدب_سوكيت_بدب_ينتيراكتيف_كونسول_راو_ينبوت": "pdb_attach.pdb_socket.PdbInteractiveConsole.raw_input",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنال": "pdb_attach.pdb_signal.PdbSignal",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_دو_ديتاتش": "pdb_attach.pdb_signal.PdbSignal.do_detach",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_ليستين": "pdb_attach.pdb_signal.PdbSignal.listen",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنال_ونليستين": "pdb_attach.pdb_signal.PdbSignal.unlisten",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنالير": "pdb_attach.pdb_signal.PdbSignaler",
    "بدب_اتاتش_بدب_سيجنال_بدب_سيجنالير_كونيكت": "pdb_attach.pdb_signal.PdbSignaler.connect",
    "بدب_اتاتش_ديتاتش_بدب_ديتاتش": "pdb_attach.detach.PdbDetach",
    "بدب_اتاتش_ديتاتش_بدب_ديتاتش_اتاتش_بريكمد_هاندلير": "pdb_attach.detach.PdbDetach.attach_precmd_handler",
    "بدب_اتاتش_ديتاتش_بدب_ديتاتش_بريكمد": "pdb_attach.detach.PdbDetach.precmd",
    "بدب_اتاتش_ديتاتش_بدب_ديتاتش_دو_ديتاتش": "pdb_attach.detach.PdbDetach.do_detach",
    "بدب_اتاتش_ديتاتش_بريكمد_لوجير": "pdb_attach.detach.precmd_logger",
    "بدب_اتاتش_ليستين": "pdb_attach.listen",
    "بدب_اتاتش_ونليستين": "pdb_attach.unlisten",
}

PDB_ATTACH_CONSTS = {
}

IMPORT_MODULES = ['pdb_attach', 'pdb_attach.detach', 'pdb_attach.pdb_signal', 'pdb_attach.pdb_socket']
IMPORT_CHECK = r"(?<![\w.])(?:pdb_attach)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDB_ATTACH_HELP = [
    "# pdb_attach - مكتبة pdb_attach للغة APL",
]

_PDB_ATTACH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdb_attach_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDB_ATTACH_CONSTS:
        return PDB_ATTACH_CONSTS[word]
    if word in PDB_ATTACH_FUNCS:
        return PDB_ATTACH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDB_ATTACH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDB_ATTACH_TOKEN.sub(_pdb_attach_replace, text)
