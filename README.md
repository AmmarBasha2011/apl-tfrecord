# مكتبة tfrecord للغة APL

مكتبة tfrecord للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tfrecord`.

## التثبيت

```
عمار مكتبة تحميل tfrecord
```

أو من داخل مشروعك:

```apl
استورد tfrecord
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tfrecord`، فلازم تكون متسطبة:

```
pip install tfrecord
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تفريكورد_تورتش_داتاسيت_TF_ريكورد_داتاسيت` | `tfrecord.torch.dataset.TFRecordDataset` | دالة |
| `تفريكورد_تورتش_داتاسيت_مولتي_TF_ريكورد_داتاسيت` | `tfrecord.torch.dataset.MultiTFRecordDataset` | دالة |
| `تفريكورد_تولس_تفريكورد_2_يدكس_إنشاء_فهرس` | `tfrecord.tools.tfrecord2idx.create_index` | دالة |
| `تفريكورد_تولس_تفريكورد_2_يدكس_إنشاء_ينديسيس` | `tfrecord.tools.tfrecord2idx.create_indices` | دالة |
| `تفريكورد_تولس_تفريكورد_2_يدكس_مين` | `tfrecord.tools.tfrecord2idx.main` | دالة |
| `تفريكورد_ريدير_بروسيس_فيتور` | `tfrecord.reader.process_feature` | دالة |
| `تفريكورد_ريدير_تسلسل_لودير` | `tfrecord.reader.sequence_loader` | دالة |
| `تفريكورد_ريدير_تفريكورد_لودير` | `tfrecord.reader.tfrecord_loader` | دالة |
| `تفريكورد_ريدير_تفريكورد_مكرر` | `tfrecord.reader.tfrecord_iterator` | دالة |
| `تفريكورد_ريدير_مولتي_تفريكورد_لودير` | `tfrecord.reader.multi_tfrecord_loader` | دالة |
| `تفريكورد_ريدير_يكسامبل_لودير` | `tfrecord.reader.example_loader` | دالة |
| `تفريكورد_ريدير_يكستراكت_فيتور_قاموس` | `tfrecord.reader.extract_feature_dict` | دالة |
| `تفريكورد_مكرر_وتيلس_دورة` | `tfrecord.iterator_utils.cycle` | دالة |
| `تفريكورد_مكرر_وتيلس_شوفل_مكرر` | `tfrecord.iterator_utils.shuffle_iterator` | دالة |
| `تفريكورد_مكرر_وتيلس_عينة_يتيراتورس` | `tfrecord.iterator_utils.sample_iterators` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير` | `tfrecord.writer.TFRecordWriter` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير_أغلق` | `tfrecord.writer.TFRecordWriter.close` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير_اكتب` | `tfrecord.writer.TFRecordWriter.write` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير_سيرياليز_تف_تسلسل_يكسامبل` | `tfrecord.writer.TFRecordWriter.serialize_tf_sequence_example` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير_سيرياليز_تف_يكسامبل` | `tfrecord.writer.TFRecordWriter.serialize_tf_example` | دالة |
| `تفريكورد_وريتير_TF_ريكورد_وريتير_ماسكيد_كرك` | `tfrecord.writer.TFRecordWriter.masked_crc` | دالة |
| `تفريكورد_يكسامبل_ب_2_بايتات_قائمة` | `tfrecord.example_pb2.BytesList` | دالة |
| `تفريكورد_يكسامبل_ب_2_تسلسل_يكسامبل` | `tfrecord.example_pb2.SequenceExample` | دالة |
| `تفريكورد_يكسامبل_ب_2_صحيح_64_قائمة` | `tfrecord.example_pb2.Int64List` | دالة |
| `تفريكورد_يكسامبل_ب_2_عشري_قائمة` | `tfrecord.example_pb2.FloatList` | دالة |
| `تفريكورد_يكسامبل_ب_2_فيتور` | `tfrecord.example_pb2.Feature` | دالة |
| `تفريكورد_يكسامبل_ب_2_فيتور_قائمة` | `tfrecord.example_pb2.FeatureList` | دالة |
| `تفريكورد_يكسامبل_ب_2_فيتور_ليستس` | `tfrecord.example_pb2.FeatureLists` | دالة |
| `تفريكورد_يكسامبل_ب_2_فيتوريس` | `tfrecord.example_pb2.Features` | دالة |
| `تفريكورد_يكسامبل_ب_2_يكسامبل` | `tfrecord.example_pb2.Example` | دالة |
