<div align="center">

# 🚀 إطار عمل SuperClaude

[![Run in Smithery](https://smithery.ai/badge/skills/SuperClaude-Org)](https://smithery.ai/skills?ns=SuperClaude-Org&utm_source=github&utm_medium=badge)


### **حوِّل Claude Code إلى منصة تطوير منظمة**

<p align="center">
  <a href="https://github.com/hesreallyhim/awesome-claude-code/">
  <img src="https://awesome.re/mentioned-badge-flat.svg" alt="Mentioned in Awesome Claude Code">
  </a>
<a href="https://github.com/SuperClaude-Org/SuperGemini_Framework" target="_blank">
  <img src="https://img.shields.io/badge/Try-SuperGemini_Framework-blue" alt="Try SuperGemini Framework"/>
</a>
<a href="https://github.com/SuperClaude-Org/SuperQwen_Framework" target="_blank">
  <img src="https://img.shields.io/badge/Try-SuperQwen_Framework-orange" alt="Try SuperQwen Framework"/>
</a>
  <img src="https://img.shields.io/badge/version-4.3.1-blue" alt="Version">
  <a href="https://github.com/SuperClaude-Org/SuperClaude_Framework/actions/workflows/test.yml">
    <img src="https://github.com/SuperClaude-Org/SuperClaude_Framework/actions/workflows/test.yml/badge.svg" alt="Tests">
  </a>
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome">
</p>

<p align="center">
  <a href="https://superclaude.netlify.app/">
    <img src="https://img.shields.io/badge/🌐_Visit_Website-blue" alt="Website">
  </a>
  <a href="https://pypi.org/project/superclaude/">
    <img src="https://img.shields.io/pypi/v/SuperClaude.svg?" alt="PyPI">
  </a>
  <a href="https://pepy.tech/projects/superclaude">
    <img src="https://static.pepy.tech/personalized-badge/superclaude?period=total&units=INTERNATIONAL_SYSTEM&left_color=BLACK&right_color=GREEN&left_text=downloads" alt="PyPI sats">
  </a>
  <a href="https://www.npmjs.com/package/@bifrost_inc/superclaude">
    <img src="https://img.shields.io/npm/v/@bifrost_inc/superclaude.svg" alt="npm">
  </a>
</p>

<p align="center">
  <a href="README.md">
    <img src="https://img.shields.io/badge/🇺🇸_English-blue" alt="English">
  </a>
  <a href="README-zh.md">
    <img src="https://img.shields.io/badge/🇨🇳_中文-red" alt="中文">
  </a>
  <a href="README-ja.md">
    <img src="https://img.shields.io/badge/🇯🇵_日本語-green" alt="日本語">
  </a>
  <a href="README-ar.md">
    <img src="https://img.shields.io/badge/العربية-darkgreen" alt="العربية">
  </a>
</p>

<p align="center">
  <a href="#-التثبيت-السريع">البدء السريع</a> •
  <a href="#-دعم-المشروع">الدعم</a> •
  <a href="#-ما-الجديد-في-الإصدار-41">الميزات</a> •
  <a href="#-التوثيق">التوثيق</a> •
  <a href="#-المساهمة">المساهمة</a>
</p>

</div>

---

<div align="center">

## 📊 **إحصائيات إطار العمل**

| **الأوامر** | **الوكلاء** | **الأوضاع** | **خوادم MCP** |
|:------------:|:----------:|:---------:|:---------------:|
| **30** | **20** | **7** | **8** |
| أوامر الشرطة المائلة | وكلاء ذكاء اصطناعي متخصصون | أوضاع سلوكية | تكاملات |

30 أمرًا من أوامر الشرطة المائلة (slash commands) تغطي دورة التطوير كاملة، من العصف الذهني إلى النشر.

</div>

---

<div align="center">

## 🎯 **نظرة عامة**

يُعد SuperClaude **إطار إعداد للبرمجة الوصفية (meta-programming)** يحوّل Claude Code إلى منصة تطوير منظمة عبر حقن تعليمات سلوكية وتنسيق المكونات. ويوفر أتمتة منهجية لسير العمل مع أدوات قوية ووكلاء أذكياء.


## إخلاء مسؤولية

هذا المشروع غير تابع لشركة Anthropic ولا معتمد منها.
أما Claude Code فهو منتج تطوّره وتصونه شركة [Anthropic](https://www.anthropic.com/).

## 📖 **للمطورين والمساهمين**

**توثيق أساسي للعمل مع إطار عمل SuperClaude:**

| المستند | الغرض | متى تقرأ |
|----------|---------|--------------|
| **[PLANNING.md](PLANNING.md)** | البنية المعمارية، مبادئ التصميم، القواعد المطلقة | بداية الجلسة، قبل التنفيذ |
| **[TASK.md](TASK.md)** | المهام الحالية، الأولويات، قائمة المهام المؤجلة | يوميًا، قبل بدء العمل |
| **[KNOWLEDGE.md](KNOWLEDGE.md)** | الخبرات المتراكمة، أفضل الممارسات، استكشاف الأخطاء وإصلاحها | عند مواجهة مشكلات، ولتعلّم الأنماط |
| **[CONTRIBUTING.md](CONTRIBUTING.md)** | إرشادات المساهمة، سير العمل | قبل إرسال طلبات السحب |
| **[مرجع الأوامر](docs/user-guide/commands.md)** | مرجع كامل لأوامر <span dir="ltr">`/sc:*`</span> الثلاثين، مع الصيغة والأمثلة وسير العمل وأدلة اتخاذ القرار | عند تعلّم SuperClaude، ولاختيار الأمر المناسب |

> **💡 نصيحة احترافية**: يقرأ Claude Code هذه الملفات في بداية الجلسة ليضمن تطويرًا متسقًا وعالي الجودة يتماشى مع معايير المشروع.
>
> **📚 جديد على SuperClaude؟** ابدأ بـ [مرجع الأوامر](docs/user-guide/commands.md) — ففيه أشجار قرار مرئية ومقارنات تفصيلية بين الأوامر وأمثلة لسير العمل، تساعدك على معرفة أي الأوامر تستخدم ومتى.

## ⚡ **التثبيت السريع**

> **مهم**: نظام الإضافات المبني على TypeScript والموصوف في التوثيق الأقدم غير متوفر بعد (مخطط له في الإصدار v5.0). لتعليمات التثبيت الحالية، اتبع الخطوات أدناه الخاصة بالإصدار v4.x.

### **الإصدار المستقر الحالي (v4.3.1)**

يعمل SuperClaude حاليًا بأوامر الشرطة المائلة.

**الخيار 1: عبر pipx (موصى به)**
```bash
# pipx: التثبيت من PyPI
pipx install superclaude

# تثبيت الأوامر (يثبّت أوامر الشرطة المائلة الثلاثين كلها)
superclaude install

# تثبيت خوادم MCP (اختياري، لقدرات أوسع)
superclaude mcp --list         # عرض خوادم MCP المتاحة
superclaude mcp                # تثبيت تفاعلي
superclaude mcp --servers tavily --servers context7  # تثبيت خوادم محددة

# التحقق من التثبيت
superclaude install --list
superclaude doctor
```

بعد التثبيت، أعد تشغيل Claude Code لتستخدم 30 أمرًا، منها:
- `/sc:research` - بحث عميق على الويب (أفضل مع Tavily MCP)
- `/sc:brainstorm` - عصف ذهني منظم
- `/sc:implement` - تنفيذ الكود
- `/sc:test` - سير عمل الاختبار
- `/sc:pm` - إدارة المشاريع
- `/sc` - عرض الأوامر الثلاثين المتاحة كلها

**الخيار 2: التثبيت المباشر من Git**
```bash
# Git: استنساخ المستودع
git clone https://github.com/SuperClaude-Org/SuperClaude_Framework.git
cd SuperClaude_Framework

# تشغيل سكريبت التثبيت
./install.sh
```

### **قادم في v5.0 (قيد التطوير)**

نعمل بنشاط على نظام إضافات جديد مبني على TypeScript (راجع المشكلة [#419](https://github.com/SuperClaude-Org/SuperClaude_Framework/issues/419) للحصول على التفاصيل). وعند إصداره سيصبح التثبيت ببساطة:

```bash
# v5.0: هذه الميزة غير متوفرة بعد
/plugin marketplace add SuperClaude-Org/superclaude-plugin-marketplace
/plugin install superclaude
```

**الحالة**: قيد التطوير. لم يُحدَّد موعد متوقع للإصدار بعد.

### **أداء أفضل (خوادم MCP اختيارية)**

للحصول على **تنفيذ أسرع بمقدار 2-3 أضعاف** واستهلاك **رموز (tokens) أقل بنسبة 30-50%**، يمكنك تثبيت خوادم MCP اختياريًا:

```bash
# خوادم MCP اختيارية للأداء المحسّن (عبر airis-mcp-gateway):
# - Serena: فهم الكود (أسرع بمقدار 2-3 أضعاف)
# - Sequential: استدلال موفّر للرموز (رموز أقل بنسبة 30-50%)
# - Tavily: بحث على الويب لـ Deep Research
# - Context7: بحث في التوثيق الرسمي
# - Mindbase: بحث دلالي عبر جميع المحادثات (تحسين اختياري)

# ملاحظة: التعلم من الأخطاء متاح عبر ReflexionMemory المضمنة (لا يتطلب تثبيتًا)
# يوفر Mindbase تحسينًا للبحث الدلالي (يتطلب ملف التعريف "recommended")
# تثبيت خوادم MCP: https://github.com/agiletec-inc/airis-mcp-gateway
# انظر docs/mcp/mcp-integration-policy.md للحصول على التفاصيل
```

**مقارنة الأداء:**
- **بدون خوادم MCP**: يعمل بكامل وظائفه، بأداء عادي ✅
- **مع خوادم MCP**: أسرع بمقدار 2-3 أضعاف، ورموز أقل بنسبة 30-50% ⚡

</div>

---

<div align="center">

## 💖 **دعم المشروع**

> لنكن صرحاء: صيانة SuperClaude تحتاج إلى وقت وموارد.
> 
> *اشتراك Claude Max وحده يكلّف 100 دولار شهريًا للاختبار، وهذا قبل حساب الساعات التي نقضيها في التوثيق وإصلاح الأخطاء وتطوير الميزات.*
> *إذا وجدت SuperClaude مفيدًا في عملك اليومي، ففكّر في دعم المشروع.*
> *حتى بضعة دولارات تساعد في تغطية الأساسيات وتُبقي التطوير نشطًا.*
> 
> كل مساهم مهم، سواء ساهم بالكود أو بالملاحظات أو بالدعم. شكرًا لكونك جزءًا من هذا المجتمع! 🙏

<table>
<tr>
<td align="center" width="33%">
  
### ☕ **Ko-fi**
[![Ko-fi](https://img.shields.io/badge/Support_on-Ko--fi-ff5e5b?logo=ko-fi)](https://ko-fi.com/superclaude)

*مساهمات لمرة واحدة*

</td>
<td align="center" width="33%">

### 🎯 **Patreon**
[![Patreon](https://img.shields.io/badge/Become_a-Patron-f96854?logo=patreon)](https://patreon.com/superclaude)

*دعم شهري*

</td>
<td align="center" width="33%">

### 💜 **GitHub**
[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsor-30363D?logo=github-sponsors)](https://github.com/sponsors/SuperClaude-Org)

*مستويات مرنة*

</td>
</tr>
</table>

### **ما يتيحه دعمك:**

| العنصر | التكلفة/التأثير |
|------|-------------|
| 🔬 **اختبار Claude Max** | 100 دولار شهريًا للتحقق والاختبار |
| ⚡ **تطوير الميزات** | قدرات وتحسينات جديدة |
| 📚 **التوثيق** | أدلة وأمثلة شاملة |
| 🤝 **دعم المجتمع** | استجابة سريعة للمشكلات وتقديم المساعدة |
| 🔧 **تكامل MCP** | اختبار اتصالات الخوادم الجديدة |
| 🌐 **البنية التحتية** | تكاليف الاستضافة والنشر |

> **ملاحظة:** لا ضغط عليك على أي حال، فإطار العمل سيبقى مفتوح المصدر في كل الأحوال. ومجرد معرفة أن الناس يستخدمونه ويقدّرونه يحفّزنا. والمساهمة بالكود أو التوثيق أو التعريف بالمشروع تساعد أيضًا! 🙏

</div>

---

<div align="center">

## 🎉 **ما الجديد في الإصدار 4.1**

> *يركّز الإصدار 4.1 على تعزيز استقرار بنية أوامر الشرطة المائلة، وتطوير قدرات الوكلاء، وتحسين التوثيق.*

<table>
<tr>
<td width="50%">

### 🤖 **نظام وكلاء أذكى**
**20 وكيلًا متخصصًا** بخبرات في مجالات محددة:
- وكيل PM (إدارة المشاريع) يضمن التعلم المستمر عبر التوثيق المنهجي
- وكيل Deep Research للبحث المستقل على الويب
- مهندس أمن يكتشف الثغرات الحقيقية
- معماري واجهات أمامية يفهم أنماط واجهة المستخدم
- التنسيق التلقائي بناءً على السياق
- خبرة متخصصة في المجال عند الطلب

</td>
<td width="50%">

### ⚡ **أداء محسّن**
**إطار عمل أصغر، مشاريع أكبر:**
- حجم أصغر لإطار العمل
- مساحة سياق أكبر لكودك
- إمكانية محادثات أطول
- إتاحة عمليات معقدة

</td>
</tr>
<tr>
<td width="50%">

### 🔧 **تكامل خوادم MCP**
**8 خوادم قوية** بتثبيت سهل عبر سطر الأوامر (CLI):

```bash
# MCP: عرض الخوادم المتاحة
superclaude mcp --list

# تثبيت خوادم محددة
superclaude mcp --servers tavily context7

# تثبيت تفاعلي
superclaude mcp
```

**الخوادم المتاحة:**
- خادم **Tavily**: البحث الأساسي على الويب (Deep Research)
- خادم **Context7**: البحث في التوثيق الرسمي
- خادم **Sequential-Thinking**: الاستدلال متعدد الخطوات
- خادم **Serena**: استمرارية الجلسة والذاكرة
- خادم **Playwright**: أتمتة عدة متصفحات
- خادم **Magic**: توليد مكونات واجهة المستخدم
- خادم **Morphllm-Fast-Apply**: تعديلات على الكود تراعي السياق
- خادم **Chrome DevTools**: تحليل الأداء
- خادم **deja-vu**: البحث في جلسات الوكلاء السابقة المحفوظة على القرص

</td>
<td width="50%">

### 🎯 **الأوضاع السلوكية**
**7 أوضاع تكيفية** لسياقات مختلفة:
- **العصف الذهني**: يطرح الأسئلة الصحيحة
- **لجنة الأعمال** (Business Panel): تحليل استراتيجي بآراء عدة خبراء
- وضع **Deep Research**: بحث مستقل على الويب
- **التنسيق** (Orchestration): تنسيق الأدوات بكفاءة
- **كفاءة الرموز** (Token-Efficiency): توفير 30-50% من السياق
- **إدارة المهام**: تنظيم منهجي
- **الاستبطان** (Introspection): تحليل ما وراء معرفي

</td>
</tr>
<tr>
<td width="50%">

### 📚 **تجديد شامل للتوثيق**
**إعادة كتابة كاملة** للمطورين:
- أمثلة وحالات استخدام حقيقية
- الأخطاء الشائعة موثقة
- أمثلة عملية لسير العمل
- هيكل تنقل أفضل

</td>
<td width="50%">

### 🧪 **استقرار محسّن**
**تركيز على الموثوقية:**
- إصلاحات أخطاء للأوامر الأساسية
- تحسين تغطية الاختبار
- معالجة أخطاء أكثر قوة
- تحسينات على مسار CI/CD

</td>
</tr>
</table>

</div>

---

<div align="center">

## 🔬 **قدرات البحث العميق**

### **بحث مستقل على الويب متوافق مع بنية وكيل DR**

يقدّم SuperClaude v4.2 قدرات شاملة للبحث العميق تتيح بحثًا على الويب مستقلًا وتكيفيًا وذكيًا.

<table>
<tr>
<td width="50%">

### 🎯 **التخطيط التكيفي**
**ثلاث استراتيجيات ذكية:**
- **التخطيط فقط** (Planning-Only): تنفيذ مباشر للاستعلامات الواضحة
- **تخطيط النية** (Intent-Planning): توضيح الطلبات الغامضة
- **الموحّد** (Unified): تحسين الخطة بالتعاون معك (الافتراضي)

</td>
<td width="50%">

### 🔄 **الاستدلال متعدد القفزات**
**حتى 5 عمليات بحث تكرارية:**
- توسيع الكيانات (ورقة بحثية ← مؤلفون ← أعمال)
- تعميق المفاهيم (موضوع ← تفاصيل ← أمثلة)
- التسلسل الزمني (حالي ← تاريخي)
- السلاسل السببية (أثر ← سبب ← وقاية)

</td>
</tr>
<tr>
<td width="50%">

### 📊 **تقييم الجودة**
**التحقق القائم على الثقة:**
- تقييم مصداقية المصدر (0.0-1.0)
- تتبع اكتمال التغطية
- تقييم تماسك التوليف (synthesis)
- الحد الأدنى: 0.6، الهدف: 0.8

</td>
<td width="50%">

### 🧠 **التعلم القائم على الحالات**
**الذكاء عبر الجلسات:**
- التعرف على الأنماط وإعادة استخدامها
- تحسين الاستراتيجية بمرور الوقت
- حفظ صيغ الاستعلامات الناجحة
- تتبع تحسين الأداء

</td>
</tr>
</table>

### **استخدام أمر البحث**

```bash
# research: بحث أساسي مع عمق تلقائي
/research "latest AI developments 2024"

# بحث بعمق متحكم فيه (عبر الخيارات في TypeScript)
/research "quantum computing breakthroughs"  # depth: exhaustive

# اختيار استراتيجية محددة
/research "market analysis"  # strategy: planning-only

# بحث مصفّى حسب النطاق (تكامل Tavily MCP)
/research "React patterns"  # domains: reactjs.org,github.com
```

### **مستويات عمق البحث**

| العمق | المصادر | القفزات | الوقت | الأنسب لـ |
|:-----:|:-------:|:----:|:----:|----------|
| **سريع** | 5-10 | 1 | ~ دقيقتان | حقائق سريعة، استعلامات بسيطة |
| **قياسي** | 10-20 | 3 | ~5 دقائق | بحث عام (الافتراضي) |
| **عميق** | 20-40 | 4 | ~8 دقائق | تحليل شامل |
| **مستفيض** | 40+ | 5 | ~10 دقائق | بحث على المستوى الأكاديمي |

### **تنسيق الأدوات المتكامل**

ينسق نظام البحث العميق بذكاء أدوات متعددة:
- خادم **Tavily MCP**: البحث الأساسي على الويب والاستكشاف
- خادم **Playwright MCP**: استخراج المحتوى المعقد
- خادم **Sequential MCP**: الاستدلال متعدد الخطوات والتوليف
- خادم **Serena MCP**: الذاكرة واستمرارية التعلم
- خادم **Context7 MCP**: البحث في التوثيق التقني

</div>

---

<div align="center">

## 📚 **التوثيق**

### **الدليل الكامل لـ SuperClaude**

<table>
<tr>
<th align="center">🚀 البدء</th>
<th align="center">📖 أدلة المستخدم</th>
<th align="center">🛠️ موارد المطورين</th>
<th align="center">📋 المراجع</th>
</tr>
<tr>
<td valign="top">

- 📝 [**دليل البدء السريع**](docs/getting-started/quick-start.md)  
  *ابدأ العمل بسرعة*

- 💾 [**دليل التثبيت**](docs/getting-started/installation.md)  
  *تعليمات الإعداد التفصيلية*

</td>
<td valign="top">

- 🎯 [**أوامر الشرطة المائلة**](docs/reference/commands-list.md)
  *الأوامر الثلاثون كلها مرتبة حسب الفئة*

- 🤖 [**دليل الوكلاء**](docs/user-guide/agents.md)  
  *20 وكيلًا متخصصًا*

- 🎨 [**الأوضاع السلوكية**](docs/user-guide/modes.md)  
  *7 أوضاع تكيفية*

- 🚩 [**دليل الخيارات (flags)**](docs/user-guide/flags.md)  
  *التحكم في السلوكيات*

- 🔧 [**خوادم MCP**](docs/user-guide/mcp-servers.md)  
  *8 خوادم للتكامل*

- 💼 [**إدارة الجلسات**](docs/user-guide/session-management.md)  
  *حفظ الحالة واستعادتها*

</td>
<td valign="top">

- 🏗️ [**البنية التقنية**](docs/developer-guide/technical-architecture.md)  
  *تفاصيل تصميم النظام*

- 💻 [**المساهمة بالكود**](docs/developer-guide/contributing-code.md)  
  *سير عمل التطوير*

- 🧪 [**الاختبار وتصحيح الأخطاء**](docs/developer-guide/testing-debugging.md)  
  *ضمان الجودة*

</td>
<td valign="top">
- 📓 [**كتاب وصفات الأمثلة**](docs/reference/examples-cookbook.md)  
  *وصفات من الواقع*

- 🔍 [**استكشاف الأخطاء وإصلاحها**](docs/reference/troubleshooting.md)  
  *مشكلات شائعة وحلولها*

</td>
</tr>
</table>

</div>

---

<div align="center">

## 🤝 **المساهمة**

### **انضم إلى مجتمع SuperClaude**

نرحّب بالمساهمات بكل أنواعها! إليك كيف يمكنك المساعدة:

| الأولوية | المجال | الوصف |
|:--------:|------|-------------|
| 📝 **عالية** | التوثيق | تحسين الأدلة، إضافة أمثلة، إصلاح الأخطاء الإملائية |
| 🔧 **عالية** | تكامل MCP | إضافة إعدادات الخوادم، اختبار التكاملات |
| 🎯 **متوسطة** | سير العمل | إنشاء أنماط ووصفات للأوامر |
| 🧪 **متوسطة** | الاختبار | إضافة اختبارات، التحقق من الميزات |
| 🌐 **منخفضة** | التدويل (i18n) | ترجمة التوثيق إلى لغات أخرى |

<p align="center">
  <a href="CONTRIBUTING.md">
    <img src="https://img.shields.io/badge/📖_Read-Contributing_Guide-blue" alt="Contributing Guide">
  </a>
  <a href="https://github.com/SuperClaude-Org/SuperClaude_Framework/graphs/contributors">
    <img src="https://img.shields.io/badge/👥_View-All_Contributors-green" alt="Contributors">
  </a>
</p>

</div>

---

<div align="center">

## ⚖️ **الترخيص**

هذا المشروع مرخّص بموجب **رخصة MIT**، راجع ملف [LICENSE](LICENSE) للتفاصيل.

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg?" alt="MIT License">
</p>

</div>

---

<div align="center">

## ⭐ **تاريخ النجوم**

<a href="https://star-history.dera.page/#SuperClaude-Org/SuperClaude_Framework&Timeline">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline" />
   <img alt="Star History Chart" src="https://star-history.dera.page/svg?repos=SuperClaude-Org/SuperClaude_Framework&type=Timeline" />
 </picture>
</a>


</div>

---

<div align="center">

### **🚀 بُني بشغف على يد مجتمع SuperClaude**

<p align="center">
  <sub>صُنع بـ ❤️ للمطورين الذين يتخطون الحدود</sub>
</p>

<p align="center">
  <a href="#-إطار-عمل-superclaude">العودة إلى الأعلى ↑</a>
</p>

</div>

---

## 📋 **الأوامر الثلاثون كلها**

<details>
<summary><b>انقر لعرض القائمة الكاملة للأوامر</b></summary>

### 🧠 التخطيط والتصميم (4)
- `/brainstorm` - العصف الذهني المنظم
- `/design` - البنية المعمارية للنظام
- `/estimate` - تقدير الوقت/الجهد
- `/spec-panel` - تحليل المواصفات

### 💻 التطوير (5)
- `/implement` - تنفيذ الكود
- `/build` - سير عمل البناء
- `/improve` - تحسينات الكود
- `/cleanup` - إعادة الهيكلة
- `/explain` - شرح الكود

### 🧪 الاختبار والجودة (4)
- `/test` - توليد الاختبارات
- `/analyze` - تحليل الكود
- `/troubleshoot` - تصحيح الأخطاء
- `/reflect` - المراجعات الاستعادية

### 📚 التوثيق (2)
- `/document` - توليد التوثيق
- `/help` - مساعدة الأوامر

### 🔧 التحكم في الإصدارات (1)
- `/git` - عمليات Git

### 📊 إدارة المشاريع (3)
- `/pm` - إدارة المشاريع
- `/task` - تتبع المهام
- `/workflow` - أتمتة سير العمل

### 🔍 البحث والتحليل (2)
- `/research` - بحث عميق على الويب
- `/business-panel` - تحليل الأعمال

### 🎯 أدوات مساعدة (9)
- `/agent` - وكلاء الذكاء الاصطناعي
- `/index-repo` - فهرسة المستودع
- `/index` - اسم مستعار للفهرسة
- `/recommend` - توصيات الأوامر
- `/select-tool` - اختيار الأداة
- `/spawn` - مهام متوازية
- `/load` - تحميل الجلسات
- `/save` - حفظ الجلسات
- `/sc` - إظهار جميع الأوامر

[**📖 عرض المرجع التفصيلي للأوامر ←**](docs/reference/commands-list.md)

</details>

