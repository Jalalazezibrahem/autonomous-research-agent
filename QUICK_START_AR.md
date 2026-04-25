# ⚡ دليل البدء السريع

## ✅ الأخطاء التي تم إصلاحها:

### 1. الاستيرادات الناقصة
```python
# ❌ قبل
agent.py كان يستخدم search_web() بدون استيرادها

# ✅ بعد
from tools.web_search import search_web
from tools.summarizer import summarize_text
```

### 2. نموذج غير متاح
```yaml
# ❌ قبل
model: "deepseek/deepseek-chat-v3-0324:free"  # غير متاح الآن

# ✅ بعد  
model: "openrouter/auto"  # يعمل بنجاح
```

---

## 🚀 كيفية التشغيل:

### الخطوة 1: تثبيت المتطلبات (إذا لم تكن مثبتة)
```bash
pip install -r requirements.txt
```

### الخطوة 2: التشغيل

#### الخيار A - واجهة الويب (موصى به):
```bash
streamlit run ui.py
```
ثم افتح المتصفح على: `http://localhost:8501`

#### الخيار B - سطر الأوامر:
```bash
python main.py    # Agent V1
python main2.py   # Agent V2
python main3.py   # Agent V3
```

---

## 🧪 اختبار النظام:

```bash
# اختبار شامل
python test_system.py

# اختبار الـ Agents فقط
python test_agents.py

# اختبار الاستيرادات
python test_imports.py
```

---

## 📊 النتائج:

```
✅ جميع الاستيرادات تعمل بنجاح
✅ جميع الـ Agents تتهيأ بنجاح
✅ البحث على الويب يعمل
✅ التسجيل يعمل بشكل صحيح
✅ الواجهة جاهزة للاستخدام
```

---

## 📁 هيكل المشروع:

```
AI Agent Planning/
├── agent.py              # Agent V1 (البرنامج الرئيسي)
├── agent_v2.py           # Agent V2 (ذاتي التطور)
├── agent_v3.py           # Agent V3 (قائم على الأدوات)
├── ui.py                 # واجهة Streamlit
├── utils.py              # المساعدات والتكوين
├── config.yaml           # ملف التكوين
├── main.py               # نقطة الدخول للـ V1
├── main2.py              # نقطة الدخول للـ V2
├── main3.py              # نقطة الدخول للـ V3
├── tools/                # أدوات البحث
│   ├── web_search.py     # بحث الويب
│   ├── web_reader.py     # قراءة الصفحات
│   ├── summarizer.py     # التلخيص
│   └── tool_registry.py  # إدارة الأدوات
├── logs/                 # ملفات السجل
├── requirements.txt      # المتطلبات
├── README.md             # الوثائق
├── FIXES.md              # تفاصيل الإصلاحات
└── SYSTEM_STATUS.md      # حالة النظام
```

---

## ❓ الأسئلة الشائعة:

**س: لماذا يطالب البرنامج بمفتاح API؟**
- ج: للوصول إلى خدمات OpenRouter AI

**س: كيف أحصل على مفتاح API؟**
- ج: سجل في https://openrouter.ai واحصل على المفتاح من لوحة التحكم

**س: ما الفرق بين الثلاث Agents؟**
- ج:
  - V1: يخطط أولاً ثم يبحث ثم يلخص (تسلسلي)
  - V2: يفكر في كل خطوة ويقرر التالي (ذاتي)
  - V3: يستخدم أدوات متعددة (أدوات)

**س: كيف أعرف أن البرنامج يعمل بشكل صحيح؟**
- ج: شغل `python test_system.py` وشوف النتائج الخضراء

---

## 🔧 استكشاف الأخطاء:

**خطأ: "No module named 'streamlit'"**
```bash
pip install streamlit
```

**خطأ: "API key not found"**
- تأكد من ملف `.env` يحتوي على `OPENROUTER_API_KEY`

**خطأ: "No results found"**
- تحقق من اتصالك بالإنترنت

---

## ✨ تلميحات مفيدة:

1. **للبحث الأسرع**: استخدم واجهة الويب (UI)
2. **للتطوير**: استخدم `test_system.py` للتحقق السريع
3. **للسجلات**: اطلع على `logs/agent.log`
4. **للتخصيص**: عدّل `config.yaml`

---

**كل شيء جاهز! ابدأ الآن! 🎉**