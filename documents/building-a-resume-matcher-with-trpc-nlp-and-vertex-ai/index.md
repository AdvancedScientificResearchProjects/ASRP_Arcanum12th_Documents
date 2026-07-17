# Building a Resume Matcher with tRPC, NLP, and Vertex AI / Создание сопоставителя резюме с использованием tRPC, NLP и Vertex AI

## EN

I recently built a small resume matcher app in TypeScript that compares PDF resumes to job postings. I wanted a fast way to prototype an API, so I chose tRPC for the backend. tRPC is a TypeScript-first RPC framework that promises “end-to-end typesafe APIs”, meaning I could share types between client and server without writing OpenAPI schemas or GraphQL SDL. In practice that meant I could focus on writing logic instead of boilerplate. Unlike REST or GraphQL, tRPC doesn’t expose a generic schema — it just exposes procedures (essentially functions) on the server that the client can call, sharing input/output types directly.

Why is that useful? In short, I was building an internal tool (an MVP) and I was already using TypeScript on both ends. tRPC’s zero-build-step, type-safe model fit the bill. The official tRPC docs even tout automatic type-safety: if I change a server function’s input or output, TypeScript will warn me on the client before I even send a request. That was a big win for catching bugs early. In contrast, with REST or GraphQL I’d have to manually sync or generate schemas. On the flip side, I knew tRPC ties my API and client code closely together (it’s not a language-agnostic API) — so it’s best for “TypeScript-first” projects like this, not public cross-platform APIs.

### Defining the tRPC Router and Input Validation

With tRPC set up, I wrote a simple router for the main operation: analyzing two uploaded PDF files (a CV and a job description). Using tRPC with Zod-form-data, I could validate file uploads easily. Here’s a simplified version of the router code:

```
export const matchRouter = router({
  analyzePdfs: baseProcedure
    .input(zfd.formData({
      vacancyPdf: zfd.file().refine(file => file.type === "application/pdf", {
        message: "Only PDF files are allowed",
      }),
      cvPdf: zfd.file().refine(file => file.type === "application/pdf", {
        message: "Only PDF files are allowed",
      }),
    }))
    .mutation(async ({ input }) => {
      const [cvText, vacancyText] = await Promise.all([
        PDFService.extractText(input.cvPdf),
        PDFService.extractText(input.vacancyPdf),
      ]);
      const result = await MatcherService.match(cvText, vacancyText);
      return { matchRequestId, ...result };
    }),
});
```

Above, the `analyzePdfs` mutation takes a multipart form with two PDF files. The `zfd.file().refine(...)` calls ensure each file is a PDF. Once the files are validated and uploaded (via a helper `FileService`), I use `PDFService.extractText(...)` to pull out the raw text from each PDF. Then I call `MatcherService.match(cvText, vacancyText)`, which does the actual analysis. Because tRPC knows the input/output types, my frontend gets fully typed results without me writing extra DTOs. This rapid setup and tight type safety saved a lot of time on the MVP.

### Extracting Skills with Basic NLP

Once I had the plain text of the CV and job description, I needed to extract meaningful keywords or skills from them. I kept it simple: I used a combination of *natural* (for tokenization), *compromise* (for part-of-speech like nouns), and a stopword filter. For example, in `MatcherService` I have a helper like this:

```
private static extractSkills(text: string): Set {
  const doc = nlp(text);
  const nouns = doc.nouns().out("array"); // nouns are often skills or keywords
  const capitalizedWords = text.match(/\\b[A-Z][a-zA-Z0-9.-]+\\b/g) || [];
  // also pick up capitalized words (like frameworks or proper nouns)
  return new Set([...nouns, ...capitalizedWords].map(w => w.toLowerCase()));
}
```

In plain terms, this code lowercases the text, runs it through *compromise* NLP to grab nouns, and also regex-matches any capitalized word (which often catches tech names). Merging those and removing duplicates gives me a set of candidate “skills” from each document. This basic keyword extraction isn’t fancy ML — it’s just a heuristic — but it’s fast and served well for highlighting matching skills. (It reminds me of some old-school resume parsers.) No external model needed yet, just some handy libraries and a bit of regex in a shared service class.

