import os

train_dir = r"benchmark\common\train"
test_dir = r"benchmark\common\test"

# إضافة 3 بيوت للتدريب (House 2, 3, 4)
# توسيع فترة التدريب لتكون 16 شهر (من 1 سبتمبر 2013 إلى 31 ديسمبر 2014)
train_content = """REFIT,2,2013-09-01,2014-12-31
REFIT,3,2013-09-01,2014-12-31
REFIT,4,2013-09-01,2014-12-31
"""

# فترة الاختبار ستكون الـ 6 شهور المتبقية (من 1 يناير 2015 إلى 1 يوليو 2015) 
# سنختبر على البيت رقم 2 لكي نقارن النتائج الجديدة بالنتائج القديمة بدقة
test_content = "REFIT,2,2015-01-01,2015-07-01\n"

# تطبيق التعديلات على ملفات التدريب
for filename in os.listdir(train_dir):
    with open(os.path.join(train_dir, filename), 'w') as f:
        f.write(train_content)

# تطبيق التعديلات على ملفات الاختبار
for filename in os.listdir(test_dir):
    with open(os.path.join(test_dir, filename), 'w') as f:
        f.write(test_content)

print("تم تحديث البيانات بنجاح: تم دمج 3 بيوت وزيادة فترة التدريب!")