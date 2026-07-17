# Docling in Working with Texts, Languages, and Knowledge / Docling в работе с текстами, языками и знаниями

## EN

Hi everyone. In the context of our research project, we were solving the problem of automating academic submission workflows, which led us to discover a platform called **Docling**.

Together, we explore the role of Docling in reshaping how research data can be represented, reused, and reasoned over in both human and machine-readable formats.

As part of the development of a scientific research project “Advanced Scientific Research Projects” (ASRP) aimed at creating a new-generation academic journal named [ASRP.science](https://asrp.science/en), we encountered a number of methodological and technical challenges. One of the key issues was the automation of parsing academic research documents in order to streamline the submission, processing, and archiving of materials provided by researchers. Modern digital publications increasingly require tools that not only accept text submissions but also structure knowledge, annotate content, handle metadata, terminology, and interlinked concepts, and ensure that outputs are machine-readable for downstream use.

During the initial stages of analysis and prototyping, we formulated the following goal:

> Develop or adapt a platform capable of effectively handling linguistically and conceptually annotated texts, compatible with academic publication formats, and supporting export and interoperability with LLM pipelines and knowledge bases.

While exploring available solutions, we came across an open-source project called **Docling**, designed for linguists, researchers, and digital humanists. Although originally built for working with language and text in a linguistic context, Docling turned out to be surprisingly well-aligned with our needs.

**Why Docling Was a Relevant Choice:**

- **Structured data format (JSON):** Docling stores data in a structured, lightweight JSON format, which integrates easily into research pipelines and software development workflows. This made it easy for us to feed Docling outputs into other tools.

- **Graph- and tree-based knowledge representation:** It supports graph and tree representations of knowledge, crucial for semantic parsing and linking concepts. A research paper in Docling isn’t just text; it becomes a network of interrelated nodes (e.g., sections, definitions, examples).

- **Flexible corpora creation:** We can create flexible corpora, including lexical databases or grammatical descriptions, within the same environment. This was useful for building a “language archive” of terms and definitions encountered in our papers.

- **Visualization and extensibility:** Docling offers visualization capabilities (tree views, tables) and is modular/extensible. We could visualize argument structures or sentence parse trees, then extend the platform with custom scripts.

- **Interface with AI systems:** Perhaps most interestingly, Docling can serve as an interface for interaction with AI systems, including LLMs. The structured outputs (in JSON) can be fed into machine learning pipelines or used to improve prompt engineering by providing context in a structured way.

In the following sections, we will explore the architecture of Docling, its core features, example use cases, and the platform’s potential for adaptation within our research infrastructure.

### Docling in Academic Submission Workflows

**🧠 Key Points to Cover:**

- **Automatic structuring of research content:** Docling allows users to break down complex research documents into modular, interlinked nodes (e.g. hypotheses, arguments, citations, definitions) instead of treating a document as one big block of text. For example, in our project pipeline we use Docling’s API to parse an uploaded PDF into a graph of *nodes*. Each node might correspond to a section heading, a paragraph, a bibliography entry, etc., all linked together by the document’s structure. Programmatically, this looks like:

```
from docling.document_converter import DocumentConverter

# Parse a PDF file into a DoclingDocument and iterate over its nodes
converter = DocumentConverter()
docling_doc = converter.convert("sample_article.pdf").document
for node, _ in docling_doc.iterate_items():
    data = node.model_dump()      # convert DocItem to a Python dict
    print(f"{data['label']}: {data['text'][:50]}...")
```

*Code example: Using Docling to convert a PDF into structured nodes.* In this snippet, each `node` is a Docling **DocItem**with a `label` (type of content, e.g. Title, Heading, Paragraph) and `text` content. This kind of automated segmentation means a submitted paper is not just a single blob of text; it’s a hierarchy of interrelated parts. For instance, running the above on a sample article prints something like:

```
Title: Forecasting Social, Geopolitical, and Economic Events Using the 'Banchenko-Technology'
Paragraph: The unconscious can be understood as an entity subject to certain laws and in a dynamic relationship with consciousness...
```

Each line represents a node (with its type and an excerpt of text). Under the hood, Docling has taken the document and broken it into pieces, classifying them (e.g., that first node was recognized as a Title).

- **Text + metadata hybrid:** Each node in Docling can contain text (the content of that segment, such as a paragraph or example sentence) *and* associated metadata. Metadata might include the author, source, tags, time period, related terms, or any custom fields you define. This is ideal for academic articles that need to be parsed, sorted, and indexed. In our pipeline, for instance, we could attach metadata like page numbers or confidence scores to each node. Docling’s data model (built on Pydantic) makes it easy to handle these metadata fields as Python objects. (In code, we simply call `node.model_dump()` to get a JSON-ready dict of all of a node’s fields, including text and any annotations.)

- **Knowledge graph of the paper:** A submitted paper is not just a static PDF — once in Docling, it becomes a mini knowledge graph. Sections, arguments, and concepts are connected and queryable. For example, a *Conclusion*section node might have links to multiple *Result* section nodes that it references. Docling inherently supports linking any node to any other, allowing us to represent relationships like “Figure X illustrates Theory Y” or “Definition A is used in Section B”. The result is that the linear document transforms into a network of information. Reviewers (or algorithms) can trace the logic of an argument through this tree/graph structure, instead of being confined to linear reading. This was a huge plus for us in thinking about machine-assisted peer review.

- **Better peer-review preparation:** Because of the structured, node-based approach, reviewers can traverse the argumentation structure more intuitively. For example, they can quickly isolate the central hypothesis node and see all evidence nodes linked to it, rather than hunting through the text. This tree-like structure supports critical thinking and logic validation by making the paper’s knowledge graph explicit.

- **Interoperability with research platforms:** Docling’s JSON structure can be easily integrated into other tools:

- **Research management tools (like Zotero):** We can export bibliographic metadata or structured references from Docling and import them into citation managers.

- **Semantic indexing engines:** Because each piece of content is a node with metadata, we can feed the collection into a semantic search or indexing system. For instance, one could dump all Docling nodes into an Elasticsearch index, enabling fine-grained search (find all occurrences of a certain concept, or all evidence supporting a given claim).

- **Machine learning pipelines:** Perhaps most significantly, the clean JSON output can feed ML pipelines for automated analysis or review support. We experimented with an AI agent that consumes Docling-structured data to extract insights. For example, given a Docling-parsed document, our AI agent can answer questions like *“What are the author affiliations?”* by traversing the JSON structure. We simply provide the agent with the structured text and ask for what we need. In code, it looked like this:

```
  query = "Extract all metadata from the document and return a single JSON object."
  input_data = {
      "messages": [("user", query)],
      "file_path": "sample_article.pdf"
  }
  # Invoke the LLM agent with the structured document as context
  result_state = agent_executor.ainvoke(input_data)
  final_answer = result_state["messages"][-1].content
  metadata = json.loads(final_answer)
```

- *Code example: Using a LangChain-powered agent to query a Docling document.* In our FastAPI service, we pass the user’s query and the document’s file path into a LangChain agent (`agent_executor`). The agent has been configured with tools that interface with Docling – for example, one tool can get the document’s title, another can get the authors, etc., all by utilizing the Docling-parsed content under the hood. The agent’s final answer (here, `final_answer`) is a JSON string. We then parse it into a Python dict `metadata`. This **metadata JSON** is the result of the LLM analyzing the Docling structure of the document. It might look something like:

```
 {
      "title": "Forecasting Social, Geopolitical, and Economic Events Using the 'Banchenko-Technology'",
      "authors": [
          "Denis Banchenko",
          "Mykhailo Kapustin"
      ],
      "abstract": "This article presents a study on the interdependence between subjective experience gained through lucid dreaming and objectively observable processes dependent on collective consciousness. Relying on theoretical research in the field of consciousness, collective conscious and unconscious, and experimental data, assumptions about the nature of such interrelation have been made. A concept is proposed for discussion on the formation of structures capable of utilizing such phenomena for controlled types of activities such as: making economic-political decisions, managing investments, and shaping social transformations. The article introduces a digital system for managing event forecasts and market trends developed by BlackRock Corporation. Various aspects of the market—overvalued companies, potential risks, the impact of political projects on the financial world, as well as possible areas of future financial crises — are under the purview of the artificial intelligence used within BlackRock.",
      "doi": "10.33425/2690-8077.1119",
      "keywords": [
          "states",
          "predictions",
          "forecasting",
          "event",
          "synchronization"
      ]
  }
```

*Example output:* Here the agent has identified key fields from the document — title, authors, affiliations, abstract, etc. This JSON was generated by the LLM after it utilized Docling to navigate the document’s structure. We could directly feed this structured output into downstream systems: for example, a database of article metadata, or a training corpus for an ML model.

- **Reusable components:** Once a term, concept, or quote is added as a node in Docling, it can be reused across documents or become part of a larger corpus. This is ideal for journals with recurring themes or researchers building a cross-referenced library of concepts. In our use, if multiple papers defined the same technical term, we could merge those into a single lexical node referenced by all occurrences — effectively creating a dynamic glossary.

**🎯 Goal:** Demonstrate how Docling transforms the way we submit and process academic work — from static PDFs to dynamic, structured, and interoperable knowledge objects.

### Docling’s Internal Structure: JSON, Nodes, and Knowledge Graphs

🔍 **Key Points to Cover:**

- **Everything is a Node:** In Docling, both linguistic elements and text segments are stored as nodes in a graph. A word, a sentence, a comment, a lexical entry — all are treated as objects that can be linked. This uniform “node” abstraction means even metadata or annotations can be nodes. For example, an author name could be a node that links to a bibliography entry node or an affiliation node. In a linguistic context, a morpheme or gloss is a node that links to others (like a word node or a meaning node). For a research paper, we treated sections and paragraphs as nodes.

- **JSON-Based Format:** Docling stores all data in clean, human-readable JSON. Each object/node has fields such as an `id` (unique identifier), `type` or `label` (what kind of node it is), the `text` content, and potentially references to other nodes (via IDs in a `links` array). This structure is ideal for versioning, exporting, or feeding into NLP/LLM pipelines, because it’s both human-readable and machine-readable. For instance, a simplified node representation might look like:

```
  {
      "id": "node123",
      "type": "text",
      "label": "Sentence",
      "text": "The quick brown fox jumps over the lazy dog.",
      "links": ["node124", "node125"]
  }
```

> *Example:* The above JSON could represent a sentence node with two links (perhaps linking to nodes 124 and 125 which could be its translation or related notes). In practice, Docling’s JSON might have additional fields (like metadata or provenance info), but the principle is that everything is stored as JSON objects. In our project, we leveraged this by storing entire documents as collections of JSON nodes. Because it’s just JSON, we could easily **serialize** or **deserialize** the data, send it over an API, or store it in Git. In fact, Docling’s Python models use Pydantic, so we often used `model_dump()` and `model_dump_json()` to get JSON serializations of nodes or whole documents. This made integration with other systems trivial.

- **Graph Relationships:** Relationships between nodes can encode various structures:
   1. **Parent-child** (hierarchical structure): e.g., a *paragraph* node might have child nodes for each *sentence*, or a *chapter* node might have children for *sections*. In treebanking or syntactic analysis, parent-child links capture the parse tree.
   2. **Semantic links:** e.g., relations like “related-to”, “supports”, “contradicts”. For a scholarly article, you might link a *Methodology* section node to a *Data* node with a relation “uses data from”. Or link a *Conclusion* node to a *Hypothesis* node with “supports” if the conclusion supports the initial hypothesis.
   3. **Alignment links:** e.g., linking parallel texts or translations. In linguistics, this could link a sentence node in English to its Spanish translation node. In our academic context, we didn’t use this as much, but one could imagine linking an original article node to a node containing an AI-generated summary, for instance.

- **Custom Annotations:** Users can define their own annotation layers as needed. Docling isn’t limited to a fixed schema. Some examples of annotations one might include:
   1. Grammatical tags (for linguistic corpora, e.g., marking noun, verb, tense on nodes representing words)
   2. Glosses or translations of terms
   3. Comments or notes (for peer review or personal notes, attached to any node)
   4. Metadata like source, author, year, confidence scores, etc.

In our use case, we annotated nodes with provenance information — each DocItem carried a reference to the page number of the PDF it came from, via a `prov` field. This way, if our AI agent extracted a quote or a fact, we knew exactly which page of the original PDF it was from (which is important for verification). Because Docling’s data model allowed arbitrary fields, we simply added a `prov: {page_no: X}` field to each node when parsing.

- **Multimodal Content Support:** Though focused on text, Docling supports attachments like audio or images and can link these to transcript nodes. For example, a corpus of oral histories might have audio files linked to text transcripts as nodes. While our project dealt mainly with PDFs and text, this feature is great for digital humanists or linguists working with spoken language data — you can keep the media and the transcription aligned in the graph.

- **Export Capabilities:** You can export data from Docling in multiple formats:
   1. **Complete project JSON:** The entire corpus or project can be dumped as one JSON (or a folder of JSON files), which is perfect for backups or interchanging data with other systems.
   2. **Filtered subsets:** For instance, you might export just the lexicon nodes, or just a particular branch of the tree (subtree export) if you only want a portion of the data.
  3. **CSV:** Tabular export for lexicons or structured data (e.g., you could export a list of all example sentences with their translations in a CSV).
  4. **Static HTML:** Useful for archiving or sharing, Docling can generate a read-only HTML view of your project (for example, a nicely formatted tree or a dictionary).

- **Visualization Options:** Docling includes built-in tree and table views. Trees help linguists see sentence structure or help a researcher visually map the logic of an argument. Tables make it easy to scan lexical entries or grammatical paradigms. We found the tree view especially insightful when mapping the structure of arguments in a paper — seeing a visual tree of how evidence nodes branched from hypothesis nodes, for example, helped in both human understanding and designing AI prompts.

[Image](images/a4x6sxvw30wd-hg0tp2-a/metadata.yaml)

*Docling Pipeline from docling paper*

🧠 **Goal:** Emphasize that Docling isn’t just a storage system — it’s a modular, machine-readable representation of structured thought, designed for downstream applications in AI, linguistics, and academic publishing. The data model’s transparency (JSON and nodes) means it’s both **human-readable** for collaboration and **machine-readable** for computation.

### Use Case: Docling in Action

🧪 **Example Scenario: Research Paper on “Digital Inequality”**

Imagine a researcher working on a study titled *“Digital Inequality in Rural Education Systems.”* Rather than submitting it as a static PDF, the researcher imports the document into Docling to structure it as a dynamic knowledge object. Here’s how that might play out:

**🧩 Step-by-Step Breakdown:**

- **Import and Segmentation:** The original text is ingested into Docling and segmented into its logical parts — say, introduction, hypotheses, methodology, findings, conclusion, etc. Each paragraph (or even each sentence, depending on granularity) becomes a node in the Docling environment. For instance, the introduction might be a parent node that contains child nodes for each paragraph.

- **Semantic Tagging and Annotation:** Key terms like *“digital divide,” “infrastructure,” “policy intervention,”* and *“socioeconomic status”* are identified and tagged. In Docling, you might create nodes for each of these concepts and then link every mention of them throughout the document. These terms become clickable threads running through the study. So if *“digital divide”* is mentioned in both the introduction and the findings, both instances link back to the same concept node *Digital Divide* in the knowledge graph, forming semantic connections across the paper.

- **Argument Mapping:** The central hypothesis — *“Access to digital infrastructure strongly correlates with academic performance in rural regions”* — is represented as a central node (perhaps of type *Hypothesis*). Supporting evidence nodes (data tables, citations of prior studies, survey results) are added as child nodes underneath, visually connected in a reasoning tree. In a Docling tree view, you would literally see the hypothesis at the center with branches to each piece of evidence supporting it. If there are counter-arguments or conflicting data, those could be nodes as well, linked with a relationship like *contradicts* or *challenges*.

- **Peer Collaboration:** Docling’s collaborative features let a co-author or reviewer join in. A co-author might add comments to a specific argument chain, e.g. suggesting an alternative interpretation of the survey results node. Another researcher could even link this study’s corpus to a separate Docling corpus on urban digital policy, drawing connections between ideas across projects (for example, linking the concept node *Digital Infrastructure* in this rural study to a similar node in the urban study). This cross-project linking can enrich both projects’ context.

- **Export and Integration:** Once the paper is structured, it can be exported for various uses. The entire graph of the paper can be **exported as a JSON file** for use in an LLM training pipeline or other AI analysis. (In our case, we actually did this for a test: after structuring a paper, we exported the metadata and content to a JSON and fed it to a language model to see if it could generate a summary. The structured JSON input made the summaries more accurate because the model could see the labeled sections and relationships, not just raw text.) A simplified HTML view of the paper’s graph can also be generated for a public repository or website, allowing readers to interact with the content without using Docling directly. Key metadata (like the fields shown in the earlier JSON example: title, authors, keywords, etc.) can be extracted and fed into indexing engines, so that the article is findable in a digital library with all its details.

- **Outcome:** The study is no longer a flat document. It’s now:
   1. **Searchable:** Because every piece of information is a node with explicit content and metadata, you can query the corpus (e.g., find all evidence nodes that support a certain type of claim, or search within conclusions across a corpus of papers).
   2. **Interactive:** Readers or reviewers can click through the graph of nodes. One can jump from reading a sentence to seeing related data or definitions instantly.
   3. **Modular:** Pieces of this paper can be detached or remixed. For example, the literature review section (as a subtree of nodes) could be reused or compared with the literature review of another paper on a similar topic.
   4. **Integrated with a broader ecosystem of knowledge:** Since the content is structured and linked, it can connect to external corpora or knowledge bases. Our imagined *Digital Inequality* corpus could link to data sets, to policy documents, or to educational resources, making the paper a living part of a knowledge network rather than an isolated PDF on someone’s hard drive.

🎯 **Goal:** Illustrate how Docling transforms a traditional academic article into a living, connected artifact — one that supports richer interpretation, reuse, collaboration, and AI-driven exploration.

### Connection to LLMs and AI

Docling’s structured approach to text makes it particularly powerful in the age of AI and large language models:

- **Structured corpora for training and analysis:** Large Language Models (LLMs) learn better from structured, annotated corpora. Docling can provide a trove of well-structured text: for example, a treebank of sentences for a low-resource language, or a graph of arguments and evidence from academic papers. Instead of feeding an LLM raw text, we could feed it JSON from Docling that explicitly labels sections, relationships, and metadata. This could improve fine-tuning processes or prompt engineering, as the model can be guided by the structure (e.g., “use the Conclusion nodes of papers as training data for summarization”). The clear delineation of pieces (titles, abstracts, etc.) means we can easily assemble training sets of just those pieces.

- **Docling as a reasoning interface for LLMs:** One intriguing idea is to use Docling in combination with an LLM to perform logical reasoning or question-answering. Since Docling provides a knowledge graph of a document (or multiple documents), an LLM can navigate that graph via tools. In our project’s prototype, we set up an LLM-based agent with tools that knew how to fetch parts of the Docling graph (like “get\_title”, “get\_authors”, or even “find\_node containing X”). The agent didn’t have to read the entire text blindly; it could ask for specific pieces via those tools. This MRKL (Mindstorm Reasoning Knowledge Language) approach allowed the LLM to, for example, first retrieve the abstract node, then look for all nodes labeled as *Conclusion*, and then form an answer. Docling essentially acted as the **database** and **interface** through which the LLM reasoned about the content. The result was more accurate and traceable, because we knew which nodes the AI consulted for an answer.

- **Integration pipelines (JSON export to LLM input):** We’ve shown an example of exporting a Docling project to JSON and using it as an input for an LLM. It’s worth noting that this integration doesn’t have to be custom — one could imagine a future where Docling has a direct plugin to feed data to an LLM or where an LLM tool is built into Docling for querying the corpus. In our use, we manually orchestrated it with Python code and LangChain, but the principle is general: \*Docling provides structured knowledge; LLMs provide reasoning and language generation.\*Together they can form an AI that is grounded in a curated knowledge base.

In summary, Docling’s compatibility with AI workflows comes from its **structured, open format**. JSON outputs and an object model mean you can easily write a script to take all nodes of type “Example Sentence” and send them to a translation model, or use an LLM to fill in missing links in the graph (imagine an AI that suggests new connections between nodes or auto-populates metadata based on content). This symbiosis of Docling and LLMs holds a lot of promise for both academic research and advanced NLP applications.

### Expansion and Publishing

Finally, let’s consider how Docling scales up to collaborative projects, other tools, and educational settings beyond just individual research use.

### Collaboration Features

- **Multi-user editing:** Docling’s structure makes it easy for multiple researchers to work on the same corpus simultaneously. Because each piece of data is discrete (as nodes), collaborators can add or edit different parts of the project without stepping on each other’s toes. For instance, one person can be annotating examples in the corpus while another is writing commentary nodes elsewhere. (On a technical note, since everything is JSON, using version control like Git allows merging changes from different contributors relatively easily.)

- **Version control:** Because data is stored as text-based JSON files, changes can be tracked using Git or similar systems. Every edit to a node shows up as a diff. In our experience, we put our Docling project under Git, and we could see line-by-line what changed in the JSON after each editing session. This transparency is fantastic for academic teams who need to maintain a clear history of how data (or analyses) evolve over time.

- **Peer-review mode:** Imagine a mode where a reviewer or editor can leave structured comments directly linked to specific nodes (rather than margin notes on a PDF). Docling can support this by treating reviewer comments as nodes linked to the sections or sentences they pertain to. This way, a peer review becomes part of the knowledge graph — the comment is anchored to the exact point of critique, and the author can address it, even track its resolution through versions.

### Integration with Other Tools

- **Zotero:** Citation managers like Zotero could integrate with Docling. For example, you could export all references from a Docling project (since they might be nodes of type *Reference*) to a format Zotero understands, or vice versa, import from Zotero to Docling. This helps keep your Docling corpus and your bibliography manager in sync.

- **ELAN and FLEx:** Many linguists use tools like ELAN (for annotating audio/video transcripts) and FLEx (FieldWorks Language Explorer for building dictionaries and grammars). Docling can serve as a unifying platform by importing data from these tools. If you have an ELAN transcript of an interview, you could import it into Docling’s graph structure to link parts of the transcript to linguistic notes or translations. FLEx lexicons could be imported as Docling lexicon nodes. Conversely, Docling’s data could be exported to these formats if needed for analysis in those tools.

- **Obsidian & Notion:** Personal knowledge management systems like Obsidian or Notion thrive on linking notes — something Docling does inherently. With Docling’s lightweight JSON exports or possible API endpoints, you could sync data to an Obsidian vault or a Notion database. For example, each Docling node could become a note in Obsidian (with backlinks corresponding to Docling links). This would bridge academic research data and personal notes, allowing researchers to move seamlessly between a Docling corpus and their broader note-taking system.

### Educational Potential

- **Interactive assignments:** Docling can be used in the classroom. Instead of giving students a static text, a teacher could give them a Docling corpus of an article or a short story. Students could be asked to explore it non-linearly — for instance, follow the argument nodes and identify where the argument might have weaknesses, or find all definitions of key terms via the graph. This trains a more critical, exploratory reading habit.

- **Custom teaching corpora:** In language learning or linguistics education, an instructor can build a tailored corpus (a set of sentences, a mini-dictionary, etc.) in Docling for the class. Students can then use Docling to see the structure of sentences (treebanks), check glosses of words, hear audio linked to text, etc. It becomes a hands-on learning platform.

- **Case studies:** An academic article ingested into Docling can become an interactive learning module. For example, a history paper in Docling might allow students to click on a date and see a timeline, or click on a reference and see the full source. Each section of the paper could link to background information nodes, dataset nodes, or multimedia. Essentially, Docling can turn a linear text into a multimedia knowledge experience, which is great for teaching complex material.

🧠 **Goal:** Show that Docling is not just a technical parsing tool, but also a collaboration platform, an educational resource, and an archival framework for future-oriented research workflows. Its uses extend from solo researchers structuring their notes, to teams building shared knowledge graphs, to teachers creating interactive content for students.

### Conclusion: Why Docling Matters

**✅ What We Especially Liked**

- *Modular structure and JSON backbone:* The platform’s reliance on simple JSON and discrete nodes makes it incredibly flexible and interoperable. We were able to integrate Docling into our existing workflows with minimal friction, and we know we can always export our data and use it elsewhere if needed. Machine-readability by default is a huge plus in an era of data-driven research.

- *Graph-based interface:* Navigating complex research relationships and syntactic structures is intuitive with Docling’s graph view. It’s like having a mind-map of your document. This visual and structural approach is a refreshing change from the typical linear doc editor and unveils connections you might otherwise miss.

- *Open-source and lightweight:* Docling is open-source and not a massive enterprise system, which means it’s easy to adopt, fork, or extend. We appreciate not being locked into a vendor and being able to contribute or customize the platform to fit our needs (for example, we wrote custom scripts on top of Docling’s data model, which was feasible because the code and data format are accessible).

- *Multidisciplinary scope:* Docling appeals to linguists, AI researchers, digital humanists, and educators alike. Whether you’re documenting an endangered language, parsing legal documents, or teaching a literature class, the core idea of node-based, annotated text is universally useful. It’s rare to find a tool that can cater to such different audiences without feeling too narrow or too generic — Docling strikes a good balance.

**🛠️ What Could Be Improved**

- *Documentation:* While the platform is conceptually elegant, its onboarding could benefit from more tutorials, templates, and real-world examples. We had to read through some code and community examples to fully grasp the best practices. For wider adoption, a gentle introduction (maybe a “Docling for Dummies” guide or more sample projects) would be valuable.

- *User Interface (UI):* The current UI, though functional, may feel a bit bare-bones or technical for less tech-savvy users. A more polished, user-friendly interface (without losing the advanced features) could broaden Docling’s adoption. For instance, more drag-and-drop actions, or a guided mode for newbies, would help non-programmers embrace the tool.

- *Localization and accessibility:* Better internationalization (i18n) support would make Docling more inclusive for non-English or multi-lingual research communities. Also, ensuring the interface meets accessibility standards (for users with disabilities) could improve its utility in educational settings.

**🤔 Why We Chose Docling:** In the context of building a research publication platform, we needed a tool that could *structure* scientific thought, not just store it. Docling stood out as a rare blend of linguistic depth, technical openness, and adaptability to modern AI workflows. Its potential as a reasoning interface, not just a text editor, aligned closely with our goal of developing next-generation academic tools that treat knowledge as dynamic and connected.

**🔭 What’s Next:** Going forward, we plan to do a pilot implementation in our journal’s submission pipeline, using Docling to parse and enrich selected articles. This means authors might submit a paper and get back a Docling representation alongside the usual PDF, which could then be used in peer review or in generating enhanced publication formats. We’re also building a custom JSON-to-LLM pipeline: essentially, using Docling’s export to feed an LLM that helps with semantic analysis (like automated highlights or consistency checks in a paper). Additionally, we are exploring developing teaching modules based on Docling for training students in argument mapping and linguistic analysis — imagine a classroom where students collaboratively annotate a text in Docling and then query it with an AI assistant.

**🎯 Final Thought:** Docling isn’t just another digital tool — it’s a philosophical shift in how we think about text, structure, and meaning. In a world increasingly driven by large language models and automated workflows, platforms like Docling help us preserve intention, logic, and nuance in our documents — one node at a time.

## RU

Привет всем. В контексте нашего исследовательского проекта мы решали проблему автоматизации рабочих процессов академической подачи, что привело нас к открытию платформы под названием **Docling**.

Вместе мы исследуем роль Docling в переосмыслении того, как исследовательские данные могут быть представлены, повторно использованы и обрабатываемы как в читаемых человеком, так и в машинно-читаемых форматах.

В рамках разработки научно-исследовательского проекта «Передовые научные исследовательские проекты» (ASRP), направленного на создание академического журнала нового поколения под названием [ASRP.science](https://asrp.science/en), мы столкнулись с рядом методологических и технических проблем. Одной из ключевых задач была автоматизация разбора академических исследовательских документов для упрощения подачи, обработки и архивирования материалов, предоставляемых исследователями. Современные цифровые публикации все чаще требуют инструментов, которые не только принимают текстовые материалы, но и структурируют знания, аннотируют содержание, обрабатывают метаданные, терминологию и взаимосвязанные концепции, а также обеспечивают, чтобы выходные данные были машинно-читаемыми для последующего использования.

На начальных этапах анализа и прототипирования мы сформулировали следующую цель:

> Разработать или адаптировать платформу, способную эффективно обрабатывать лингвистически и концептуально аннотированные тексты, совместимые с форматами академических публикаций и поддерживающую экспорт и совместимость с LLM-пайплайнами и базами знаний.

Изучая доступные решения, мы наткнулись на проект с открытым исходным кодом под названием **Docling**, предназначенный для лингвистов, исследователей и цифровых гуманитариев. Хотя изначально он был создан для работы с языком и текстом в лингвистическом контексте, Docling оказался удивительно хорошо соответствующим нашим потребностям.

**Почему Docling был актуальным выбором:**

- **Структурированный формат данных (JSON):** Docling хранит данные в структурированном, легковесном формате JSON, который легко интегрируется в исследовательские пайплайны и рабочие процессы разработки программного обеспечения. Это упростило нам задачу передачи выходных данных Docling в другие инструменты.

- **Представление знаний на основе графов и деревьев:** Он поддерживает графовые и древовидные представления знаний, что имеет решающее значение для семантического разбора и связывания концепций. Научная статья в Docling — это не просто текст; она становится сетью взаимосвязанных узлов (например, разделов, определений, примеров).

- **Гибкое создание корпусов:** Мы можем создавать гибкие корпуса, включая лексические базы данных или грамматические описания, в одной и той же среде. Это было полезно для создания «языкового архива» терминов и определений, встреченных в наших статьях.

- **Визуализация и расширяемость:** Docling предлагает возможности визуализации (деревья, таблицы) и является модульным/расширяемым. Мы могли визуализировать структуры аргументов или деревья разбора предложений, а затем расширить платформу с помощью пользовательских скриптов.

- **Интерфейс с ИИ-системами:** Возможно, наиболее интересно, что Docling может служить интерфейсом для взаимодействия с ИИ-системами, включая LLM. Структурированные выходные данные (в JSON) могут быть переданы в пайплайны машинного обучения или использованы для улучшения проектирования запросов, предоставляя контекст в структурированном виде.

В следующих разделах мы исследуем архитектуру Docling, его основные функции, примеры использования и потенциал платформы для адаптации в нашей исследовательской инфраструктуре.

### Docling в рабочих процессах академической подачи

**🧠 Ключевые моменты для обсуждения:**

- **Автоматическая структура исследования контента:** Docling позволяет пользователям разбивать сложные исследовательские документы на модульные, взаимосвязанные узлы (например, гипотезы, аргументы, цитаты, определения), вместо того чтобы рассматривать документ как один большой блок текста. Например, в нашем проекте мы используем API Docling для разбора загруженного PDF в граф *узлов*. Каждый узел может соответствовать заголовку раздела, абзацу, записи в библиографии и т. д., все связанные между собой структурой документа. Программно это выглядит так:

```
из docling.document_converter импортировать DocumentConverter

# Разобрать PDF файл в DoclingDocument и пройтись по его узлам
конвертер = DocumentConverter()
docling_doc = конвертер.convert("sample_article.pdf").document
для узел, _ в docling_doc.iterate_items():
    данные = узел.model_dump()      # преобразовать DocItem в словарь Python
    печать(f"{data['label']}: {data['text'][:50]}...")
```

*Пример кода: Использование Docling для преобразования PDF в структурированные узлы.* В этом фрагменте каждый `узел` является Docling **DocItem** с `меткой` (тип контента, например, Заголовок, Заголовок, Параграф) и `текстом` содержимого. Этот вид автоматической сегментации означает, что представленная работа не является просто единым куском текста; это иерархия взаимосвязанных частей. Например, выполнение вышеуказанного на образце статьи выводит что-то вроде:

```
Заголовок: Прогнозирование социальных, геополитических, и экономических событий с использованием 'Банченко-Технологии' Параграф:
Бессознательное можно понять как субъект определенных законов и в динамических отношениях.      с сознанием...
```

Каждая строка представляет собой узел (с его типом и отрывком текста). Внутри Docling документ был разбит на части и классифицирован (например, этот первый узел был распознан как Заголовок).

- **Текст + метаданные гибрид:** Каждый узел в Docling может содержать текст (содержимое этого сегмента, такое как абзац или пример предложения) *и* сопутствующие метаданные. Метаданные могут включать автора, источник, теги, временной период, связанные термины или любые пользовательские поля, которые вы определяете. Это идеально подходит для академических статей, которые необходимо анализировать, сортировать и индексировать. В нашем конвейере, например, мы могли бы прикрепить метаданные, такие как номера страниц или оценки уверенности, к каждому узлу. Модель данных Docling (основанная на Pydantic) упрощает работу с этими полями метаданных как с объектами Python. (В коде мы просто вызываем `node.model_dump()` чтобы получить словарь, готовый к JSON, со всеми полями узла, включая текст и любые аннотации.)

- **Граф знаний статьи:** Поданная статья — это не просто статический PDF — как только она попадает в Docling, она становится мини-графом знаний. Разделы, аргументы и концепции связаны и могут быть запрошены. Например, узел раздела *Заключение* может иметь ссылки на несколько узлов раздела *Результат* которые он ссылается. Docling по своей сути поддерживает связывание любого узла с любым другим, позволяя нам представлять отношения, такие как “Рисунок X иллюстрирует Теорию Y” или “Определение A используется в Разделе B”. В результате линейный документ преобразуется в сеть информации. Рецензенты (или алгоритмы) могут проследить логику аргумента через эту структуру дерева/графа, вместо того чтобы быть ограниченными линейным чтением. Это было огромным плюсом для нас в размышлениях о машинно-ассистируемом рецензировании.

- **Лучшее подготовка к рецензированию:** Из-за структурированного, узлового подхода рецензенты могут более интуитивно перемещаться по структуре аргументации. Например, они могут быстро изолировать узел центральной гипотезы и увидеть все узлы доказательств, связанные с ним, вместо того чтобы искать по тексту. Эта древовидная структура поддерживает критическое мышление и валидацию логики, делая граф знаний статьи явным.

- **Совместимость с исследовательскими платформами:** Структура JSON Docling может быть легко интегрирована в другие инструменты:

- **Инструменты управления исследованиями (такие как Zotero):** Мы можем экспортировать библиографические метаданные или структурированные ссылки из Docling и импортировать их в менеджеры цитирования.

- **Семантические индексационные системы:** Поскольку каждый элемент контента является узлом с метаданными, мы можем передать коллекцию в семантическую поисковую или индексационную систему. Например, можно сбросить все узлы Docling в индекс Elasticsearch, что позволяет проводить детализированный поиск (найти все вхождения определенной концепции или все доказательства, поддерживающие данное утверждение).

- **Пайплайны машинного обучения:** Возможно, самое значительное, что чистый вывод JSON может быть использован в ML-пайплайнах для автоматизированного анализа или поддержки рецензирования. Мы экспериментировали с ИИ-агентом, который использует данные, структурированные Docling, для извлечения инсайтов. Например, имея документ, обработанный Docling, наш ИИ-агент может отвечать на вопросы, такие как *“Каковы аффилиации авторов?”* путем обхода структуры JSON. Мы просто предоставляем агенту структурированный текст и спрашиваем, что нам нужно. В коде это выглядело так:

```
  query = "Извлечь все метаданные из документа и вернуть один объект JSON."
  input_data = {
      "messages": [("user", query)],
      "file_path": "sample_article.pdf"
  }
  # Вызовите агента LLM с структурированным документом в качестве контекста
  result_state = agent_executor.ainvoke(input_data)
  final_answer = result_state["messages"][-1].content
  metadata = json.loads(final_answer)
```

- *Пример кода: Использование агента на базе LangChain для запроса документа Docling.* В нашем сервисе FastAPI мы передаем запрос пользователя и путь к файлу документа в агент LangChain (`agent_executor`). Агент был настроен с инструментами, которые взаимодействуют с Docling – например, один инструмент может получить заголовок документа, другой может получить авторов и т. д., все это с использованием контента, разобранного Docling. Окончательный ответ агента (здесь, `final_answer`) – это строка JSON. Затем мы разбираем ее в словарь Python `metadata`. Это **метаданные JSON** является результатом анализа LLM структуры Docling документа. Это может выглядеть примерно так:

```
 {
      "название": "Прогнозирование социальных, геополитических и экономических событий с использованием 'Технологии Банченко'",
      "авторы": [
          "Денис Банченко",
          "Михаил Капустин"
      ],
      "аннотация": "В этой статье представлено исследование взаимозависимости между субъективным опытом, полученным через осознанные сны, и объективно наблюдаемыми процессами, зависящими от коллективного сознания. Основываясь на теоретических исследованиях в области сознания, коллективного сознательного и бессознательного, а также экспериментальных данных, были сделаны предположения о природе такой взаимосвязи. Предлагается концепция для обсуждения формирования структур, способных использовать такие явления для контролируемых видов деятельности, таких как: принятие экономико-политических решений, управление инвестициями и формирование социальных трансформаций. В статье представлена цифровая система для управления прогнозами событий и рыночными тенденциями, разработанная корпорацией BlackRock. Различные аспекты рынка — переоцененные компании, потенциальные риски, влияние политических проектов на финансовый мир, а также возможные области будущих финансовых кризисов — находятся в ведении искусственного интеллекта, используемого в BlackRock.",
      "doi": "10.33425/2690-8077.1119",
      "ключевые слова": [
          "государства",
          "прогнозы",
          "прогнозирование",
          "событие",
          "синхронизация"
      ]
  }
```

*Пример вывода:* Здесь агент определил ключевые поля из документа — название, авторы, аффилиации, аннотация и т. д. Этот JSON был сгенерирован LLM после того, как он использовал Docling для навигации по структуре документа. Мы могли бы напрямую передать этот структурированный вывод в последующие системы: например, в базу данных метаданных статей или в обучающий корпус для модели ML.

- **Повторно используемые компоненты:** Как только термин, концепция или цитата добавлены в качестве узла в Docling, их можно повторно использовать в разных документах или сделать частью более крупного корпуса. Это идеально подходит для журналов с повторяющимися темами или исследователей, создающих перекрестную библиотеку концепций. В нашем случае, если несколько статей определяли один и тот же технический термин, мы могли бы объединить их в один лексический узел, на который ссылаются все вхождения — фактически создавая динамический глоссарий.

**🎯 Цель:** Демонстрация того, как Docling трансформирует способ подачи и обработки академической работы — от статических PDF-файлов к динамическим, структурированным и совместимым объектам знаний.

### Внутренняя структура Docling: JSON, узлы и графы знаний

🔍 **Ключевые моменты для освещения:**

- **Все это узел:** В Docling как лингвистические элементы, так и текстовые сегменты хранятся в виде узлов в графе. Слово, предложение, комментарий, лексическая запись — все рассматривается как объекты, которые могут быть связаны. Эта единая абстракция "узла" означает, что даже метаданные или аннотации могут быть узлами. Например, имя автора может быть узлом, который ссылается на узел библиографической записи или узел аффиляции. В лингвистическом контексте морфема или глосса — это узел, который связывается с другими (например, узлом слова или узлом значения). Для научной статьи мы рассматривали разделы и абзацы как узлы.

- **Формат на основе JSON:** Docling хранит все данные в чистом, читаемом человеком формате JSON. Каждый объект/узел имеет поля, такие как `id` (уникальный идентификатор), `type` или `label` (какой это узел), `text` содержимое и потенциально ссылки на другие узлы (через идентификаторы в массиве `links. Эта структура идеальна для версионирования, экспорта или подачи в NLP/LLM пайплайны, потому что она читаема как человеком, так и машиной. Например, упрощенное представление узла может выглядеть так:` "id"

```
  {
      "узел123": "type",
      "text": "label",
      "Предложение": "text",
      "Быстрая коричневая лисица прыгает через ленивую собаку.": "links",
      "узел124": ["узел125". ,  ]
  }
```

> *Пример:* Вышеуказанный JSON может представлять узел предложения с двумя ссылками (возможно, ссылающимися на узлы 124 и 125, которые могут быть его переводом или связанными заметками). На практике JSON Docling может иметь дополнительные поля (например, метаданные или информацию о происхождении), но принцип заключается в том, что все хранится в виде объектов JSON. В нашем проекте мы использовали это, храня целые документы в виде коллекций узлов JSON. Поскольку это просто JSON, мы могли легко **сериализовать** или **десериализовать** данные, отправить их через API или сохранить в Git. На самом деле модели Python Docling используют Pydantic, поэтому мы часто использовали `model_dump()` и `model_dump_json()` для получения JSON-сериализаций узлов или целых документов. Это сделало интеграцию с другими системами тривиальной.

- **Графовые отношения:** Отношения между узлами могут кодировать различные структуры:
   1. **Родитель-ребенок** (иерархическая структура): например, узел *абзаца* может иметь дочерние узлы для каждого *предложения*, или узел *главы* может иметь детей для *разделов*. В деревопостроении или синтаксическом анализе связи родитель-ребенок захватывают дерево разбора.
   2. **Семантические связи:** например, отношения такие как “связано с”, “поддерживает”, “противоречит”. Для научной статьи вы можете связать узел *Методология* секции с узлом *Данные* с отношением “использует данные из”. Или свяжите узел *Заключение* с узлом *Гипотеза* с “поддерживает”, если заключение поддерживает первоначальную гипотезу.
   3. **Ссылки на выравнивание:** например, связывание параллельных текстов или переводов. В лингвистике это может связывать узел предложения на английском с его испанским узлом перевода. В нашем академическом контексте мы не использовали это так часто, но можно представить, что связывается узел оригинальной статьи с узлом, содержащим сгенерированное ИИ резюме, например.

- **Пользовательские аннотации:** Пользователи могут определять свои собственные слои аннотаций по мере необходимости. Docling не ограничен фиксированной схемой. Некоторые примеры аннотаций, которые можно включить:
   1. Грамматические теги (для лингвистических корпусов, например, маркировка существительного, глагола, времени на узлах, представляющих слова)
   2. Глоссы или переводы терминов
   3. Комментарии или заметки (для рецензирования или личных заметок, прикрепленных к любому узлу)
   4. Метаданные, такие как источник, автор, год, оценки уверенности и т. д.

В нашем случае использования мы аннотировали узлы информацией о происхождении — каждый DocItem содержал ссылку на номер страницы PDF, из которого он был получен, через `prov` поле. Таким образом, если наш ИИ-агент извлек цитату или факт, мы точно знали, с какой страницы оригинального PDF это было (что важно для проверки). Поскольку модель данных Docling позволяла произвольные поля, мы просто добавили `prov: {page_no: X}` поле к каждому узлу при разборе.

- **Поддержка мультимодального контента:** Хотя сосредоточен на тексте, Docling поддерживает вложения, такие как аудио или изображения, и может связывать их с узлами транскрипции. Например, корпус устных историй может иметь аудиофайлы, связанные с текстовыми транскрипциями в качестве узлов. Хотя наш проект в основном работал с PDF и текстом, эта функция отлична для цифровых гуманитариев или лингвистов, работающих с данными разговорной речи — вы можете сохранить медиа и транскрипцию в согласованности в графе.

- **Экспортные возможности:** Вы можете экспортировать данные из Docling в нескольких форматах:
   1. **Полный проект JSON:** Весь корпус или проект можно выгрузить в одном JSON (или в папке JSON-файлов), что идеально подходит для резервного копирования или обмена данными с другими системами.
   2. **Отфильтрованные подмножества:** Например, вы можете экспортировать только узлы лексикона или только определённую ветвь дерева (экспорт поддерева), если хотите получить лишь часть данных.
  3. **CSV:** Табличный экспорт для лексиконов или структурированных данных (например, вы можете экспортировать список всех примеров предложений с их переводами в CSV).
  4. **Статический HTML:** Полезно для архивирования или обмена, Docling может создать только для чтения HTML-вид вашего проекта (например, красиво оформленное дерево или словарь).

- **Варианты визуализации:** Docling включает встроенные представления дерева и таблицы. Деревья помогают лингвистам видеть структуру предложений или помогают исследователю визуально сопоставить логику аргумента. Таблицы упрощают просмотр лексических записей или грамматических парадигм. Мы нашли представление дерева особенно полезным при сопоставлении структуры аргументов в статье — видеть визуальное дерево того, как узлы доказательства ответвлялись от узлов гипотезы, например, помогло как в понимании человеком, так и в разработке AI-подсказок.

[Image](images/a4x6sxvw30wd-hg0tp2-a/metadata.yaml)

*Docling Pipeline из docling paper*

🧠 **Цель:** Подчеркнуть, что Docling не просто система хранения — это модульное, читаемое машиной представление структурированного мышления, предназначенное для последующих приложений в AI, лингвистике и академической публикации. Прозрачность модели данных (JSON и узлы) означает, что она как **читаема человеком** для сотрудничества, так и **читаема машиной** для вычислений.

### Случай использования: Docling в действии

🧪 **Пример сценария: Исследовательская работа о "Цифровом неравенстве"**

Представьте себе исследователя, работающего над исследованием под названием *“Цифровое неравенство в системах образования в сельской местности.”* Вместо того чтобы отправить его в виде статического PDF-файла, исследователь импортирует документ в Docling, чтобы структурировать его как динамический объект знаний. Вот как это может выглядеть:

**🧩 Пошаговый разбор:**

- **Импорт и сегментация:** Исходный текст загружается в Docling и сегментируется на логические части — например, введение, гипотезы, методология, результаты, заключение и т. д. Каждый абзац (или даже каждое предложение, в зависимости от детализации) становится узлом в среде Docling. Например, введение может быть родительским узлом, содержащим дочерние узлы для каждого абзаца.

- **Семантическая маркировка и аннотирование:** Ключевые термины, такие как *“цифровой разрыв,” “инфраструктура,” “политическое вмешательство,”* и *“социально-экономический статус”* идентифицируются и маркируются. В Docling вы можете создать узлы для каждого из этих понятий, а затем связать каждое упоминание их по всему документу. Эти термины становятся кликаемыми нитями, проходящими через исследование. Так что если *“цифровой разрыв”* упоминается как во введении, так и в результатах, оба случая связываются с одним и тем же узлом концепции *Цифровой разрыв* в графе знаний, формируя семантические связи по всему документу.

- **Картирование аргументов:** Центральная гипотеза — *“Доступ к цифровой инфраструктуре сильно коррелирует с академической успеваемостью в сельских районах”* — представлена как центральный узел (возможно, типа *Гипотеза*). Узлы поддерживающих доказательств (таблицы данных, ссылки на предыдущие исследования, результаты опросов) добавляются как дочерние узлы под ним, визуально соединенные в дереве рассуждений. В представлении дерева Docling вы буквально увидите гипотезу в центре с ветвями к каждому элементу доказательства, поддерживающему ее. Если есть контраргументы или противоречивые данные, они также могут быть узлами, связанными с отношением, таким как *противоречит* или *оспаривает*.

- **Сотрудничество между коллегами:** Совместные функции Docling позволяют соавтору или рецензенту присоединиться. Соавтор может добавлять комментарии к конкретной цепочке аргументов, например, предлагая альтернативную интерпретацию узла результатов опроса. Другой исследователь даже может связать корпус этого исследования с отдельным корпусом Docling по городской цифровой политике, устанавливая связи между идеями различных проектов (например, связывая узел концепции *Цифровая инфраструктура* в этом сельском исследовании с аналогичным узлом в городском исследовании). Эта межпроектная связь может обогатить контекст обоих проектов.

- **Экспорт и интеграция:** Как только статья структурирована, ее можно экспортировать для различных целей. Вся графическая структура статьи может быть **экспортирована в виде файла JSON** для использования в конвейере обучения LLM или другом анализе ИИ. (В нашем случае мы действительно сделали это для теста: после структурирования статьи мы экспортировали метаданные и содержание в JSON и передали его языковой модели, чтобы увидеть, сможет ли она сгенерировать резюме. Структурированный ввод JSON сделал резюме более точными, потому что модель могла видеть помеченные разделы и отношения, а не просто необработанный текст.) Упрощенный HTML-вид статьи также может быть сгенерирован для публичного репозитория или веб-сайта, позволяя читателям взаимодействовать с содержимым без использования Docling напрямую. Ключевые метаданные (такие как поля, показанные в предыдущем примере JSON: заголовок, авторы, ключевые слова и т. д.) могут быть извлечены и переданы в индексационные движки, чтобы статья была доступна в цифровой библиотеке со всеми ее деталями.

- **Результат:** Исследование больше не является плоским документом. Теперь это:
   1. **Поисковый:** Поскольку каждая информация является узлом с явным содержанием и метаданными, вы можете запрашивать корпус (например, находить все узлы доказательств, которые поддерживают определенный тип утверждения, или искать в заключениях по корпусу статей).
   2. **Интерактивный:** Читатели или рецензенты могут переходить по графу узлов. Можно мгновенно перейти от чтения предложения к просмотру связанных данных или определений.
   3. **Модульный:** Части этой статьи могут быть отсоединены или переработаны. Например, раздел обзора литературы (как поддерево узлов) может быть повторно использован или сравнен с обзором литературы другой статьи на аналогичную тему.
   4. **Интегрированный с более широкой экосистемой знаний:** Поскольку содержание структурировано и связано, оно может соединяться с внешними корпусами или базами знаний. Наш воображаемый *Цифровое неравенство* корпус может связываться с наборами данных, с документами политики или с образовательными ресурсами, делая статью живой частью сети знаний, а не изолированным PDF-файлом на чьем-то жестком диске.

🎯 **Цель:** Иллюстрируйте, как Docling преобразует традиционную академическую статью в живой, связанный артефакт — такой, который поддерживает более богатую интерпретацию, повторное использование, сотрудничество и исследование на основе ИИ.

### Связь с LLM и ИИ

Структурированный подход Docling к тексту делает его особенно мощным в эпоху ИИ и больших языковых моделей:

- **Структурированные корпуса для обучения и анализа:** Большие языковые модели (LLM) лучше обучаются на структурированных, аннотированных корпусах. Docling может предоставить сокровищницу хорошо структурированного текста: например, дерево предложений для языка с низкими ресурсами или граф аргументов и доказательств из академических статей. Вместо того чтобы подавать LLM необработанный текст, мы могли бы предоставить ему JSON от Docling, который явно помечает разделы, отношения и метаданные. Это могло бы улучшить процессы тонкой настройки или проектирования подсказок, так как модель может быть направлена структурой (например, "используйте узлы Заключения статей в качестве обучающих данных для суммирования"). Четкое разделение частей (заголовков, аннотаций и т. д.) означает, что мы можем легко собрать обучающие наборы только из этих частей.

- **Docling как интерфейс рассуждений для LLM:** Одна интересная идея заключается в том, чтобы использовать Docling в сочетании с LLM для выполнения логического рассуждения или вопросно-ответного взаимодействия. Поскольку Docling предоставляет граф знаний документа (или нескольких документов), LLM может перемещаться по этому графу с помощью инструментов. В прототипе нашего проекта мы настроили агента на основе LLM с инструментами, которые знали, как извлекать части графа Docling (например, "get\_title", "get\_authors" или даже "find\_node containing X"). Агенту не нужно было слепо читать весь текст; он мог запрашивать конкретные части через эти инструменты. Этот подход MRKL (Mindstorm Reasoning Knowledge Language) позволил LLM, например, сначала извлечь узел аннотации, затем искать все узлы, помеченные как *Заключение*, а затем сформировать ответ. Docling по сути действовал как **база данных** и **интерфейс** через который LLM рассуждал о содержании. Результат был более точным и отслеживаемым, потому что мы знали, какие узлы ИИ консультировался для получения ответа.

- **Интеграционные конвейеры (экспорт JSON в ввод LLM):** Мы показали пример экспорта проекта Docling в JSON и использования его в качестве ввода для LLM. Стоит отметить, что эта интеграция не обязательно должна быть индивидуальной — можно представить будущее, где Docling имеет прямой плагин для передачи данных в LLM или где инструмент LLM встроен в Docling для запроса корпуса. В нашем случае мы вручную организовали это с помощью кода на Python и LangChain, но принцип общий: \*Docling предоставляет структурированные знания; LLM предоставляют рассуждения и генерацию языка.\* Вместе они могут сформировать ИИ, который основан на кураторской базе знаний.

В заключение, совместимость Docling с рабочими процессами ИИ происходит от его **структурированного, открытого формата**. Выходы JSON и объектная модель означают, что вы можете легко написать скрипт, чтобы взять все узлы типа "Пример предложения" и отправить их в модель перевода или использовать LLM для заполнения недостающих связей в графе (представьте себе ИИ, который предлагает новые связи между узлами или автоматически заполняет метаданные на основе содержимого). Этот симбиоз Docling и LLM имеет большой потенциал как для академических исследований, так и для продвинутых приложений NLP.

### Расширение и публикация

Наконец, давайте рассмотрим, как Docling масштабируется для совместных проектов, других инструментов и образовательных условий, выходящих за рамки индивидуального исследовательского использования.

### Функции сотрудничества

- **Редактирование несколькими пользователями:** Структура Docling облегчает работу нескольких исследователей над одним корпусом одновременно. Поскольку каждая часть данных является дискретной (в виде узлов), сотрудники могут добавлять или редактировать разные части проекта, не мешая друг другу. Например, один человек может аннотировать примеры в корпусе, в то время как другой пишет узлы комментариев в другом месте. (На технической ноте, поскольку все это JSON, использование систем контроля версий, таких как Git, позволяет относительно легко объединять изменения от разных участников.)

- **Контроль версий:** Поскольку данные хранятся в виде текстовых файлов JSON, изменения могут отслеживаться с помощью Git или аналогичных систем. Каждое редактирование узла отображается как разница. По нашему опыту, мы поместили наш проект Docling под Git, и мы могли видеть построчно, что изменилось в JSON после каждой сессии редактирования. Эта прозрачность фантастична для академических команд, которым необходимо поддерживать четкую историю того, как данные (или анализы) развиваются со временем.

- **Режим рецензирования:** Представьте себе режим, в котором рецензент или редактор может оставлять структурированные комментарии, непосредственно связанные с конкретными узлами (вместо примечаний на полях PDF). Docling может поддерживать это, рассматривая комментарии рецензентов как узлы, связанные с разделами или предложениями, к которым они относятся. Таким образом, рецензия становится частью графа знаний — комментарий привязан к точному месту критики, и автор может на него ответить, даже отслеживать его разрешение через версии.

### Интеграция с другими инструментами

- **Zotero:** Менеджеры ссылок, такие как Zotero, могут интегрироваться с Docling. Например, вы можете экспортировать все ссылки из проекта Docling (поскольку они могут быть узлами типа *Ссылка*) в формат, который понимает Zotero, или наоборот, импортировать из Zotero в Docling. Это помогает поддерживать синхронизацию между вашим корпусом Docling и менеджером библиографии.

- **ELAN и FLEx:** Многие лингвисты используют такие инструменты, как ELAN (для аннотирования аудио/видео транскриптов) и FLEx (FieldWorks Language Explorer для создания словарей и грамматик). Docling может служить объединяющей платформой, импортируя данные из этих инструментов. Если у вас есть транскрипт интервью в формате ELAN, вы можете импортировать его в графовую структуру Docling, чтобы связать части транскрипта с лингвистическими заметками или переводами. Лексиконы FLEx могут быть импортированы как узлы лексикона Docling. В свою очередь, данные Docling могут быть экспортированы в эти форматы, если это необходимо для анализа в этих инструментах.

- **Obsidian и Notion:** Системы управления личными знаниями, такие как Obsidian или Notion, процветают на связывании заметок — чем-то, что Docling делает по своей сути. С помощью легких JSON-экспортов Docling или возможных API-эндпоинтов вы можете синхронизировать данные с хранилищем Obsidian или базой данных Notion. Например, каждый узел Docling может стать заметкой в Obsidian (с обратными ссылками, соответствующими ссылкам Docling). Это соединит данные академических исследований и личные заметки, позволяя исследователям бесшовно перемещаться между корпусом Docling и их более широкой системой ведения заметок.

### Образовательный потенциал

- **Интерактивные задания:** Docling может использоваться в классе. Вместо того чтобы давать студентам статический текст, учитель может предоставить им корпус Docling статьи или короткого рассказа. Студенты могут быть приглашены исследовать его нелинейно — например, следовать узлам аргументации и определять, где аргумент может иметь слабые места, или находить все определения ключевых терминов через граф. Это формирует более критическую, исследовательскую привычку чтения.

- **Индивидуальные учебные корпуса:** В обучении языкам или лингвистическом образовании преподаватель может создать индивидуальный корпус (набор предложений, мини-словарь и т. д.) в Docling для класса. Студенты могут затем использовать Docling, чтобы увидеть структуру предложений (деревья), проверить глоссы слов, услышать аудио, связанное с текстом, и т. д. Это становится практической платформой для обучения.

- **Кейс-стадии:** Академическая статья, загруженная в Docling, может стать интерактивным учебным модулем. Например, историческая работа в Docling может позволить студентам щелкнуть по дате и увидеть временную шкалу или щелкнуть по ссылке и увидеть полный источник. Каждый раздел статьи может ссылаться на узлы фоновой информации, узлы наборов данных или мультимедиа. По сути, Docling может превратить линейный текст в мультимедийный опыт знаний, что отлично подходит для преподавания сложного материала.

🧠 **Цель:** Показать, что Docling является не только техническим инструментом разбора, но и платформой для сотрудничества, образовательным ресурсом и архивной структурой для ориентированных на будущее исследовательских рабочих процессов. Его использование охватывает от одиночных исследователей, структурирующих свои заметки, до команд, создающих совместные графы знаний, до учителей, создающих интерактивный контент для студентов.

### Заключение: Почему Docling важен

**✅ Что нам особенно понравилось**

- *Модульная структура и основа JSON:* Зависимость платформы от простого JSON и дискретных узлов делает ее невероятно гибкой и совместимой. Мы смогли интегрировать Docling в наши существующие рабочие процессы с минимальными трениями, и мы знаем, что всегда можем экспортировать наши данные и использовать их в другом месте, если это необходимо. Читаемость для машин по умолчанию является огромным плюсом в эпоху исследований, основанных на данных.

- *Графический интерфейс:* Навигация по сложным исследовательским отношениям и синтаксическим структурам интуитивно понятна с графическим представлением Docling. Это как иметь ментальную карту вашего документа. Этот визуальный и структурный подход является освежающим изменением по сравнению с типичным линейным редактором документов и раскрывает связи, которые вы могли бы иначе упустить.

- *С открытым исходным кодом и легковесный:* Docling с открытым исходным кодом и не является массивной корпоративной системой, что означает, что его легко принять, форкнуть или расширить. Мы ценим, что не привязаны к поставщику и можем вносить свой вклад или настраивать платформу под наши нужды (например, мы написали пользовательские скрипты на основе модели данных Docling, что было возможно, потому что код и формат данных доступны).

- *Мультидисциплинарный охват:* Docling привлекает лингвистов, исследователей ИИ, цифровых гуманитариев и педагогов. Независимо от того, документируете ли вы исчезающий язык, анализируете юридические документы или преподаете курс литературы, основная идея текстов на основе узлов с аннотациями универсально полезна. Редко можно найти инструмент, который может удовлетворить такие разные аудитории, не чувствуя себя слишком узким или слишком общим — Docling находит хороший баланс.

**🛠️ Что можно улучшить**

- *Документация:* Хотя платформа концептуально элегантна, ее ввод в эксплуатацию мог бы выиграть от большего количества учебных пособий, шаблонов и примеров из реальной жизни. Нам пришлось просмотреть некоторый код и примеры из сообщества, чтобы полностью понять лучшие практики. Для более широкого принятия мягкое введение (возможно, руководство «Docling для чайников» или больше примеров проектов) было бы ценным.

- *Пользовательский интерфейс (UI):* Текущий пользовательский интерфейс, хотя и функционален, может показаться немного примитивным или техническим для менее технически подкованных пользователей. Более polished, удобный интерфейс (без потери продвинутых функций) мог бы расширить принятие Docling. Например, больше действий перетаскивания или режим для новичков помогли бы непрофессиональным пользователям освоить инструмент.

- *Локализация и доступность:* Лучшее международное (i18n) поддержка сделает Docling более инклюзивным для неанглоязычных или многоязычных исследовательских сообществ. Также обеспечение соответствия интерфейса стандартам доступности (для пользователей с ограниченными возможностями) могло бы улучшить его полезность в образовательных учреждениях.

**🤔 Почему мы выбрали Docling:** В контексте создания платформы для публикации исследований нам нужен был инструмент, который мог бы *структурировать* научное мышление, а не просто хранить его. Docling выделялся как редкое сочетание лингвистической глубины, технической открытости и адаптивности к современным рабочим процессам ИИ. Его потенциал как интерфейса для рассуждений, а не просто текстового редактора, тесно соответствовал нашей цели разработки инструментов для академической работы следующего поколения, которые рассматривают знания как динамичные и взаимосвязанные.

**🔭 Что дальше:** В дальнейшем мы планируем провести пилотную реализацию в процессе подачи статей нашего журнала, используя Docling для анализа и обогащения выбранных статей. Это означает, что авторы могут подать статью и получить представление Docling наряду с обычным PDF, который затем можно использовать в рецензировании или для создания улучшенных форматов публикаций. Мы также создаем пользовательский конвейер JSON-to-LLM: по сути, используя экспорт Docling для подачи в LLM, который помогает с семантическим анализом (например, автоматические выделения или проверки согласованности в статье). Кроме того, мы исследуем возможность разработки учебных модулей на основе Docling для обучения студентов картированию аргументов и лингвистическому анализу — представьте класс, где студенты совместно аннотируют текст в Docling, а затем запрашивают его с помощью ИИ-помощника.

**🎯 Последняя мысль:** Docling — это не просто еще один цифровой инструмент — это философский сдвиг в том, как мы думаем о тексте, структуре и значении. В мире, все больше управляемом большими языковыми моделями и автоматизированными рабочими процессами, такие платформы, как Docling, помогают нам сохранить намерение, логику и нюансы в наших документах — по одному узлу за раз.
