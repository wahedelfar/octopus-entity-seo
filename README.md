# 🐙 Octopus Entity SEO — طريقة الأخطبوط

**إزاي تخلي جوجل يعرض تعريفًا جاهزًا بيك (أو ببراندك) أول ما حد يبحث باسمك — من غير إعلانات.**

> Google does not rank pages. Google understands **entities**. Build your entity right, and you own your name's search results.

---

## المشكلة

أغلب الناس عندها صفحات متبعثرة: حساب هنا، وموقع هناك، ومدونة ثالثة باسم مختلف شوية. جوجل مش قادر يربطهم ببعض، فبيعاملك كأشباح منفصلة — ولا صفحة فيهم بتكسب بحث اسمك، ولا حد بيلاقي «الخلاصة» بتاعتك جاهزة.

## الطريقة: الأخطبوط 🐙

جسم واحد في المركز، وأذرع كتير مترابطة حواليه. أربع ركائز:

### ١. اسم واحد موحّد
نفس الاسم بنفس الإملاء بالظبط في كل مكان: لينكدإن، المواقع، المدونات، المتاجر، القنوات. أي اختلاف إملائي بيكسر الربط.

### ٢. صفحة مركزية واحدة
صفحة على دومينك هي «بطاقة التعريف» الرسمية: سيرة مكتوبة كتعريف واضح + أعمالك + روابط كل حاجة. دي الصفحة اللي كل الأذرع بتشاور عليها، وهي اللي جوجل بيقتبس منها تعريفك.

### ٣. شبكة أذرع مترابطة
كل موقع ومدونة ومتجر وقناة تملكها = ذراع. كل ذراع يربط بالمركز، والأذرع القوية تربط ببعضها. الشبكة دي هي اللي بتخلي جوجل متأكد إن كل ده شخص/براند واحد.

### ٤. بيانات منظمة (Schema)
‏JSON-LD من نوع `Person` في صفحتك المركزية بيقول لجوجل صراحة: الاسم كذا، والشغلانة كذا، وأسّس كذا، ودي كل صفحاته الرسمية (`sameAs`). مش تلميح — تصريح.

## دراسة حالة حقيقية: وحيد الفار

الطريقة دي مش نظرية — اتنفذت بالكامل على صاحبها، والنتيجة قابلة للتحقق بنفسك:

