# ✅ قائمة التنفيذ — Implementation Checklist

طريقة الأخطبوط خطوة بخطوة. امشِ بالترتيب، وعلّم على كل خطوة قبل ما تنقل للي بعدها.

The Octopus method, step by step. Go in order and tick each step before moving on.

---

## المرحلة ٠ — الاسم الموحّد | Phase 0 — One unified name

- [ ] اختر صيغة واحدة لاسمك (بالإنجليزية + بلغتك) والتزم بيها حرفيًا في كل مكان
- [ ] غيّر الاسم في كل حساباتك الحالية ليطابق الصيغة دي بالظبط — من غير اختلافات إملائية
- [ ] لو اسمك مستخدم قبل كده بصيغ مختلفة، وحّدها كلها قبل أي خطوة تانية

- [ ] Pick ONE spelling of your name (English + your own language) and use it verbatim everywhere
- [ ] Update every existing account to match that exact spelling — no variations
- [ ] If your name appears in older spellings, unify them all before anything else

## المرحلة ١ — الصفحة المركزية | Phase 1 — The hub page

- [ ] أنشئ صفحة واحدة على دومينك هي «بطاقة التعريف» الرسمية (استخدم `templates/hub-page.html` أو `tools/generate.py`)
- [ ] الصفحة فيها: سيرة مكتوبة كتعريف واضح · أعمالك · روابط كل منصاتك · صورتك
- [ ] اجعل رابطها ثابتًا ونظيفًا (مثل: `yourdomain.com/your-name/`)
- [ ] تأكد إن الصفحة بتفتح من غير تسجيل دخول وبتتحمّل بسرعة

- [ ] Create ONE page on your own domain as your official "ID card" (use `templates/hub-page.html` or `tools/generate.py`)
- [ ] It must contain: a bio written as a clear definition · your work · links to all your platforms · your photo
- [ ] Keep its URL stable and clean (e.g. `yourdomain.com/your-name/`)
- [ ] Make sure it loads publicly, without any login wall, and fast

## المرحلة ٢ — الـSchema | Phase 2 — The Schema

- [ ] املأ `templates/person-schema.json` ببياناتك الحقيقية (أو ولّده بـ `tools/generate.py`)
- [ ] ضع الـJSON-LD كاملًا داخل صفحتك المركزية في وسم `<script type="application/ld+json">`
- [ ] تحقق منه بأداة Google Rich Results Test — لازم يقرأ كيان `Person` من غير أخطاء
- [ ] حدّث الـSchema كل ما تضيف منصة أو عمل جديد

- [ ] Fill `templates/person-schema.json` with your real data (or generate it with `tools/generate.py`)
- [ ] Embed the full JSON-LD in your hub page inside a `<script type="application/ld+json">` tag
- [ ] Validate it with Google's Rich Results Test — it must read as a `Person` entity with no errors
- [ ] Update the schema whenever you add a platform or a new work

## المرحلة ٣ — ‏sameAs في كل مكان | Phase 3 — sameAs everywhere

- [ ] اجمع روابط كل صفحاتك الرسمية: لينكدإن · جيت هاب · موقعك · مدونتك · يوتيوب · إنستجرام · متاجرك · قنواتك
- [ ] حط القائمة كاملة في حقل `sameAs` داخل الـSchema
- [ ] في كل منصة تسمح برابط «الموقع»، حط رابط صفحتك المركزية — مش رابط الصفحة الرئيسية العامة
- [ ] في سيرة كل منصة (Bio)، اذكر اسمك بنفس الصيغة الموحّدة ومهنتك بنفس الصياغة

- [ ] Collect the URLs of ALL your official pages: LinkedIn · GitHub · website · blog · YouTube · Instagram · stores · channels
- [ ] Put the complete list in the `sameAs` field of your schema
- [ ] On every platform that has a "website" field, put your HUB PAGE URL — not a generic homepage
- [ ] In every platform bio, use the same unified name spelling and the same job-title wording

## المرحلة ٤ — خريطة الأذرع | Phase 4 — The arms map

- [ ] ارسم خريطة أذرعك: كل موقع ومدونة ومتجر وقناة تملكها = ذراع
- [ ] كل ذراع لازم يربط بصفحتك المركزية (في «من نحن» أو الفوتر أو صفحة تعريف)
- [ ] الأذرع القوية (الأكثر زيارات) تربط كمان بالأذرع الشقيقة المناسبة — مش روابط عشوائية
- [ ] أي ذراع جديد تنشئه بعد كده: يتربط بالمركز من أول يوم، ويتضاف لـ `sameAs`

- [ ] Draw your arms map: every site, blog, store and channel you own = one arm
- [ ] Every arm must link to your hub page (About section, footer, or a profile page)
- [ ] Strong arms (most traffic) should also link to relevant sibling arms — never random linking
- [ ] Any new arm you launch later: link it to the center from day one, and add it to `sameAs`

## المرحلة ٥ — المتابعة والأرشفة | Phase 5 — Indexing follow-up

- [ ] سجّل دومينك في Google Search Console واطلب أرشفة الصفحة المركزية
- [ ] تابع ظهور الصفحة في نتائج بحث اسمك أسبوعيًا — الأرشفة مسألة أيام لأسابيع مع الدومينات الجديدة
- [ ] جرّب بنفسك: ابحث باسمك في جوجل (وضع تصفح خاص) وشوف التعريف اللي بيظهر بيتطوّر إزاي
- [ ] كل ما تضيف ذراع أو رابط، حدّث: الـSchema + قائمة `sameAs` + روابط الأذرع — الشبكة صيانة مستمرة مش خطوة واحدة

- [ ] Verify your domain in Google Search Console and request indexing of the hub page
- [ ] Track your hub page in your name's search results weekly — indexing takes days to weeks on fresh domains
- [ ] Test it yourself: search your name on Google (private window) and watch the definition evolve
- [ ] Whenever you add an arm or a link, update: the schema + the `sameAs` list + the arms' links — the network is ongoing maintenance, not a one-time step
