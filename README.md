# مكتبة aiofile للغة APL

مكتبة aiofile للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiofile`.

## التثبيت

```
عمار مكتبة تحميل aiofile
```

أو من داخل مشروعك:

```apl
استورد aiofile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiofile`، فلازم تكون متسطبة:

```
pip install aiofile
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 45، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوفيل_وتيلس_اسينك_افتح` | `aiofile.utils.async_open` | دالة |
| `يوفيل_وتيلس_بيناري_ملف_غلاف` | `aiofile.utils.BinaryFileWrapper` | دالة |
| `يوفيل_وتيلس_بيناري_ملف_غلاف_اقرأ` | `aiofile.utils.BinaryFileWrapper.read` | دالة |
| `يوفيل_وتيلس_بيناري_ملف_غلاف_اكتب` | `aiofile.utils.BinaryFileWrapper.write` | دالة |
| `يوفيل_وتيلس_بيناري_ملف_غلاف_ريدلين` | `aiofile.utils.BinaryFileWrapper.readline` | دالة |
| `يوفيل_وتيلس_ريدير` | `aiofile.utils.Reader` | دالة |
| `يوفيل_وتيلس_ريدير_اقرأ_مقطع` | `aiofile.utils.Reader.read_chunk` | دالة |
| `يوفيل_وتيلس_سطر_ريدير` | `aiofile.utils.LineReader` | دالة |
| `يوفيل_وتيلس_سطر_ريدير_ريدلين` | `aiofile.utils.LineReader.readline` | دالة |
| `يوفيل_وتيلس_كلون` | `aiofile.utils.clone` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس` | `aiofile.utils.FileIOWrapperBase` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_أغلق` | `aiofile.utils.FileIOWrapperBase.close` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_ابحث` | `aiofile.utils.FileIOWrapperBase.seek` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_اقرأ` | `aiofile.utils.FileIOWrapperBase.read` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_اكتب` | `aiofile.utils.FileIOWrapperBase.write` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_تكرار_مقطّع` | `aiofile.utils.FileIOWrapperBase.iter_chunked` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_تيل` | `aiofile.utils.FileIOWrapperBase.tell` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_ريدلين` | `aiofile.utils.FileIOWrapperBase.readline` | دالة |
| `يوفيل_وتيلس_ملف_IO_غلاف_أساس_فلوش` | `aiofile.utils.FileIOWrapperBase.flush` | دالة |
| `يوفيل_وتيلس_ملف_IO_كلونير` | `aiofile.utils.FileIOCloner` | دالة |
| `يوفيل_وتيلس_نص_ملف_غلاف` | `aiofile.utils.TextFileWrapper` | دالة |
| `يوفيل_وتيلس_نص_ملف_غلاف_اقرأ` | `aiofile.utils.TextFileWrapper.read` | دالة |
| `يوفيل_وتيلس_نص_ملف_غلاف_اكتب` | `aiofile.utils.TextFileWrapper.write` | دالة |
| `يوفيل_وتيلس_نص_ملف_غلاف_ريدلين` | `aiofile.utils.TextFileWrapper.readline` | دالة |
| `يوفيل_وتيلس_وريتير` | `aiofile.utils.Writer` | دالة |
| `يوفيل_وتيلس_ونيكود_ريدير` | `aiofile.utils.unicode_reader` | دالة |
| `يوفيل_يو_AIO_ملف` | `aiofile.aio.AIOFile` | دالة |
| `يوفيل_يو_AIO_ملف_أغلق` | `aiofile.aio.AIOFile.close` | دالة |
| `يوفيل_يو_AIO_ملف_افتح` | `aiofile.aio.AIOFile.open` | دالة |
| `يوفيل_يو_AIO_ملف_اقرأ` | `aiofile.aio.AIOFile.read` | دالة |
| `يوفيل_يو_AIO_ملف_اقرأ_بايتات` | `aiofile.aio.AIOFile.read_bytes` | دالة |
| `يوفيل_يو_AIO_ملف_اكتب` | `aiofile.aio.AIOFile.write` | دالة |
| `يوفيل_يو_AIO_ملف_اكتب_بايتات` | `aiofile.aio.AIOFile.write_bytes` | دالة |
| `يوفيل_يو_AIO_ملف_ترونكات` | `aiofile.aio.AIOFile.truncate` | دالة |
| `يوفيل_يو_AIO_ملف_ديكود_بايتات` | `aiofile.aio.AIOFile.decode_bytes` | دالة |
| `يوفيل_يو_AIO_ملف_فدسينك` | `aiofile.aio.AIOFile.fdsync` | دالة |
| `يوفيل_يو_AIO_ملف_فروم_فب` | `aiofile.aio.AIOFile.from_fp` | دالة |
| `يوفيل_يو_AIO_ملف_فسينك` | `aiofile.aio.AIOFile.fsync` | دالة |
| `يوفيل_يو_AIO_ملف_فيلينو` | `aiofile.aio.AIOFile.fileno` | دالة |
| `يوفيل_يو_AIO_ملف_كلون` | `aiofile.aio.AIOFile.clone` | دالة |
| `يوفيل_يو_AIO_ملف_ينكود_بايتات` | `aiofile.aio.AIOFile.encode_bytes` | دالة |
| `يوفيل_يو_إنشاء_كونتيكست` | `aiofile.aio.create_context` | دالة |
| `يوفيل_يو_بارس_نمط` | `aiofile.aio.parse_mode` | دالة |
| `يوفيل_يو_جلب_افتراضي_كونتيكست` | `aiofile.aio.get_default_context` | دالة |
| `يوفيل_يو_ملف_نمط` | `aiofile.aio.FileMode` | دالة |
| `يوفيل_وتيلس_ريدير_CHUNK_SIZE` | `aiofile.utils.Reader.CHUNK_SIZE` | ثابت |
| `يوفيل_وتيلس_سطر_ريدير_CHUNK_SIZE` | `aiofile.utils.LineReader.CHUNK_SIZE` | ثابت |
| `يوفيل_يو_AIO_FILE_NOT_وبينيد` | `aiofile.aio.AIO_FILE_NOT_OPENED` | ثابت |
| `يوفيل_يو_AIO_FILE_كلوسيد` | `aiofile.aio.AIO_FILE_CLOSED` | ثابت |
