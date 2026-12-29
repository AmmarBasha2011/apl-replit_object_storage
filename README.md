Last updated: 2026-12-06

# مكتبة replit_object_storage للغة APL

مكتبة replit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `replit`.

## التثبيت

```
عمار مكتبة تحميل replit_object_storage
```

أو من داخل مشروعك:

```apl
استورد replit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `replit`، فلازم تكون متسطبة:

```
pip install replit.object_storage
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 18، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت` | `replit.object_storage.client.Client` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_احذف` | `replit.object_storage.client.Client.delete` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_انسخ` | `replit.object_storage.client.Client.copy` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_إلى_فيلينام` | `replit.object_storage.client.Client.download_to_filename` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_اس_بايتات` | `replit.object_storage.client.Client.download_as_bytes` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_دونلود_اس_نص` | `replit.object_storage.client.Client.download_as_text` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_قائمة` | `replit.object_storage.client.Client.list` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_بايتات` | `replit.object_storage.client.Client.upload_from_bytes` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_فيلينام` | `replit.object_storage.client.Client.upload_from_filename` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_وبلود_فروم_نص` | `replit.object_storage.client.Client.upload_from_text` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_كلينت_يكسيستس` | `replit.object_storage.client.Client.exists` | دالة |
| `ريبليت_وبجيكت_ستوراج_وبجيكت_وبجيكت` | `replit.object_storage.object.Object` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_افتراضي_بوكيت_خطأ` | `replit.object_storage.errors.DefaultBucketError` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_بوكيت_نوت_فاوند_خطأ` | `replit.object_storage.errors.BucketNotFoundError` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_تو_كثير_ريكويستس_خطأ` | `replit.object_storage.errors.TooManyRequestsError` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_فوربيدين_خطأ` | `replit.object_storage.errors.ForbiddenError` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_وبجيكت_نوت_فاوند_خطأ` | `replit.object_storage.errors.ObjectNotFoundError` | دالة |
| `ريبليت_وبجيكت_ستوراج_يرورس_وناوثوريزيد_خطأ` | `replit.object_storage.errors.UnauthorizedError` | دالة |
| `ريبليت_وبجيكت_ستوراج_كلينت_ريبليت_افتراضي_بوكيت_URL` | `replit.object_storage.client.REPLIT_DEFAULT_BUCKET_URL` | ثابت |