### Integrating Vertex AI (Gemini 1.5 Flash) for Matching

For the core matching logic, I decided to call out to Google’s Vertex AI with the new Gemini 1.5 Flash model. This was mostly about getting a structured comparison result (like a score and suggestions) without me implementing complex NLP logic. In MatcherService, after cleaning up the text and extracting skills, I build a prompt and fetch from Vertex. For example:

```
const aiPrompt = `
Analyze the job description and candidate's CV to provide a structured evaluation.

Job Description:
${cleanedJD}

Candidate CV:
${cleanedCV}

Provide a structured analysis in JSON format with fields "score", "strengths", and "suggestions".
`;

const response = await fetch(process.env.AI_API_ENDPOINT!, {
  method: "POST",
  headers: {
    Authorization: process.env.AI_API_TOKEN,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    contents: [
      { role: "user", parts: [{ text: aiPrompt }] }
    ]
  })
});

const data = await response.json();
if (!data?.candidates?.[0]?.content?.parts?.[0]?.text) {
  throw new AIServiceError('Invalid AI response format');
}
const rawResponse = data.candidates[0].content.parts[0].text;
// Then parse rawResponse as JSON for score, strengths, suggestions...
```

Here I’m using fetch to POST to a Vertex AI endpoint (configured in `AI_API_ENDPOINT`), passing a user prompt in the request body. The prompt tells the model to compare the job description and CV and output a JSON with a match score, strengths, etc. I then parse the JSON text out of `data.candidates[0].[content.parts](http://content.parts/)[0].text`. This approach was super helpful – Gemini churned out a result without me writing a ranking algorithm. It feels like treating the model as a black-box comparator. Of course, this means I’m trusting the AI, and sometimes the output needed cleaning or validation. But overall, embedding Gemini in the service let me focus on UI and data flow, not on LLM prompting. (I did have to handle some errors and rate-limiting around the call.)

### Why tRPC Was a Good Fit (and Its Trade-Offs)

Using tRPC definitely sped up development. With no API schemas to write, I could spin up the endpoint in minutes. Full-stack TypeScript means the router code I wrote above is shared code on the client (via a tRPC client generator), so I get compile-time checks. In practice, when I changed the Zod validation or the return shape, my React UI immediately failed to compile until I adjusted the UI types. This “autocompletion” feel is exactly what the tRPC site promises. And because tRPC has essentially zero boilerplate (no controller classes, no code-gen), the code stayed concise.

On the other hand, I’m aware of tRPC’s limits. It ties my frontend directly to this server implementation, so if I ever needed a public REST or mobile client, I’d have to reconsider. I also had to think about caching and rate limits myself (tRPC doesn’t do caching out of the box like GraphQL might). The Directus blog hit the nail on the head: tRPC is great for internal, TypeScript-heavy tools, but it “limits your options” if you need broad compatibility. For this project — essentially an internal demo — those trade-offs were acceptable. I even implemented a simple rate limiter middleware just in case my Vertex AI calls overwhelmed the quota.

### Lessons Learned

Building this project with modern TypeScript APIs was pretty enjoyable. I got end-to-end typing (client knows exactly what { score: number } shape comes back) and no separate client library to maintain. The code feels very “SDK-like”, just calling functions on matchRouter as if it were local code. On the NLP side, I learned that even simple heuristics (nouns + capitalized words) can do a passable job of keyword extraction in a pinch. And finally, integrating Vertex AI reminded me that a lot of the “AI magic” can be outsourced with a well-crafted prompt.

All that said, nothing is a silver bullet. If I had more time, I’d refine error handling around the AI service and maybe add caching of results (since PDF-to-text and AI calls are expensive). And if this app grew beyond a quick demo, I might swap tRPC for a more conventional REST/GraphQL API if I needed a public interface. For now though, tRPC gave me exactly what I needed: a fast MVP with end-to-end typesafety and minimal ceremony.