- ابحث في جوجل عن **«waheed elfar»** — هيعرض لك تعريفًا جاهزًا به وبمشاريعه في **Google AI Overview**، بصورته وروابط منصاته.
- الصفحة المركزية الحية: **[orvnza.me/waheed](https://orvnza.me/waheed/)** (ونسخة على [hotgpt.pro/waheed](https://hotgpt.pro/waheed/))
- الأذرع تشمل: منصة HotGPT، ودار نشر ORVNZA Studio، و**[وكالة ORVNZA الإخبارية](https://news.orvnza.me)** بشبكة منافذها، ومتاجر على خمس منصات، ومدونات وقنوات وبوتات — كلها بنفس الاسم ونفس الهوية ومترابطة.
- شرح الطريقة من صاحبها على لينكدإن: [المنشور العربي](https://www.linkedin.com/feed/update/urn:li:activity:7532796727825838080/) · [The English post](https://www.linkedin.com/feed/update/urn:li:activity:7532797012170260480/)

**النتيجة بجملة واحدة:** جوجل بطّل يرتّب «صفحات» وبقى فاهم «كيان» — فبقى يعرض التعريف جاهزًا في أول البحث.

## خطوات التنفيذ

١. وحّد اسمك في كل حساباتك (نفس الإملاء حرفيًا).
٢. ابنِ صفحتك المركزية على دومينك — سيرة كتعريف + أعمال + روابط.
٣. املأ قالب الـPerson Schema وحطّه في الصفحة.
٤. اجمع كل روابطك الرسمية في `sameAs`، وحط رابط الصفحة المركزية في خانة «الموقع» بكل منصة.
٥. اربط كل ذراع (موقع/مدونة/متجر/قناة) بالمركز، والأذرع القوية ببعضها.
٦. سجّل دومينك في Search Console، واطلب الأرشفة، وتابع ظهورك في بحث اسمك.

القائمة الكاملة بترتيبها وبنود التحقق: **[CHECKLIST.md](CHECKLIST.md)**

## محتويات المستودع

| الملف | الوصف |
|---|---|
| [templates/person-schema.json](templates/person-schema.json) | قالب JSON-LD ‏Person قابل للملء — بنفس حقول دراسة الحالة الحقيقية |
| [templates/hub-page.html](templates/hub-page.html) | قالب صفحة مركزية مستقل (كحلي × ذهبي): سيرة · أعمال · روابط · Schema مدمجة |
| [CHECKLIST.md](CHECKLIST.md) | قائمة تنفيذ خطوة بخطوة — عربي / إنجليزي |
| [tools/generate.py](tools/generate.py) | مولّد: من ملف إعدادات واحد يطلع الـSchema والصفحة المركزية جاهزين |

## المولّد — تشغيل سريع

```bash
cd tools
cp config.example.json config.json   # املأ بياناتك
python3 generate.py                  # الناتج في tools/output/
```

بيطلع لك `person-schema.json` جاهز للصق في صفحتك، و`hub-page.html` مملوءة ببياناتك وروابطك والـSchema مدمجة فيها.

---

# 🐙 Octopus Entity SEO — in English

**How to make Google show a ready-made definition of you (or your brand) the moment someone searches your name — with zero ads.**

## The problem

Most people are scattered across the web: an account here, a website there, a blog under a slightly different name. Google cannot connect the pieces, so it treats you as several unrelated ghosts. No single page wins your name's search results, and nobody ever sees "the summary" of who you are.

## The method: the Octopus 🐙

One body at the center, many connected arms around it. Four pillars:

### 1. One unified name
The exact same name, spelled exactly the same way, everywhere: LinkedIn, websites, blogs, stores, channels. Any spelling variation breaks the link.

### 2. One hub page
A single page on your own domain that acts as your official ID card: a bio written as a clear definition + your work + links to everything. Every arm points to it, and it is the page Google quotes your definition from.

### 3. A network of connected arms
Every website, blog, store and channel you own is an arm. Each arm links back to the center, and the strong arms link to each other. This network is what convinces Google that all of it is one single person/brand.

### 4. Structured data (Schema)
A `Person` JSON-LD block on your hub page tells Google explicitly: this is the name, this is the job title, these are the organizations founded, and here is every official page (`sameAs`). Not a hint — a declaration.

## Real case study: Waheed Elfar

This is not theory — the method was fully implemented by its author, and you can verify the result yourself:

- Search Google for **"waheed elfar"** — you will get a ready-made definition of him and his projects in the **Google AI Overview**, with his photo and platform links.
- The live hub page: **[orvnza.me/waheed](https://orvnza.me/waheed/)** (mirror: [hotgpt.pro/waheed](https://hotgpt.pro/waheed/))
- The arms include: the HotGPT AI platform, the ORVNZA Studio publishing house, the **[ORVNZA News Agency](https://news.orvnza.me)** and its outlet network, stores on five platforms, blogs, channels and bots — all under one name, one identity, all interlinked.
- The method explained by its author on LinkedIn: [Arabic post](https://www.linkedin.com/feed/update/urn:li:activity:7532796727825838080/) · [English post](https://www.linkedin.com/feed/update/urn:li:activity:7532797012170260480/)

**The result in one sentence:** Google stopped ranking "pages" and started understanding an "entity" — so the definition now appears ready-made at the top of the search.

## Implementation steps

1. Unify your name across all accounts (exact same spelling).
2. Build your hub page on your own domain — bio as a definition + work + links.
3. Fill the Person Schema template and embed it in the page.
4. Collect every official URL in `sameAs`, and put your hub-page URL in the "website" field of every platform.
5. Link every arm (site/blog/store/channel) back to the center, and strong arms to each other.
6. Verify your domain in Search Console, request indexing, and track your name's results.

The full ordered checklist: **[CHECKLIST.md](CHECKLIST.md)** · Templates: **[person-schema.json](templates/person-schema.json)** · **[hub-page.html](templates/hub-page.html)** · Generator: **[tools/generate.py](tools/generate.py)**

---

## عايزها متنفذة لك جاهزة؟ | Want it done for you?

الطريقة دي مفتوحة وتقدر تنفذها بنفسك من المستودع ده. ولو عايزها متنفذة احترافيًا — صفحة مركزية على دومينك + Schema + توحيد وربط كل منصاتك — دي خدمة بتقدمها **ORVNZA**:

This playbook is open and you can implement it yourself from this repo. If you want it built for you professionally — a hub page on your own domain + schema + unification and interlinking of all your platforms — it is offered as a service by **ORVNZA**:

👉 **[orvnza.me/waheed](https://orvnza.me/waheed/)** — صفحة صاحب الطريقة نفسه، وهي العينة الحية | the author's own page, the live sample
📰 **[news.orvnza.me](https://news.orvnza.me)** — وكالة ORVNZA الإخبارية | ORVNZA News Agency

## License

MIT — see [LICENSE](LICENSE). Copyright © 2026 Waheed Elfar / ORVNZA.
