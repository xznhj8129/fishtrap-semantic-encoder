# The experiments

This is the record of the experiments, also of those that failed. One is left out, because it compared the code with private texts. [`README.md`](README.md) is the article.

**From words to what they are about.**

*Soaked. Mouillée. Trempé.* Three words, and one meaning. A tokenizer sees three different things, because it cuts up letters. The encoder puts all three in the same box, and the box has no name.

The sheet and its engine, in the companion repository `semantic-associative-agency`, say how one thing brings another to mind. But they need the things already cut out: *hot, thick, dry*. The encoder is a first try at cutting them out of plain text.

The same step works on machines. Cursor on Target, MAVLink and MSP each have their own words for the same waypoint. One experiment reads only what each field *does*, and never its name. From 4,293 of these small descriptions, it made 77 objects. In them you can recognize a GPS receiver, a battery, a radio link, and an aircraft that says who it is. Nobody told it that these exist.

> "The fish trap exists because of the fish; once you've gotten the fish, you can forget the trap. [...] Words exist because of meaning; once you've gotten the meaning, you can forget the words." (Zhuangzi)

Everything here is an experiment from one day, 31 December 2026. It runs on one computer with one graphics card, and with small models only.

`encoder.py` is the encoder. It has learned 2,048 boxes from 40,000 everyday sentences. A text goes in, and a few boxes come out:

```bash
python encoder.py "The floor was soaked with water." "Elle est toute mouillée."
```

```text
The floor was soaked with water.  261:0.37 1476:0.36 324:0.25 ...
Elle est toute mouillée.          1215:0.51 934:0.25 261:0.22 ...
```

Box 261 is in both. It has no name. The sentences that are the most in it are about water.

The rest are experiments with it, or on the way to it:

| | The question | Main program |
|---|---|---|
| [`sentences/`](sentences) | What comes out for everyday sentences? | `everyday.py` |
| [`protocols/`](protocols) | What are CoT, MSP and MAVLink talking about? This has the same reader and the same step, and goes around the boxes. `through.py` sends them through the boxes | `universe.py` |
| [`depth/`](depth) | How deep does it go, from a whole file down to one word, for long texts and for code? | `run.py` |
| [`levels/`](levels) | The same text with fewer boxes, and what two texts share, as a place on the map again | `run.py` |
| [`languages/`](languages) | Is a box the same thing in six languages? | `run.py` |
| [`pictures/`](pictures) | Does a photo light up the same boxes as a sentence? | `run.py` |
| [`letgo/`](letgo) | Can the boxes learn to let go of the word? | `run.py` |
| [`who/`](who) | Who, and what happened. Can a simulated man learn from a story about somebody else, in another language? | `run.py` |
| [`student/`](student) | Can a small reader learn from the big one, and be faster? Put aside | `run.py` |
| [`decoder/`](decoder) | Can it go back, from a place on the map to words? This only half works | `lab.py` |

## The common mechanism

All the experiments do one step. They do it with sentences, with fields, and with whole protocols.

1. **Put things next to each other.** A small language model reads a sentence and gives it a place on a map. What means about the same is close together.
2. **Take off what is always there.** What everything has in common says nothing. This is the average sentence, or the way in which one protocol always talks.
3. **Compare.** What do both have, and what does only one of them have?
4. **What comes back somewhere else becomes one thing.** It gets a number, and no name.
5. **Something must be able to say no.** Two fields of the same message are never the same thing. An angle is never a length. And sometimes there is nothing like it.
6. **Do it again,** with the new things in the place of the old ones.

```mermaid
flowchart LR
    S[sentences] --> P[places on a map]
    F[descriptions of fields] --> P
    P --> O["take off what is always there"]
    O --> C["compare: both, only this, only that"]
    C --> K["what comes back is one thing"]
    N["what can say no"] --> K
    K -- again, one floor up --> C
```

This is the same step on each floor:

