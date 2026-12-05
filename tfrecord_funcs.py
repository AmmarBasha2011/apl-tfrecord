"""مولّد تلقائياً — مكتبة tfrecord لـ APL.

مكتبة tfrecord للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tfrecord، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TFRECORD_FUNCS = {
    "تفريكورد_تورتش_داتاسيت_TF_ريكورد_داتاسيت": "tfrecord.torch.dataset.TFRecordDataset",
    "تفريكورد_تورتش_داتاسيت_مولتي_TF_ريكورد_داتاسيت": "tfrecord.torch.dataset.MultiTFRecordDataset",
    "تفريكورد_تولس_تفريكورد_2_يدكس_إنشاء_فهرس": "tfrecord.tools.tfrecord2idx.create_index",
    "تفريكورد_تولس_تفريكورد_2_يدكس_إنشاء_ينديسيس": "tfrecord.tools.tfrecord2idx.create_indices",
    "تفريكورد_تولس_تفريكورد_2_يدكس_مين": "tfrecord.tools.tfrecord2idx.main",
    "تفريكورد_ريدير_بروسيس_فيتور": "tfrecord.reader.process_feature",
    "تفريكورد_ريدير_تسلسل_لودير": "tfrecord.reader.sequence_loader",
    "تفريكورد_ريدير_تفريكورد_لودير": "tfrecord.reader.tfrecord_loader",
    "تفريكورد_ريدير_تفريكورد_مكرر": "tfrecord.reader.tfrecord_iterator",
    "تفريكورد_ريدير_مولتي_تفريكورد_لودير": "tfrecord.reader.multi_tfrecord_loader",
    "تفريكورد_ريدير_يكسامبل_لودير": "tfrecord.reader.example_loader",
    "تفريكورد_ريدير_يكستراكت_فيتور_قاموس": "tfrecord.reader.extract_feature_dict",
    "تفريكورد_مكرر_وتيلس_دورة": "tfrecord.iterator_utils.cycle",
    "تفريكورد_مكرر_وتيلس_شوفل_مكرر": "tfrecord.iterator_utils.shuffle_iterator",
    "تفريكورد_مكرر_وتيلس_عينة_يتيراتورس": "tfrecord.iterator_utils.sample_iterators",
    "تفريكورد_وريتير_TF_ريكورد_وريتير": "tfrecord.writer.TFRecordWriter",
    "تفريكورد_وريتير_TF_ريكورد_وريتير_أغلق": "tfrecord.writer.TFRecordWriter.close",
    "تفريكورد_وريتير_TF_ريكورد_وريتير_اكتب": "tfrecord.writer.TFRecordWriter.write",
    "تفريكورد_وريتير_TF_ريكورد_وريتير_سيرياليز_تف_تسلسل_يكسامبل": "tfrecord.writer.TFRecordWriter.serialize_tf_sequence_example",
    "تفريكورد_وريتير_TF_ريكورد_وريتير_سيرياليز_تف_يكسامبل": "tfrecord.writer.TFRecordWriter.serialize_tf_example",
    "تفريكورد_وريتير_TF_ريكورد_وريتير_ماسكيد_كرك": "tfrecord.writer.TFRecordWriter.masked_crc",
    "تفريكورد_يكسامبل_ب_2_بايتات_قائمة": "tfrecord.example_pb2.BytesList",
    "تفريكورد_يكسامبل_ب_2_تسلسل_يكسامبل": "tfrecord.example_pb2.SequenceExample",
    "تفريكورد_يكسامبل_ب_2_صحيح_64_قائمة": "tfrecord.example_pb2.Int64List",
    "تفريكورد_يكسامبل_ب_2_عشري_قائمة": "tfrecord.example_pb2.FloatList",
    "تفريكورد_يكسامبل_ب_2_فيتور": "tfrecord.example_pb2.Feature",
    "تفريكورد_يكسامبل_ب_2_فيتور_قائمة": "tfrecord.example_pb2.FeatureList",
    "تفريكورد_يكسامبل_ب_2_فيتور_ليستس": "tfrecord.example_pb2.FeatureLists",
    "تفريكورد_يكسامبل_ب_2_فيتوريس": "tfrecord.example_pb2.Features",
    "تفريكورد_يكسامبل_ب_2_يكسامبل": "tfrecord.example_pb2.Example",
}

TFRECORD_CONSTS = {
}

IMPORT_MODULES = ['tfrecord', 'tfrecord.example_pb2', 'tfrecord.iterator_utils', 'tfrecord.reader', 'tfrecord.tools.tfrecord2idx', 'tfrecord.torch.dataset', 'tfrecord.writer']
IMPORT_CHECK = r"(?<![\w.])(?:tfrecord)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TFRECORD_HELP = [
    "# tfrecord - مكتبة tfrecord للغة APL",
]

_TFRECORD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tfrecord_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TFRECORD_CONSTS:
        return TFRECORD_CONSTS[word]
    if word in TFRECORD_FUNCS:
        return TFRECORD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TFRECORD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TFRECORD_TOKEN.sub(_tfrecord_replace, text)
