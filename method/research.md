# Research-backed techniques for better AI writing

Exported from the project on 30 December 2026.

*Added 31 December 2026: `prose.md` holds the later research on sentences, paragraphs, rhythm and Japanese prose, with its sources.*

## Summary

The research points at decisions made before the sentences: what happens, what the reader is told and when, and what each passage is for. In one study of 61,608 stories, a classifier using only narrative choices, with no style features, separated human from AI fiction with [93% macro-F1](https://arxiv.org/html/2604.03136v6). Rewriting the surface style barely changed that.

Seven techniques have the best mix of evidence and ease of use:

1. **Plan the turning points and the shape of the story before drafting.** Adding turning points to an outline raised “most suspenseful” votes from [8% to about 46–48%](https://arxiv.org/html/2407.13248v2).
2. **Build suspense by closing off escape routes.** A planner that makes each attempt fail for a concrete reason beat plain prompting on suspense in [85% of comparisons](https://arxiv.org/html/2402.17119v1).
3. **Decide what the reader knows separately from what happens.** Suspense, curiosity and surprise come from [the order of telling](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf), not from the events alone.
4. **Give every passage a job.** Classic text generation plans each span by [its intended effect on the reader](https://preview.aclanthology.org/fix_video/J93-4004.pdf). This is the strongest idea for design documents.
5. **Keep a written ledger of facts, promises and open questions.** Consistency errors [grow roughly in line with length](https://arxiv.org/html/2603.05890).
6. **Ask for several unlikely options, then choose.** This raised output diversity [1.6 to 2.1 times](https://arxiv.org/html/2510.01171v2) without any training.
7. **Revise against specific faults, using outside judgment.** Models are poor critics of their own prose, and AI judges [overrate AI stories](https://arxiv.org/pdf/2608.23705).

Fiction and documentation share the planning methods but need opposite handling of information. Fiction gains from withholding. A design document should give the answer first.

## Why AI prose reads as boring

AI stories are safer, tidier and more explained than human ones. [StoryScope](https://arxiv.org/html/2604.03136v6) compared 10,272 human stories with AI stories written from matching prompts by five 2026-era models. The last column is my suggested response, not a finding of the study.

| Narrative choice | Human | AI | What to ask for instead |
| --- | --- | --- | --- |
| Narrator states the theme outright | 52% | 77% | Forbid stated themes; let the ending imply them |
| No subplots | 57% | 79% | Add one subplot that complicates the main line |
| Protagonist drives the resolution | 46% | 69% | Let chance, others or cost shape the ending |
| Resolution through inner acceptance | 27% | 47% | Require an external, irreversible change |
| Morally ambivalent protagonist | 59% | 38% | Give the lead a want the reader may object to |
| Emotion shown through body sensation | 38% | 81% | Ration racing hearts and tight chests |
| Emotion named directly | 29% | 8% | Allow plain statements such as “she was angry” |
| Dialogue used for philosophical debate | 34% | 59% | Make characters want something from each other |
| Specific text or author references | 47% | 24% | Use real, particular names and things |

The two emotion rows matter for prompting. “Show, don’t tell” is standard advice, but models already overdo it. Repeating that advice probably makes the prose worse.

Other studies add these faults:

- **Flat tension.** GPT-4 plots had fewer setbacks and lower arousal than human film synopses, and the major setback and climax [came too early](https://arxiv.org/html/2407.13248v2). Over half followed a single arc, fall then recovery.
- **Repeated plots.** Plot elements in AI stories recur across generations far more than in human stories. The uniqueness score [correlated 0.55 with human surprise ratings](https://arxiv.org/html/2501.00273v2).
- **Flattening through training.** Across one model’s training stages, variation in topic movement fell to [22% below human level](https://aclanthology.org/2026.emnlp-main.2433.pdf). Conflict and curiosity were suppressed, and stylistic variety roughly halved. Another study found that base models match human grammar rates [better than tuned ones](https://arxiv.org/html/2410.16107v2).
- **Dense, noun-heavy sentences.** GPT-4o used present participial clauses at [5.3 times the human rate](https://arxiv.org/html/2410.16107v2) and nominalizations at 2.1 times. These are the trailing “-ing” phrases and abstract nouns that make prose feel padded.
- **Local faults.** Professional writers editing 1,057 AI paragraphs mostly fixed [awkward wording (28%), sentence structure (20%), needless exposition (18%) and cliché (17%)](https://arxiv.org/html/2409.14509v5).
- **Regular rhythm.** AI text shows [stronger periodic patterns of information](https://aclanthology.org/2026.acl-long.52.pdf) than human text, especially over long spans.
- **Obvious subtext.** In a picture-clue game that rewards hinting, the best model gave clues that were [too obvious 59% of the time](https://arxiv.org/html/2604.05273v1).

## Foundations worth building on

Three older fields supply the structure that AI text lacks: literary study, classic Natural Language Generation (NLG), and the psychology of reading.

### Literary study

**Story and telling are separate layers.** Narratology distinguishes the events from their presentation. Nearly every technique below depends on planning the two layers separately.

**An event has to earn its place.** A change of state becomes [eventful](https://www-archiv.fdm.uni-hamburg.de/lhn/node/39.html) when it is relevant, unpredictable, consequential, irreversible and unrepeated (Schmid). Lotman’s version is a character crossing a border that was supposed to be closed. This gives a practical test for each scene.

**A story needs a point.** Work on [tellability](https://www-archiv.fdm.uni-hamburg.de/lhn/node/30.html) asks what stops a listener saying “so what?” Bruner’s answer is a broken expectation. Ryan’s is a rich set of events that could have happened but did not.

**Time is adjustable.** Genette describes [order, duration and frequency](https://www-archiv.fdm.uni-hamburg.de/lhn/node/106.html). Duration has four settings: scene, summary, pause and ellipsis. A good default is scene for turning points, summary for transitions and ellipsis for whatever the reader can infer.

**Knowledge is adjustable.** [Focalization](https://www-archiv.fdm.uni-hamburg.de/lhn/node/18.html) is the restriction of information relative to what the characters know. The narrator can say more than, the same as, or less than a character knows.

**Voice has a scale of distance.** [Speech and thought](https://www-archiv.fdm.uni-hamburg.de/lhn/node/47.html) can be quoted, reported, blended into the narration (free indirect discourse) or analysed by the narrator. Each choice moves the reader nearer to the character or further away.

**Unfamiliar language slows and moves readers.** Shklovsky argued that art should make things [strange again](https://en.wikipedia.org/wiki/Defamiliarization). Across four reader studies, passages with more stylistic deviation were [read more slowly and rated more striking and affecting](https://sites.ualberta.ca/~dmiall/reading/foregrd.htm).

### Classic Natural Language Generation

**Decide what to say before how to say it.** The standard pipeline runs [text planning, sentence planning, then realisation](https://arxiv.org/pdf/1703.09902v4). A one-shot prompt collapses all three.

**Text has a tree of purposes.** [Rhetorical Structure Theory](https://www.sfu.ca/rst/01intro/intro.html) was built in the 1980s to guide automatic authors. It links a central span to supporting ones through relations such as evidence, concession, background and motivation. Hovy turned those relations into [plans with goals and subgoals](https://preview.aclanthology.org/moar-dois/P88-1020.pdf).

**Relations are not enough without intent.** Moore and Paris showed that a plan must also record [what each part should do to the reader](https://preview.aclanthology.org/fix_video/J93-4004.pdf). Otherwise nobody can repair a passage that fails.

**Common question types have reusable shapes.** McKeown’s [schemata](https://preview.aclanthology.org/author-url/P82-1028.pdf) cover identification, attributes, parts, and comparison. Her focus rules say to move to something just mentioned, otherwise stay on topic, and only then return to an earlier one.

**Coherent text keeps its entities in view.** The [entity grid](https://preview.aclanthology.org/fix_video/J08-1001.pdf) tracks who is subject, object or absent in each sentence. It picked original texts over shuffled ones about 87% to 90% of the time.

**Early story systems each isolated one ingredient.** The [published history](https://www-archiv.fdm.uni-hamburg.de/lhn/node/35.html) reads as a list of parts:

| System | Ingredient it modelled | Use today |
| --- | --- | --- |
| TALE-SPIN, 1977 | Characters pursuing goals | Ask what each character wants and tries |
| AUTHOR, 1981 | The author’s goals, separate from the characters’ | State what each scene does for the reader |
| UNIVERSE, 1983 | Characters and world before plot | Build the cast first for long serial work |
| MINSTREL, 1993 | A moral or theme as the seed | Use the theme to choose events, never to narrate |
| [MEXICA](https://www.cs.uky.edu/~sgware/reading/papers/perezyperez2001mexica.pdf), 1999 | Alternating free drafting and reflection, with a tension curve | Track tension after each action |
| [Fabulist / IPOCL](https://arxiv.org/pdf/1401.3841), 2010 | Causal links plus believable intentions | Give every action a cause and a motive |
| [Suspenser](https://www.cs.uky.edu/~sgware/reading/papers/cheong2015suspenser.pdf), 2015 | Core events plus chosen optional ones | Add details that threaten the goal |
| [Prevoyant](https://www.cs.uky.edu/~sgware/reading/papers/bae2014surprise.pdf), 2014 | Flashback and foreshadowing for surprise | Hide a cause, plant a partial clue, reveal late |

**Prose-level engineering mattered too.** In STORYBOOK’s reader test, removing the module that tracked what had already been said [hurt most](https://repositories.cdlib.org/content/qt8b15b07x/qt8b15b07x.pdf?t=op2m9e). Removing revision also hurt. Richer vocabulary did not help.

### Psychology of reading

- **Three interests drive narrative.** Sternberg names [suspense, curiosity and surprise](https://sites.ualberta.ca/~dkuiken/Summer%20Institute/Sternberg_CognitivistFortunes1.pdf): looking ahead, looking back, and correcting a misreading. In one experiment, a suspense version was liked [4.85 out of 7, against 2.15](https://sites.ualberta.ca/~dmiall/694Empirical/Brewer_Lichtenstein_1981.htm) for the version with no threat.
- **Curiosity needs a visible gap.** A question has to be active in the reader’s mind, and it grows with [importance and salience](https://www.cmu.edu/dietrich/sds/docs/golman/golman_loewenstein_curiosity.pdf).
- **Readers follow causes.** Causal links affect [reading time](https://link.springer.com/content/pdf/10.3758/BF03202647.pdf) and [retrieval](https://link.springer.com/content/pdf/10.3758/BF03197731.pdf). Position in the text matters much less.
- **Immersion has known drivers.** A meta-analysis links transportation to [an imaginable plot (r = .26), verisimilitude (.23) and identifiable characters (.17)](https://openaccess.city.ac.uk/id/eprint/18870/1/Extended%20Transportation-Imagery%20Model%20CRO.pdf).
- **Reversals go with success.** Across nearly 30,000 narratives, more and larger emotional reversals [predicted better ratings, downloads and funding](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421681/). This is correlation, not proof of cause.
- **No single shape wins.** A study of about 40,000 narratives found a common pattern of staging, progression and tension, but [no link to popularity](https://pmc.ncbi.nlm.nih.gov/articles/PMC7413736). Treat templates as scaffolding.

## Techniques for fiction

Plan the events, the reader’s knowledge and the characters’ wants first; then draft scenes. In the evidence column, “tested” means a reader comparison or experiment, “correlational” means a pattern in existing works, and “theory” means scholarship without a direct test.

### Plot and stakes

| Technique | How to apply it | Evidence |
| --- | --- | --- |
| Turning points | Fix five before drafting: opportunity, change of plans, point of no return, major setback, climax. Place the setback and climax late. | Tested: [preferred overall 44–45% against 13.5%](https://arxiv.org/html/2407.13248v2) for a plain outline |
| Chosen arc | Pick the emotional shape on purpose, including falls that do not recover | Tested: arcs won on diversity [68% to 23%](https://arxiv.org/html/2407.13248v2). Models followed the requested arc only 54% of the time, so check |
| Try and fail | List the hero’s likeliest action, then why it fails. Repeat with less likely options until one is left | Tested: [suspense preferred 85%, enjoyment 68%](https://arxiv.org/html/2402.17119v1) |
| Reversals | Mark each scene’s start and end as better or worse for the lead. Avoid runs in one direction | Correlational: [four domains](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421681/) |
| “Because”, not “and then” | State the cause of every event. Cut or connect events with no cause and no consequence | Tested for [comprehension](https://link.springer.com/content/pdf/10.3758/BF03202647.pdf) |
| Eventfulness test | Ask whether the change is relevant, unpredictable, consequential and irreversible | Theory: [Schmid](https://www-archiv.fdm.uni-hamburg.de/lhn/node/39.html) |
| Injected obstacle | When two successive outlines look alike, add an obstacle that hits the main goal | Tested on a small scale: [twist generator](https://arxiv.org/html/2508.03137) |

### Information and suspense

| Technique | How to apply it | Evidence |
| --- | --- | --- |
| Choose the interest per scene | Suspense: show the threat early and delay the outcome. Curiosity: show that something is missing. Surprise: hide the gap, then reveal | Tested: [Brewer and Lichtenstein](https://www.ideals.illinois.edu/items/17648/bitstreams/63415/data.pdf) |
| Resolve what you raise | Pay off each suspense line. Without a resolution, readers rated the text [far less like a story](https://sites.ualberta.ca/~dmiall/694Empirical/Brewer_Lichtenstein_1981.htm) | Tested |
| Foreshadow, trigger, payoff | Record each plant with the condition that releases it and the event that pays it off | Tested by automatic scores: [continuation score up 43%](https://arxiv.org/html/2601.07033v1) for one model |
| Few twists, growing larger | Let twists become rarer and bigger. Keep the outcome open to the end | Theory: [formal model of suspense](https://cufe-courses.github.io/CUFE_Courses/%E8%AF%BE%E7%A8%8B%E8%B5%84%E6%96%99/%E5%8D%9A%E5%BC%88%E8%AE%BA%EF%BC%88wqz%EF%BC%89/%E9%98%85%E8%AF%BB%E6%96%87%E7%8C%AE/AA_2015_Suspense%20and%20Surprise.pdf) |
| Hidden cause, late flashback | Withhold a cause that earlier scenes do not depend on, then reveal it after the effect | Tested: [surprise rose](https://www.cs.uky.edu/~sgware/reading/papers/bae2014surprise.pdf). Coherence was lowest in the foreshadowing version |
| Knowledge table | For each scene, note what the reader, each character and the narrator know | Theory: [focalization](https://www-archiv.fdm.uni-hamburg.de/lhn/node/18.html) |

### Character and dialogue

| Technique | How to apply it | Evidence |
| --- | --- | --- |
| Goal with a motivating event | Give every intention a visible cause, a set of attempts and an outcome | Theory and system work: [frames of commitment](https://arxiv.org/pdf/1401.3841) |
| Crossed intentions | Map each character’s hopes, wins and losses, then link them: denied request, double-cross, retaliation | Theory: [Lehnert’s plot units](https://people.cs.pitt.edu/%7Ewiebe/courses/CS3730/Spring2013/lehnert1981.pdf) |
| Make the reader care first | Establish liking or concern before the threat | Tested, with mixed results: [liking raised suspense in one study, a trend in a second](https://frontiersin.org/articles/10.3389/fpsyg.2016.01913/full) |
| Act it out, then write it | Have separate character agents play the scene, each knowing only its own facts. Then rewrite the transcript as prose | Tested: [preferred over two baselines](https://aclanthology.org/2025.in2writing-1.9); [StoryBox](https://arxiv.org/html/2510.11618v3) ranked first with 78 raters |
| Speech as action | Tell the model what each speaker wants and hides. Ban lines that state the feeling or the theme | Inferred from the [subtext](https://arxiv.org/html/2604.05273v1) and [theme](https://arxiv.org/html/2604.03136v6) findings |
| Closeness by thought access | Use first person or narrated thought when the reader should share a character’s view | Tested: [both raised perspective-taking](https://doaj.org/article/31dfc84d890e4bf2bda11a14bf519f5e); free indirect discourse did not |

### Scene, pace and prose

| Technique | How to apply it | Evidence |
| --- | --- | --- |
| Vary duration | Label each beat scene, summary, pause or ellipsis before drafting | Theory: [Genette](https://www-archiv.fdm.uni-hamburg.de/lhn/node/106.html) |
| Expand the vaguest beat first | Always break down the least concrete outline item next | Tested: [better pacing 57% to 43%](https://arxiv.org/pdf/2311.04459) in finished stories |
| Move between unlike topics | Let neighbouring passages differ in subject, place or concern | Correlational: [faster movement, higher film and TV ratings](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/How-Quantifying-the-Shapes-of-Stories-Predicts-their-Success.pdf) |
| Spend strangeness where it counts | Reserve unusual imagery and syntax for key moments | Correlational: [foregrounding studies](https://sites.ualberta.ca/~dmiall/reading/foregrd.htm) |
| Particular over generic | Name the street, the brand, the song. Remove any detail that would fit another story | Inferred from [StoryScope](https://arxiv.org/html/2604.03136v6) and [expert edits](https://arxiv.org/html/2409.14509v5) |
| Cut trailing “-ing” clauses | Turn them into finite verbs or delete them | Inferred from [grammar rates](https://arxiv.org/html/2410.16107v2) |

### Short and long fiction need different emphasis

**Short fiction:** spend the effort on the premise, one irreversible change and the final beat. Generate many premises, because sameness is the main risk. Human-supplied titles alone improved GPT-4’s synopses, with [style originality up 57%](https://arxiv.org/html/2407.01119v2).

**Long fiction:** spend the effort on state and adaptation.

- Use layered outlines. Detailed outlines beat brief ones by [22.5 points on coherence and 20.7 on interest](https://arxiv.org/html/2212.10077v3).
- Let the outline change. [DOME](https://arxiv.org/html/2412.13575v1) expands each stage only after reading what came before. Removing its memory raised the conflict rate from 0.56 to 4.52.
- Give each chapter a story sketch, a summary so far, character sheets, the previous chapter and a synopsis. A model trained to [reason from these](https://arxiv.org/html/2503.22828v2) before writing was preferred over the base model 76.5% of the time.
- Check the middle hardest. Contradictions cluster [40–60% of the way through](https://arxiv.org/html/2603.05890).

## Techniques for design documentation

A design document works when each section answers one question that a known reader has. In a survey of practitioners, [88% rated clarity problems important](https://www.inf.usi.ch/faculty/lanza/PUBS/P/Agha2020a.pdf), more than any other documentation issue.

### Structure

| Technique | How to apply it | Basis |
| --- | --- | --- |
| Questions first | List the questions the document must answer. Refine until each one defines a single section | [Parnas and Clements](https://userweb.cs.txstate.edu/~rp31/papers/Fake_it.pdf); [question-and-answer plans](https://arxiv.org/pdf/2207.00397) also made generated text more faithful |
| Write the rational version | Present the design as if it had been derived cleanly, not in the order you discovered it | [Parnas and Clements](https://userweb.cs.txstate.edu/~rp31/papers/Fake_it.pdf) |
| Record rejected options | For each decision, give the alternatives, why they were considered and why they lost | [Parnas and Clements](https://userweb.cs.txstate.edu/~rp31/papers/Fake_it.pdf) |
| One home per fact | State each fact once and link to it elsewhere | [Parnas and Clements](https://userweb.cs.txstate.edu/~rp31/papers/Fake_it.pdf) |
| Problem and response, or comparison | Prefer these shapes to loose description | Tested: [better recall](https://pmc.ncbi.nlm.nih.gov/articles/PMC4090711) than the other structures studied |
| Label each span’s job | Tag paragraphs as claim, evidence, concession, background or consequence. Cut any with no job | [Rhetorical Structure Theory](https://www.sfu.ca/rst/01intro/intro.html) |
| Ask from several viewpoints | Generate questions as operator, security reviewer, new hire and maintainer before outlining | Tested on encyclopedia-style articles: [organization 4.00 against 3.25](https://arxiv.org/html/2402.14207v2) |
| Separate document types | Keep tutorial, how-to, reference and explanation apart | Practitioner framework: [Diátaxis](https://www.diataxis.fr/start-here/) cites no studies |

### Readability

| Technique | How to apply it | Basis |
| --- | --- | --- |
| Old before new | Open a sentence with known material and end it on the point to stress | [Gopen and Swan](https://wstomv.win.tue.nl/quotes/science-of-scientific-writing.html) |
| Subject next to verb | Keep them close and put the action in the verb, not in a noun | [Gopen and Swan](https://wstomv.win.tue.nl/quotes/science-of-scientific-writing.html) |
| No nested clauses | Move definitions into their own sentences | Tested on legal text: [nested clauses hurt understanding most](https://news.mit.edu/2022/legal-writing-understanding-0307) |
| Informative headings | Use headings that state the topic structure | Tested: [better memory for subtopics](https://scholars.uky.edu/en/publications/signaling-topic-structure-via-headings-or-preview-sentences/) |
| No decoration | Drop interesting but irrelevant facts | Tested: [58 studies, over 7,500 learners](https://www.eurekalert.org/news-releases/504893) found they reduce learning |
| Simple, concrete wording | Shorten sentences and use familiar, concrete words | Field data on 35,448 articles: [readers continued further](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/main-paper.pdf) |
| Task focus and brevity | Organize around real tasks and include error recovery | Tested, though [brevity and exploration were confounded](https://faculty.washington.edu/farkas/dfpubs/Williams-Farkas-MinimalismReconsidered.pdf) |
| Tables over prose | Move parallel facts into tables, diagrams or formulas | [Parnas and Clements](https://userweb.cs.txstate.edu/~rp31/papers/Fake_it.pdf) |
| Fit the reader | Spell out links for newcomers. Experts may learn more from leaner text | [Reverse cohesion effect](https://pmc.ncbi.nlm.nih.gov/articles/PMC4090711), as reported in a later paper |

### Where storytelling helps in documents

Narrative texts are [understood and recalled better than expository ones](https://pubmed.ncbi.nlm.nih.gov/33410100/), across more than 75 samples and 33,000 participants. That supports using a short, true story where a document has events: an incident, a user’s failed task, or the path to a decision.

It does not support suspense. Fast topic movement goes with higher film ratings but [fewer citations for academic papers](https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/How-Quantifying-the-Shapes-of-Stories-Predicts-their-Success.pdf). My reading is that technical readers want tension in the problem statement and none in the answer.

### Limits of AI-written rationale

When five models wrote design rationale for 100 architecture problems, they covered [63–72% of expert arguments at 27–28% precision](https://arxiv.org/html/2504.20781v3). About two-thirds of the extra arguments were still helpful, and 1.6–3.2% were potentially misleading. Use a model to widen the list of arguments, then have a person who knows the system choose.

## Techniques for directing the model

Split the work into stages, and keep a person or an outside check at the points where models judge badly.

### Planning and drafting

- **Outline first.** Outlining improved document quality for human writers too, while [rough drafting did not](https://scholarsmine.mst.edu/psysci_facwork/284).
- **Plan by element, draft by section.** [Agents’ Room](https://arxiv.org/pdf/2410.02603) uses separate planners for conflict, character, setting and plot, then one writer per story section with shared notes. Readers preferred it to one-pass generation. Planning alone, with a single writer at the end, did poorly.
- **Keep replanning.** [Recursive planning](https://arxiv.org/html/2503.08275v3), which mixes research, reasoning and writing, scored above fixed outlines. The advantage grew from 2,000 to 8,000 words.
- **Alternate drafting and reflection.** MEXICA did this every [three events](https://www.cs.uky.edu/~sgware/reading/papers/perezyperez2001mexica.pdf). It stops local fluency from carrying the plot away.

### Getting past the obvious idea

- **Verbalized sampling.** Ask for five options with their probabilities, each [below 0.10](https://arxiv.org/html/2510.01171v2), then choose one. Larger models gained more.
- **Do not rely on temperature.** In one study, raising it to 1.2 gave [much less variety](https://arxiv.org/html/2610.06729) than changing the training.
- **Bring human seeds.** Your own title, image, memory or constraint moves the model off its default. AI ideas made individual human stories better but [more alike](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532).
- **Limit the constraints per call.** Small models satisfied fewer constraints as the list grew [from 7 to 39](https://arxiv.org/pdf/2410.04197). Give each stage its own short list.

### Style

- **Use samples, not adjectives.** Five writing samples roughly doubled one measure of author match on email, from [29% to 60%](https://arxiv.org/html/2509.14543v1). More samples added little. Including the opening lines of the target text made output most human-like.
- **Consider fine-tuning for serious fiction.** Expert readers strongly preferred human writers over prompted AI. After fine-tuning on one author’s works they [preferred the AI, with odds of 1.87 on quality](https://arxiv.org/html/2510.13939v4). Use only text you have the rights to, such as your own.

### Revision

- **Name the fault, find the span, rewrite only that span.** This detect-and-rewrite loop follows how [professional editors marked AI text](https://arxiv.org/html/2409.14509v5). Experts still preferred human edits.
- **Generate several edits and pick with a trained scorer.** Experts preferred the version chosen by a writing-quality model [66% of the time](https://arxiv.org/html/2504.07532v3).
- **Do not ask only “improve this”.** Reviews of self-correction find it works with [reliable outside feedback](https://arxiv.org/html/2406.01297), not from prompting alone. A checklist, a ledger or a reader’s comment counts as outside feedback.
- **Check for plot holes separately.** AI retellings introduced [50% to 278% more](https://arxiv.org/html/2504.11900v3) detected plot holes than the originals, and detection weakens on long stories. Check chapter by chapter.

### Judging the result

- **Distrust AI scores for creativity.** One 2026 judge gave AI stories the [maximum 5.00 on six dimensions](https://arxiv.org/pdf/2608.23705), while humans saw little difference between the sets.
- **Compare pairs on one question.** Ask which version is more suspenseful, not which is better. A 2026 survey also recommends [separate metrics for each narrative attribute](https://arxiv.org/html/2602.15851v2).
- **Use a trusted reader for final choices.** Trained readers [agreed with each other far more](https://arxiv.org/html/2510.13939v4) than general readers did.

## Workflows and prompts

These combine the techniques above. The combination is my own synthesis and has not been tested as a whole.

*Diagram: The plan is updated after every section (writing loop for fiction and documents)*

Reader and purpose\
Layered plan\
Draft one section\
Check the section\
Ledger of facts\
Edit the whole text\
next section: adjust the plan first\
read and updated\
all sections pass

Both workflows share this loop. Each section is checked before the next is planned, so later sections can respond to what was written.

### Fiction

1. **Seed.** Supply something only you would supply. Ask for five premises, each with a probability below 0.10, and choose.
2. **Cast.** For each main character: a want, the event that caused it, a secret, and what they will not do.
3. **Events.** Write the true chronology as cause and effect, with five turning points and a chain of failed attempts.
4. **Telling.** Decide the order, who sees each scene, and what the reader knows. Add the plants and payoffs to the ledger.
5. **Scenes.** Fill in one card per scene, then draft one scene per call.
6. **Check.** Compare each scene with its card and the ledger. Update the plan before the next scene.
7. **Edit.** Run separate passes for stated themes, tension, continuity and sentences.

For a short story, merge steps 2 to 4 into one page. For a novel, repeat steps 4 to 6 for each chapter.

**Scene card**

```
Job for the reader: (suspense / curiosity / surprise / relief) about ___
Who perceives this, and what they do not know:
What each character wants from the others here:
What they try, and why it fails or costs them:
What is irreversibly different at the end:
Better or worse for the lead at start / at end:
Pace: scene / summary / pause / ellipsis
Plants made: ___   Payoffs due: ___
Never stated outright: ___
```

**Drafting prompt**

```
Write only the scene on this card. Use the ledger for facts.
Do not state the theme, or explain what a line of dialogue meant.
No character says the thing listed under "Never stated outright".
Name an emotion plainly when that is clearest. Use at most one
bodily sensation for emotion in the scene.
Use details that could belong only to this place and these people.
End on the change, not on a reflection about it.
```

### Design documents

1. **Reader.** Name the main reader, what they know, and the decision or task they face.
2. **Questions.** Ask from four viewpoints what each would need to know. Merge them into one ordered list.
3. **Facts.** Collect decisions, constraints, numbers and rejected options from people and code. Mark the gaps.
4. **Plan.** Give each section one question, its answer in a sentence, and its evidence.
5. **Draft.** Put the answer first, then the reasons, then the detail.
6. **Test.** Give the draft alone to a fresh reader or a fresh model session. Ask it the questions from step 2 and fix whatever it cannot answer.

**Section plan**

```
Question this section answers:
Answer in one sentence:
Intended effect: reader can (decide / do / believe) ___
Support: evidence ___  concession ___  background ___
Alternatives rejected, and why:
Unknown or unverified:
Form: prose / table / diagram / steps
```

### Editing passes for both

Run these one at a time. Ask for the exact span and the fault before any rewrite.

```
Pass 1  Structure: which passage could be removed with no loss?
Pass 2  Explanation: where does the text explain what is already clear?
Pass 3  Continuity: quote any two lines that conflict with each other
        or with the ledger.
Pass 4  Sentences: trailing -ing clauses, abstract nouns for actions,
        stock phrases, and runs of same-shaped sentences.
Pass 5  Openings and endings: does each paragraph start from something
        known and end on something that matters?
```

## How far to trust this

The planning, suspense and diversity findings are well supported for short text. Evidence for whole novels, and for design documents written by AI, is thin.

- **Older models.** Many generation studies used GPT-3.5, GPT-4 or earlier. Gains may be smaller on current models. StoryScope suggests the narrative faults persist in 2026 models.
- **Small or automated tests.** Several systems were judged by other models or by a few dozen readers.
- **Correlation.** Results on reversals, story speed and arcs come from existing works. They do not show that adding a reversal improves a given story.
- **Conflicting results.** Story shape predicted success in [one large study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11421681/) and not in [another](https://pmc.ncbi.nlm.nih.gov/articles/PMC7413736). They measured different things.
- **Narrow samples.** Most of the work covers English and Western story forms. Traditions such as kishōtenketsu are missing here.
- **Human research, applied to AI.** Most documentation findings come from people reading human-written text.

**How the sources were read.** Every linked page was opened with an automated reader that extracts answers, and long papers were often only partly covered. For several sources I had only an abstract, a news report or a secondary summary: the narrative-memory and seductive-details meta-analyses, the headings, legal-text and outlining studies, the perspective-taking study, the character role-play paper, Shklovsky’s essay, and the 1981 suspense ratings. Check the original before quoting a number in print.

**Not covered in depth:** humour, poetry, interactive fiction, translation, and popular craft manuals without research behind them.
