"""مولّد تلقائياً — مكتبة qn لـ APL.

مكتبة qn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QN_FUNCS = {
    "قن_ديسك_IO_جلب_بار_دير": "qn.diskIO.getParDir",
    "قن_ديسك_IO_جيتالفيليس": "qn.diskIO.getallfiles",
    "قن_ديسك_IO_جيتفيلينام": "qn.diskIO.getfilename",
    "قن_ديسك_IO_حمّل": "qn.diskIO.load",
    "قن_ديسك_IO_حمّل_بكل": "qn.diskIO.loadPkl",
    "قن_ديسك_IO_فرّغ": "qn.diskIO.dump",
    "قن_ديسك_IO_فرّغ_بكل": "qn.diskIO.dumpPkl",
    "قن_فيز_بلوت_MDS": "qn.viz.plotMDS",
    "قن_فيز_بلوت_PCA": "qn.viz.plotPCA",
    "قن_فيز_سكاتير_3": "qn.viz.scatter3",
    "قن_قن_أضف_إلى_قاموس": "qn.qn.addToDict",
    "قن_قن_إعداد": "qn.qn.config",
    "قن_قن_برينت_يفيري": "qn.qn.printEvery",
    "قن_قن_بينس": "qn.qn.bins",
    "قن_قن_بينسبليت": "qn.qn.pinsplit",
    "قن_قن_تشونكس": "qn.qn.chunks",
    "قن_قن_تيدي_قسّم": "qn.qn.tidy_split",
    "قن_قن_جراوبي": "qn.qn.groupby",
    "قن_قن_جلب_رقم": "qn.qn.getNumber",
    "قن_قن_حمّل_سيسيون": "qn.qn.load_session",
    "قن_قن_رب_رتّب": "qn.qn.rpSort",
    "قن_قن_ريلود": "qn.qn.reload",
    "قن_قن_ساف_سيسيون": "qn.qn.save_session",
    "قن_قن_فلات_قائمة": "qn.qn.flatList",
    "قن_قن_فيكتوريز": "qn.qn.vectorize",
    "قن_قن_كد": "qn.qn.cd",
    "قن_قن_كسف_2_قائمة": "qn.qn.csv2list",
    "قن_قن_كوريكت_بفالس": "qn.qn.correct_pvals",
    "قن_قن_متوسط_حسب_فهرس": "qn.qn.averageByIndex",
    "قن_قن_ينف": "qn.qn.env",
    "قن_قن_ينفير_ستشيما": "qn.qn.inferSchema",
    "قن_ليجاسي_جلب_أساس_دير": "qn.legacy.getBaseDir",
    "قن_ليجاسي_جمت_2_جسون": "qn.legacy.gmt2json",
}

QN_CONSTS = {
}

IMPORT_MODULES = ['qn', 'qn.diskIO', 'qn.legacy', 'qn.qn', 'qn.viz']
IMPORT_CHECK = r"(?<![\w.])(?:qn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QN_HELP = [
    "# qn - مكتبة qn للغة APL",
]

_QN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QN_CONSTS:
        return QN_CONSTS[word]
    if word in QN_FUNCS:
        return QN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QN_TOKEN.sub(_qn_replace, text)