You can find the full code for this project here: [GitHub Repository](https://github.com/Kapustin2000/wolf-cv-matcher-technical-task-trpc).

**Sources:** I leaned on several resources while exploring this setup. The tRPC website calls out the “move fast, break nothing” end-to-end TS approach, and blog posts compare how tRPC fits among REST/GraphQL, noting its TypeScript-first advantages and constraints.

2. [tRPC Official Site](https://trpc.io/) — *Move Fast and Break Nothing. End-to-end typesafe APIs made easy.* (Shows tRPC’s focus on full-stack TypeScript and type safety).

4. Viljami Kuosmanen, [*Comparing REST, GraphQL & tRPC*](https://dev.to/anttiviljami/comparing-rest-graphql-trpc-12n8) (dev.to, Oct 2023) — Discusses how tRPC exposes RPC-style functions and shares types instead of a generic schema.

6. Bryant Gillespie, [*REST vs. GraphQL vs. tRPC*](https://directus.io/blog/rest-graphql-tprc) (Directus blog, Feb 2025) — Covers tRPC’s strengths (minimal boilerplate, type safety) and trade-offs (TypeScript-only, limited API reach).

## RU

Я недавно создал небольшое приложение для сопоставления резюме на TypeScript, которое сравнивает PDF-резюме с вакансиями. Я хотел быстро прототипировать API, поэтому выбрал tRPC для бэкенда. tRPC — это фреймворк RPC с приоритетом на TypeScript, который обещает «безопасные для типов API от конца до конца», что означает, что я мог делиться типами между клиентом и сервером, не написав схемы OpenAPI или SDL GraphQL. На практике это означало, что я мог сосредоточиться на написании логики, а не на шаблонах. В отличие от REST или GraphQL, tRPC не раскрывает общую схему — он просто раскрывает процедуры (по сути функции) на сервере, которые клиент может вызывать, делясь типами ввода/вывода напрямую.

Почему это полезно? Короче говоря, я создавал внутренний инструмент (MVP), и я уже использовал TypeScript на обоих концах. Модель tRPC с нулевым шагом сборки и безопасностью типов подошла идеально. Официальная документация tRPC даже хвалит автоматическую безопасность типов: если я изменю ввод или вывод функции сервера, TypeScript предупредит меня на клиенте, прежде чем я даже отправлю запрос. Это было большим успехом для раннего выявления ошибок. В отличие от этого, с REST или GraphQL мне пришлось бы вручную синхронизировать или генерировать схемы. С другой стороны, я знал, что tRPC тесно связывает мой API и код клиента (это не язык-независимый API) — поэтому это лучше всего подходит для проектов «TypeScript-first», таких как этот, а не для публичных кросс-платформенных API.

### Определение маршрутизатора tRPC и валидация ввода

С настроенным tRPC я написал простой маршрутизатор для основной операции: анализа двух загруженных PDF-файлов (резюме и описание вакансии). Используя tRPC с Zod-form-data, я мог легко валидировать загрузки файлов. Вот упрощенная версия кода маршрутизатора:

```
экспорт конст matchRouter = маршрутизатор({
  анализироватьPdfs: baseProcedure
.ввод(zfd.formData({
      vacancyPdf: zfd.файл().уточнить(файл => файл.тип === "application/pdf", {
        сообщение: "Разрешены только PDF-файлы",
      }),
      cvPdf: zfd.файл().усовершенствовать(файл => файл.тип === "application/pdf", {
        сообщение: "Разрешены только PDF файлы",
      }),
    }))
.мутация(асинхронный ({ input }) => {
      константа [cvText, vacancyText] = ожидать Обещание.все([
        PDFService.извлечьТекст(input.cvPdf),
        PDFService.извлечьТекст(input.vacancyPdf),
      ]);
      константа результат = ожидать MatcherService.совпадение(cvText, vacancyText);
      возврат { matchRequestId,...результат };
    }),
});
```

Выше, `анализироватьPDF` мутация принимает многокомпонентную форму с двумя PDF-файлами. `zfd.file().refine(...)` вызывает проверку, чтобы каждый файл был PDF. Как только файлы проверены и загружены (через вспомогательный `FileService`), я использую `PDFService.extractText(...)` чтобы извлечь сырой текст из каждого PDF. Затем я вызываю `MatcherService.match(cvText, vacancyText)`, который выполняет фактический анализ. Поскольку tRPC знает типы входных/выходных данных, мой фронтенд получает полностью типизированные результаты без необходимости писать дополнительные DTO. Эта быстрая настройка и строгая типовая безопасность сэкономили много времени на MVP.

### Извлечение навыков с помощью Basic NLP

Как только у меня был простой текст резюме и описания работы, мне нужно было извлечь значимые ключевые слова или навыки из них. Я сделал это просто: я использовал комбинацию *естественный* (для токенизации), *компромисс* (для частей речи, таких как существительные), и фильтр стоп-слов. Например, в `MatcherService` У меня есть помощник вроде этого:

```
приватный статический извлечьНавыки(текст: строка): Множество {
  константа док = нлп(текст);
  константа существительные = док.существительные().выход("массив"); // существительные часто являются навыками или ключевыми словами
  константа заглавныеСлова = текст.совпадение(/\\b[A-Z][a-zA-Z0-9.-]+\\b/g) || [];
  // также захватывать заглавные слова (например, фреймворки или собственные имена)
  возврат новый Установить([...существительные,...заглавныеСлова].карта(с => с.вНижнемРегистре()));
}
```

Проще говоря, этот код переводит текст в нижний регистр, обрабатывает его через *компромисс* NLP для извлечения существительных, а также использует регулярные выражения для поиска любых заглавных слов (что часто захватывает названия технологий). Объединение этих данных и удаление дубликатов дает мне набор кандидатских «навыков» из каждого документа. Этот базовый процесс извлечения ключевых слов не является сложным ML — это просто эвристика — но он быстрый и хорошо подходит для выделения совпадающих навыков. (Это напоминает мне некоторые старые парсеры резюме.) Внешняя модель пока не нужна, только несколько удобных библиотек и немного регулярных выражений в общем классе сервиса.

### Интеграция Vertex AI (Gemini 1.5 Flash) для Сопоставления

Для основной логики сопоставления я решил обратиться к Vertex AI от Google с новой моделью Gemini 1.5 Flash. Это в основном касалось получения структурированного результата сравнения (например, балла и предложений) без необходимости реализовывать сложную логику NLP. В MatcherService, после очистки текста и извлечения навыков, я создаю запрос и получаю данные от Vertex. Например:

```
константа aiPrompt = `
Анализируйте описание работы и резюме кандидата, чтобы предоставить структурированную оценку.

Описание работы:
${cleanedJD}

Резюме кандидата:
${cleanedCV}

Предоставьте структурированный анализ в формате JSON с полями "score", "strengths" и "suggestions".
`;

константа response = ожидать получить(процесс.среда.AI_API_ENDPOINT!, {
  метод: "POST",
  заголовки: {
    Авторизация: процесс.среда.AI_API_TOKEN,
    "Content-Type": "application/json",
  },
  тело: JSON.строка({
    содержимое: [
      { роль: "user", части: [{ текст: aiPrompt }] }
    ]
  })
});

константа данные = ожидать ответ.json();
если (!данные?.кандидаты?.[0]?.содержимое?.части?.[0]?.текст) {
  выбросить новый AIServiceError('Неверный формат ответа AI');
}
конст сыройОтвет = данные.кандидаты[0].содержимое.части[0].текст;
// Затем парсите сыройОтвет как JSON для оценки, сильных сторон, предложений...
```

Здесь я использую fetch для POST-запроса к конечной точке Vertex AI (настроенной в `AI_API_ENDPOINT`), передавая пользовательский запрос в теле запроса. Запрос говорит модели сравнить описание работы и резюме и вывести JSON с оценкой соответствия, сильными сторонами и т.д. Затем я парсирую текст JSON из `данные.кандидаты[0].[content.parts](http://content.parts/)[0].text`. Этот подход был очень полезен – Gemini выдал результат, не заставляя меня писать алгоритм ранжирования. Это похоже на то, что я рассматриваю модель как черный ящик для сравнения. Конечно, это означает, что я доверяю AI, и иногда вывод требовал очистки или проверки. Но в целом, внедрение Gemini в сервис позволило мне сосредоточиться на UI и потоке данных, а не на запросах к LLM. (Мне пришлось обработать некоторые ошибки и ограничения по скорости вокруг вызова.)

### Почему tRPC был хорошим выбором (и его недостатки)

Использование tRPC определенно ускорило разработку. Без необходимости писать схемы API, я мог создать конечную точку за считанные минуты. Полный стек TypeScript означает, что код маршрутизатора, который я написал выше, является общим кодом на клиенте (через генератор клиента tRPC), так что я получаю проверки на этапе компиляции. На практике, когда я изменил валидацию Zod или форму возвращаемого значения, мой интерфейс React сразу же перестал компилироваться, пока я не скорректировал типы интерфейса. Это ощущение «автозаполнения» именно то, что обещает сайт tRPC. И поскольку tRPC по сути не имеет никакого шаблона (нет классов контроллеров, нет генерации кода), код остался лаконичным.

С другой стороны, я осознаю ограничения tRPC. Он напрямую связывает мой фронтенд с этой реализацией сервера, так что если мне когда-либо понадобится публичный REST или мобильный клиент, мне придется пересмотреть это. Мне также пришлось самостоятельно подумать о кэшировании и лимитах скорости (tRPC не делает кэширование из коробки, как это может делать GraphQL). Блог Directus попал в точку: tRPC отлично подходит для внутренних инструментов с большим количеством TypeScript, но он «ограничивает ваши возможности», если вам нужна широкая совместимость. Для этого проекта — по сути, внутреннего демо — эти компромиссы были приемлемыми. Я даже реализовал простое промежуточное ПО для ограничения скорости на случай, если мои вызовы Vertex AI превысят квоту.

### Уроки, извлеченные из опыта

Создание этого проекта с современными API TypeScript было довольно приятно. Я получил полную типизацию (клиент точно знает, какая форма { score: number } возвращается) и не нужно поддерживать отдельную клиентскую библиотеку. Код ощущается очень «похоже на SDK», просто вызывая функции на matchRouter, как если бы это был локальный код. С точки зрения NLP, я узнал, что даже простые эвристики (существительные + заглавные слова) могут неплохо справляться с извлечением ключевых слов в экстренных ситуациях. И наконец, интеграция Vertex AI напомнила мне, что много «магии ИИ» можно аутсорсить с помощью хорошо составленного запроса.

Тем не менее, ничто не является панацеей. Если бы у меня было больше времени, я бы улучшил обработку ошибок вокруг AI-сервиса и, возможно, добавил кэширование результатов (поскольку вызовы PDF-в-текст и AI дорогие). И если это приложение вырастет за пределы быстрого демо, я мог бы заменить tRPC на более традиционный REST/GraphQL API, если мне нужен был бы публичный интерфейс. Но пока что tRPC дал мне именно то, что мне нужно: быстрый MVP с полной безопасностью типов и минимальными формальностями.

Вы можете найти полный код для этого проекта здесь: [GitHub Репозиторий](https://github.com/Kapustin2000/wolf-cv-matcher-technical-task-trpc).

**Источники:** Я опирался на несколько ресурсов, исследуя эту настройку. Сайт tRPC подчеркивает подход «двигайтесь быстро, не ломайте ничего» с полной безопасностью типов, а блоги сравнивают, как tRPC вписывается среди REST/GraphQL, отмечая его преимущества и ограничения, ориентированные на TypeScript.

2. [Официальный сайт tRPC](https://trpc.io/) — *Двигайтесь быстро и не ломайте ничего. Полностью безопасные API с типами стало проще.* (Показывает акцент tRPC на полном стеке TypeScript и безопасности типов).

4. Вильями Куосманен, [*Сравнение REST, GraphQL и tRPC*](https://dev.to/anttiviljami/comparing-rest-graphql-trpc-12n8) (dev.to, октябрь 2023) — Обсуждает, как tRPC открывает функции в стиле RPC и делится типами вместо общей схемы.

6. Брайант Гиллеспи, [*REST против GraphQL против tRPC*](https://directus.io/blog/rest-graphql-tprc) (блог Directus, февраль 2025) — Охватывает сильные стороны tRPC (минимальный шаблон, безопасность типов) и компромиссы (только TypeScript, ограниченный охват API).