| Experiment | What goes in | What is taken off | What comes back, and becomes one | What says no |
|---|---|---|---|---|
| The encoder | 40,000 everyday sentences | the average sentence | what many sentences share: a **box** | a sentence may only use 8 boxes |
| Me and him | the same sentence with *I* and with *he* | everything that both have | the step from me to him, in a bite, a prize and a bicycle | the same test with me and him mixed up |
| Two protocols | the fields of MSP and MAVLink | how each protocol talks | one field from here and one from there: a **pair** | each field can be used only once |
| Three protocols | the fields of CoT, MSP and MAVLink | how each protocol talks | fields that are near: a **thing**. Things that come together again: an **object** | seen together, they are two. An angle is not a length |

Nothing in this list needs a word. The names in the results are only written next to them afterwards, so that a person can look.

### Where it is in the sheet

| The step | Section of the sheet |
|---|---|
| What is in everything tells nothing apart | 1.9 |
| What both have, and what only one has | 1.6 |
| What is shared comes out in front: `ab + ac = a(b + c)` | 1.3 |
| What comes back gets a name, and the name is only a handle | 1.5 |
| "Observed together, they are two" | 1.7 |
| Not seen is not the same as not there | 1.1 |

The numbers on the map do not obey the algebra of the sheet by themselves. Taking off an average is only like taking out a shared attribute. The engine can only work with what comes after: a thing is there, or it is not.

## Start

You need Python 3 with `torch`, `transformers`, `sentence-transformers` and `scipy`, a graphics card, and the model [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B). `READER` at the top of `encoder.py` says where it is. Some scripts in `decoder/` and `sentences/` also need `llama-cpp-python`.

The reader does about 1,400 sentences in a second on an RTX 3060. What was read once is kept in `data/points.db`, and is never read again.

```bash
python encoder.py make sentences/sentences.tsv        # it learns its boxes, about 1 minute. Do this first
python sentences/everyday.py minus "He burned his hand on the hot pan." "I picked up the hot pan with an oven mitt."
```

A box is shown by the sentences that are the most in it. For these two:

| | Boxes |
|---|---|
| both | *His hands are dirty.* · *They put the fire out.* · *You're a great cook.* · *It's very hot, isn't it?* · *The kitchen is a little bit too small.* |
| only the first | *He did the only thing he could.* · *Paul went up to his room.* · *Je mangeais des frites.* |
| only the second | *I was very confident.* · *You left the cake in the oven too long.* · *The whole point of wearing a mask is to protect the people around you.* |

| Program | What it does | It writes |
|---|---|---|
| `encoder.py` | learns the boxes from many texts, and turns a text into boxes | |
| `sentences/everyday.py` | compares the boxes of two sentences, and opens a box | |
| `protocols/fields.py` | pairs the fields of an MSP message with those of a MAVLink message | [`msp_to_mavlink.md`](protocols/msp_to_mavlink.md) |
| `protocols/cauldron.py` | asks for each field of CoT, MSP or MAVLink what it is in the other two: yes, maybe, or nothing like it | [`cot.md`](protocols/cot.md), [`msp.md`](protocols/msp.md) |
| `protocols/universe.py` | grows things and objects out of all three | [`universe.md`](protocols/universe.md) |
| `protocols/through.py` | sends every field through the boxes, and opens the ones that all three share | |
| `protocols/occid.py`, `doubt.py` | compares the core of OCCID with the protocols, and with itself | |
| `levels/squint.py` | the same questions, asked less and less sharp | |

The head of each program has its commands. `cauldron.py` and `universe.py` have a second reader next to the first one, the model mpnet: the two together are right more often than each of them alone. Everything in `protocols/` also needs the protocols themselves:

| Protocol | From | Read by |
|---|---|---|
| MSP | the [reference of INAV](https://github.com/iNavFlight/inav/tree/master/docs/development/msp), which frogmane wrote | `fields.py`, `MSP` |
| MAVLink | the [message definitions](https://github.com/mavlink/mavlink/tree/master/message_definitions/v1.0) | `fields.py`, `MAVLINK` |
| OCCID | the schemas of its core, in the same repository as CoT | `occid.py`, `CORE` |
| CoT | the public schemas of MITRE, which are public | `cauldron.py`, `COT` |

## Results

### A sentence is more than its words

There are 120 small troubles, such as *"There's a wasp buzzing around the room"*. Each one is told again in other words, by another model. Is the right one found, in the first three?

| How it looks | Found |
|---|---|
| by spelling | 27% |
| word by word, with a dictionary: WordNet, HowNet, or what people say first | about 35% |
| the whole sentence, mpnet | 86% |
| the whole sentence, Qwen3-Embedding | **92%** |

Opening the words again and again does not help. Every word ends in the same few pairs: *happy and sad, good and bad, hot and cold*. Words lead only to other words.

### One box, six languages

New boxes were raised on English, French, German, Spanish, Russian and Mandarin together, 15,000 sentences of each (`languages/run.py`). Nobody said which ones are translations of each other. For 72% of the boxes, another model that gets five English sentences of a box, and five of the same box in another language, picks the same box out of about 1,760. For boxes that learned nothing, it is 12% (`languages/controls.py`). This is box 835:

| | |
|---|---|
| English | Thank you very much for everything. |
| French | Je vous remercie beaucoup. |
| German | Ich muss dir danken. |
| Spanish | Gracias por el esfuerzo. |
| Russian | Спасибо вам за гостеприимство. |
| Mandarin | 你应该感谢他。 |

More of them are in [`boxes.txt`](languages/boxes.txt). The boxes of the encoder, which have only heard English and French, do as well in the other languages.

### Photos, and what no photo shows

Another reader puts sentences and pictures on one map. New boxes were raised on sentences only, in six languages. Then 2,000 photos of COCO went through them.

| Boxes in common, of 8 | Trained | Random directions |
|---|---|---|
| a photo and its caption | 2.0 | 0.4 |
| two captions of the same photo, by two people | 2.9 | 1.2 |
| a photo and a wrong caption | 0.14 | 0.04 |

The box that has *A horse passed my house* and *Je sais monter à cheval* has photos of horses. But 128 of the 752 boxes that are alive in all six languages have no photo. *Not yet* is one of them, and many others are about somebody who wants, knows, asks, worries or waits. They are in [`dark.md`](pictures/dark.md).

### Parts can be taken out and used again

The step from *I* to *he* is almost the same in pain, pleasure, possession and desire (0.87, where 1 is the same, and 0.01 when me and him are mixed up). It is learned in four of them, and then says who it is in the fifth: 58 of 60 right. Learned in English, it was right for all 6 French pairs. It is not special to *me*: *yesterday* does the same.

It also works between protocols. A change such as *minimum to maximum* or *x to y* is learned in MAVLink, and is right in MSP for 171 of 176 pairs. With some other change, it is 92 of 179. In most of these pairs, the word itself is in both descriptions.

### The same thing in two protocols

INAV writes some of its variables to both MSP and MAVLink. So its source code knows which fields are the same. The machine never sees that code. It is only the judge.

| What the machine gets | The same meaning first | In the first three |
|---|---|---|
| the line that describes the field | 71% | 88% |
| and the message around it | 72% | 85% |
| and what kind of thing it is, such as an angle or a length | 75% | 93% |
| and what the documentation says about the message | 69% | 85% |

The documentation helps to find the exact message (from 15% to 24%), but it makes the meaning less clear. *Where is it* and *what is it* are two questions.

### The fields through the boxes

The same test, with one reader and only the line that describes the field:

| | The same meaning first | In the first three |
|---|---|---|
| only the words of the description, no encoder | 57% | 75% |
| the place on the map | **69%** | 87% |
| boxes raised on everyday sentences, only which ones | 49% | 66% |
| boxes raised on documents and code too, only which ones | 46% | 63% |

The boxes do worse than plain words. Many of them are only one word: the *pitch* of a plane is with a sales pitch and a tent, and a radio *band* with a music band. Others hold one thing: the field *callsign* is with *Do you have a call sign?* The place on the map knows more than the words, and the cutter loses that.

### A whole thing, and concepts that were written by hand

OCCID is an ontology that frogmane wrote by hand. Each of its models is a name, a description and the names of its fields. Does a model find the message of MAVLink and of MSP that is about the same? There are 25 questions, and the right answers were written down before it was run.

| | First | In the first three |
|---|---|---|
| only the words | 28% | 60% |
| boxes, only which ones | 52% | 76% |
| the place on the map | **64%** | 80% |

For whole things, the boxes do better than the words. For a single field, they do worse.

Everyday sentences, with fewer and fewer boxes (`levels/everyday.py`). The nearest other sentence to what is left of *I was bitten on the leg by a dog*:

| Boxes | The nearest sentence | Different sets among 40,000 sentences |
|---|---|---|
| 8 | Monday morning I was bitten by a dog. | 39,943 |
| 4 | Monday morning I was bitten by a dog. | 39,538 |
| 2 | Tom's dog attacked me. | 29,593 |
| 1 | We have a black dog. | 1,953 |

When only one box is left, it is often a person (`levels/somebody.py`): in 44% of the sentences that begin with *she*, 29% with *he*, and 8% with *I*. *I* is in so many sentences that a part of it is taken off with the average sentence.

### Somebody else's ouch

Guy, the simulated man of the companion work, is told 48 stories about somebody else, such as *He burned his hand on the hot pan* and *He washed the cold pan in the sink* (`who/run.py`). Then he is in front of a hot pan, or a cold one. The engine is asked what that brings to mind, with 8 boxes for each sentence. The stories were written by Claude.

| The stories are told in | The right story comes to mind | He fears the danger | He fears the harmless one |
|---|---|---|---|
| English | 98% | 92% | 33% |
| Russian | 94% | 75% | 38% |
| Mandarin | 79% | 79% | 29% |

With plain words, it is 96%, 96% and 8% in English, and 0% in the two others.

The harmless ones are no mistake. The cold pan reminds him of icy stairs and of thin ice, because all three are in the box of *cold*. He was told once that somebody was hurt there, and has not tried it yet.

Nobody has to tell him that a story is bad. From 16 times that he was hurt himself, by other things, he can tell 88 to 100% of the bad stories, and takes 0 to 12% of the good ones for bad.

What did not work:

- **New boxes that are raised on pairs,** so that the boxes of one sentence must build the same sentence in other words or in French. They are better at French (92% instead of 87%), and worse for the drones (50% instead of 60%).
- **Squinting:** blurred places, or fewer boxes, do not help to go from a narrow word to a broad one. All steps together are a little better than the sharp one alone: 72% instead of 64%, which is two questions.
- **Doubting a parent:** the machine cannot tell whether one thing really is a kind of another. It only sees what is near.

### How deep it goes

Any file can be cut up: `chips` in `encoder.py` goes from the whole file down to one word, for text and for Python.

- The thread holds down to one line or one sentence. Of 6,906 functions, the right one is found first for 20% of the lines. From a single name, it is 3%.
- A function and the sentence that explains it find each other in 68% of 2,048 cases. With every name in the code scrambled, it is 3%. So the encoder reads the names, and not what the code does.
- The boxes come from everyday sentences, and miss 76 to 86% of code. When they are raised on code and documents too, they miss about 27% of functions that they never met.
- Without any limit, every chip takes about 1,520 of the 2,048 boxes, and two that have nothing to do with each other share nearly all of them. The limit is what lets a box say no. More boxes to choose from help more than more boxes for each chip.

### Less detail, and what two sentences share

With always the same number of boxes, one text can never be inside another. But look at the shorter one with fewer boxes, and it can: of the four strongest boxes of a sentence such as *A red fox*, 98% are in the next longer one, and 2% in a sentence of another story.

Two sentences can be taken apart like sets, and put back on the map. Then the closest everyday sentences are looked up:

| | |
|---|---|
| *The pilot could not see the runway.* + *The driver could not see the road in the fog.* | |
| what both have | He can't see a thing. |
| only the first | The pilot was forced to make a crash landing. |
| only the second | There weren't many cars on the road. |

When only the numbers of the boxes are kept, and not how strong they are, some of it is lost: 52% instead of 58% of the functions still find their explanation.

### Objects that nobody named

| Things that come together again in another protocol | Found | With the things mixed up |
|---|---|---|
| 4 or more | 113 | 3.8 |
| 6 or more | 42 | 0 |

The rule *observed together, they are two* does most of the work. Without it, two fields that are put together are right in 18% of the cases, and with it in 51%. Without it, latitude and longitude become one.

One object holds aircraft and ships together: a callsign, an address, a course, a speed, and when it was last seen. None of the three protocols has a word for that.

### What does not stay the same

Only one box in three comes back with mostly the same sentences when the boxes are raised again from other random sentences. So a box is not a fixed thing of the world, and its number means nothing.

On 31 December, every text was read with the letters `<|endoftext|>` after it, by mistake. Everything was read and raised again without them, and the results stayed the same, 5 more or less. The first numbers are still at the top of each script.

## Limits

- **Many results are wrong.** Nobody has checked the lists. In the first version of the list, about 8 of the first 34 objects made no sense.
- **It knows no good or bad.** One box collects *I was bitten* and *I was hit*, but nothing hurts in it. That has to come from somebody who lived it.
- **A place on the map is not a list.** With always 8 boxes, something new pushes something old out. The number of boxes can be free, and then 24% of the old ones are still lost, instead of 32%.
- **It does not know *relative to what*.** Altitude above the sea and altitude above the ellipsoid are often mixed up.
- ***Sure* in `cauldron.py` is not a probability.** It says how many wrong answers are further away. To learn that, the right answer was taken away, and the best one that was left counted as wrong. But that one can be the towel that does the job of the mitt.
- **The tests are small,** and many of the answers and test sentences were written by Claude. What the source code of INAV says and what comes out with everything mixed up are the only judges that have no opinion.
- **It is hardly connected to the engine.** Only in `who/` does the engine work with the boxes.

Not tried yet: one protocol as a witness for the other two, and what can be worked out from other fields.

## The experiments

The numbers in this README come from the main programs and from these scripts. Some use what an earlier one has kept in `data/`, which is not in git. `paths.py` says where everything is.

**`sentences/`**

| Question | Scripts | What came out |
|---|---|---|
| Do dictionaries help? | `doors` `doors2` `doors3` | hardly: the whole sentence does |
| Which reader is best? | `emb1` | Qwen3-Embedding: 92%, and it also reads French |
| Can a sentence be written as ordinary words? | `marks2` | yes. 40 words for each sentence, and the engine keeps 13 of 120 troubles, with the right one in 90% |
| What if every word is opened, again and again? | `open` | everything ends in the same pairs of opposites |
| What is the right token for a memory? | `encoder.py` | boxes with no names |
| What is inside a box, and above it? | `everyday` | two heaps for everything: *you and me talking*, and *the world out there* |
| Does *who* come out in front? | `who` | yes, and so does *yesterday* |

**`decoder/`**

| Question | Scripts | What came out |
|---|---|---|
| Can a model be asked? | `rid` `ask` `smash` `chain` | 11 of 21 riddles, and 14 when two models are added. It can say what came and what went between two sentences, and about half of that is rubbish |
| What if the tokenizer is unplugged? | `enc` `fork` `lab` `mad` | Qwen understands a whole sentence that is given as one single word. The text and then its place: 67%. The text alone: 45% |

**`protocols/`**

| Question | Scripts | What came out |
|---|---|---|
| Do MSP and MAVLink meet? | `mav` | MSP_WP finds MISSION_ITEM_INT |
| Are the fields the words? | `fields` | sorted into drawers: worse. Paired off, one from here and one from there: better |
| How does it say no? | `cauldron` | by how close it is. When two models agree, that proves little: for a phone number, both said *bank* |
| What are the three talking about? | `universe` | objects |
| Do the fields survive the boxes? | `through` | partly: plain words do better, and the place on the map does best |
| Is it right? | `igor` `switch` `things` | INAV is the judge. *Seen together, they are two* makes the difference |

## Not ours

- The boxes are a sparse autoencoder that keeps the best *k*. This is known work, and is used to look inside language models: [Cunningham and others, 2023](https://arxiv.org/abs/2309.08600), [Gao and others, 2024](https://arxiv.org/abs/2406.04093).
- To find the same thing in two vocabularies is a field of its own, called schema matching or ontology alignment. Nothing here has been compared with it yet.
- The models are [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) and [all-mpnet-base-v2](https://huggingface.co/sentence-transformers/all-mpnet-base-v2).
- `sentences.tsv` has 40,000 sentences from [Tatoeba](https://tatoeba.org), under CC BY 2.0 FR.
