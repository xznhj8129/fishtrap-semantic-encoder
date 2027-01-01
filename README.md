# Fishtrap: A Sparse Semantic Encoder for Exploring Non-Linguistic Semantic Concepts

frogmane, 2026. DOI: [10.5281/zenodo.25857413](https://doi.org/10.5281/zenodo.25857413)

> "The fish trap exists because of the fish; once you've gotten the fish, you can forget the trap. The rabbit snare exists because of the rabbit; once you've gotten the rabbit, you can forget the snare. Words exist because of meaning; once you've gotten the meaning, you can forget the words. Where can I find a man who has forgotten words so I can have a word with him?"
>
> Zhuangzi [1]

## Abstract

A word is a projection of what it stands for. The same thing has another word in every language, and none of these words says what the thing is. Fishtrap is an encoder that looks for the part that stays when the words change. A frozen embedding model gives a sentence or a photo a point, and a small sparse autoencoder cuts this point into at most eight of 2,048 units. Nobody gives the units a name. They were trained on everyday sentences in six languages, and nobody said which sentences are translations of each other.

One unit holds *not yet*: an unmarried speaker in German, unripe apples in Russian, and a decision that is still open in Mandarin. A second model, which got only sentences of a unit in two languages, found the same unit again for 72% of about 1,760 units. For units in random directions it was 12%. In a second encoder, units that were trained on sentences only also answer to photos: the unit of *A horse passed my house* finds photos of horses. Of 752 units, 624 answer to at least one of 2,000 photos. The other 128 answer to none. *Not yet* is one of them, and many others are about somebody who wants, asks, worries or waits. So a part of what the encoder finds can be seen in the world, and another part seems to lie in the observer.

The units of a sentence are a set. Sentences can be compared and subtracted, and a symbolic memory can recall a story that was told in Russian or Mandarin from a sentence in English. The method is known. Most of the structure is already in the embedding models, and the units turn it into something that can be listed, counted and compared. The contribution is the measurement with controls, the comparison of what languages and photos share, the use of the units as sets, and a record that includes what failed.

**Keywords:** sparse autoencoders, sentence embeddings, multilingual representations, multimodal representations, interpretability, ontology, schema matching, associative memory

## What you are looking at

We call a unit a *box*, because things are put in it and it has no name. What a box catches is an *Urwort*, a word before the words. A box is shown by the sentences or photos that are the strongest in it. The number of a box means nothing.

| Look at | What it shows |
|---|---|
| [`languages/boxes.txt`](languages/boxes.txt) | 30 boxes, each with sentences in six languages. Read one box from top to bottom: the words change, and something stays |
| [`languages/no_word.md`](languages/no_word.md) | 39 boxes that hold together although no word keeps coming back |
| [`pictures/dark.md`](pictures/dark.md) | 128 boxes that no photo lights up |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | the record of the experiments, also of those that failed |

## Contents

1. [Introduction](#1-introduction)
2. [Related work](#2-related-work)
3. [Method](#3-method)
4. [Results](#4-results)
5. [What did not work](#5-what-did-not-work)
6. [Limitations](#6-limitations)
7. [Reproducing the results](#7-reproducing-the-results)
8. [Repository structure](#8-repository-structure)
9. [Contributions and use of AI](#9-contributions-and-use-of-ai)
10. [Citation and licence](#10-citation-and-licence)
11. [References](#references)

## 1. Introduction

The question comes from practice. Drone and command systems such as Cursor on Target, MAVLink and MSP each have their own words for the same waypoint. A person who knows drones sees that they are the same. A program needs a table or an ontology that somebody wrote by hand, and such an ontology is made of names again.

Another way is to start from a model that has already read a large amount of text. In such a model, sentences that mean about the same are close together. But a point in a space of 1,024 dimensions is not something that can be listed, counted or compared piece by piece. Everything is a little near to everything else.

What do an unmarried German speaker and an unripe Russian apple have in common? An embedding can say how near two sentences are. It cannot say what they share.

This work cuts such a point into a few separate units. A sentence then becomes a short list of numbers, for example `261, 1476, 324`. A unit is there or it is not. What two sentences share, and what only one of them has, can then be computed exactly.

**What non-linguistic means here.** The boxes were trained on sentences, so they were found through language. The hypothesis is that language is a projection of something that is not language. From one projection, little can be said about the object. But what stays the same in several different projections belongs to the object, and not to any one of them. Six languages are six projections. A photo is one more, and it is not a language. This work looks for the part that stays. It does not prove that this part is the same as the object.

**The questions**
- Is a unit about the same thing in several languages, when nobody says which sentences belong together?
- Does a box that was trained on sentences also answer to photos? To which photos, and which boxes never do?
- How much of this comes from the training of the units, and how much is already in the embedding model?
- Are lists of units good enough to work with: to compare, to subtract, and to remember?

## 2. Related work

The method is not new. Sparse coding as a way to find the parts of a signal goes back to Olshausen and Field [2]. Autoencoders that keep only the *k* strongest features were described by Makhzani and Frey [3]. Sparse autoencoders are now used to look inside language models [4, 5].

| Earlier work | What it did | What is different here |
|---|---|---|
| O'Neill and others, 2024 [6] | sparse autoencoders on embeddings of scientific abstracts, and features at several levels of abstraction | everyday sentences, several languages, and sets of features as the data of a symbolic memory |
| Shin and Kim, 2026 [7] | features of sentence embeddings that people can understand, and control over search results | the same, and no names are given to the features |
| Kim and others, 2026 [8] | sparse autoencoders on multilingual embeddings, to find the features of a language and remove them | the features that the languages share. The average of each language is taken off before the training |
| Brinkmann and others, 2025 [9] | grammatical features that large language models share across languages | whole sentences and everyday subjects, in an embedding model |
| Formal and others, 2026 [10] | retrieval with sparse features, which also works across languages | a direct comparison of the features of a sentence and of its translation, with untrained features as a control |
| Paulo and Belrose, 2025 [11] | autoencoders with different random starts learn different features. In one setting, 30% were shared | the same is found here: 34 to 35% |
| Bussmann and others, 2025 [12] | nested sets of features, from general to specific | used in one experiment |

Sentence embeddings that work in many languages are known as well [13, 14, 15]. To find the same thing in two vocabularies is the field of schema matching and ontology alignment [16]. The idea that all languages share a small set of basic meanings was worked out by Wierzbicka [17].

Two terms need care. In information retrieval, a *sparse encoder* such as SPLADE [22] turns a text into weighted words of a vocabulary. Those models keep the words, and this one drops them. In machine translation, a representation between the languages is called an *interlingua*, and neural versions of it exist [23]. Fishtrap has no way back from the boxes to a sentence, so it is not a translator.

This list comes from a short search on one evening. Most of these works were read only as abstracts. We do not claim that no one has done the same before.

## 3. Method

```mermaid
flowchart LR
    T["text, in any language"] --> R["reader: a frozen embedding model"]
    R --> P["a point on a sphere, 1,024 numbers"]
    P --> M["minus the average of its language"]
    M --> C["cutter: at most 8 of 2,048 boxes"]
    C --> S["a set, such as 261, 1476, 324"]
```

**Reader.** Qwen3-Embedding-0.6B [18] turns a text $t$ into a vector $r(t)$ of length 1. It is used as it is, and it is never trained here. For photos, a second reader takes its place, Qwen3-VL-Embedding-2B [24], which puts sentences and pictures on one map. It needs boxes of its own.

**What is always there.** The average $m$ of all sentences is subtracted, because it says nothing about a single one. With several languages, each one has its own average. Photos are handled as one more language.

$$
x=\frac{r(t)-m}{\lVert r(t)-m\rVert}
$$

**Cutter.** This is a sparse autoencoder that keeps the best $k=8$ of 2,048 features. It is the only part that is trained. It has 4.2 million parameters.

$$
a=\operatorname{TopK}_8\big(\operatorname{ReLU}(Wx+b)\big)\qquad\hat x=D^{\mathsf T}a\qquad\mathcal L=\lVert x-\hat x\rVert^2
$$

Each row of $D$ is a direction of length 1 on the map, and is one box. The boxes start as random sentences. They are trained with Adam, with a learning rate of 0.001, for 4,000 steps of 1,024 sentences. A box that no sentence has used for 200 steps is moved to something that is still missing. Training takes about one minute on a consumer graphics card.

**Sets.** The set of a text contains the numbers of its boxes, $S(t)=\{\,j: a_j>0\,\}$. How strong they are is left out. What two texts share is $S(t)\cap S(t')$, and what only the first one has is $S(t)\setminus S(t')$.

**Data.** The sentences are from Tatoeba [19], a collection of everyday sentences that volunteers write and translate.

| Set of boxes | Trained on |
|---|---|
| the first set | 30,000 sentences in English and 10,000 in French |
| the six languages | 15,000 sentences in each of English, French, German, Spanish, Russian and Mandarin |
| the set for photos | 6,000 sentences in each of the six languages, and no photo |

The translation pairs for the tests are 1,000 for each language. They were taken out of the training data first.

**Record.** Each program begins with what was done, why, what was expected, and what came out. From the later experiments on, the expectation was written down before the program was run. Where it was not, the program says so.

## 4. Results

### 4.1 One box, several languages

This is box 1668 of the boxes that were trained on six languages:

| Language | A sentence that is strong in it |
|---|---|
| English | Tom and I haven't done that yet. |
| French | Ils n'ont pas encore pris de décision. |
| German | Ich habe noch nicht geheiratet. |
| Spanish | Aún no lo creo. |
| Russian | Эти яблоки еще не созрели. |
| Mandarin | 湯姆還沒決定。 |

They are about things that are not done, a decision, a marriage, a belief, apples that are not ripe, and a decision again. They share only *not yet*. The sentence *I have not eaten yet*, in any of the six languages, has box 1668 and box 1422, which is about eating.

Many boxes are not about objects. Among those that were opened are *oneself*, *wanting something*, *looking for somebody*, *helping*, *hearing* and *being grateful*. This is only our reading of them.

There are also boxes for which we have no single word. Box 472 has *The government lifted price controls*, *When was the Berlin Wall torn down?*, *I overcame my inner demons* and *You can let go now*. [`languages/no_word.md`](languages/no_word.md) has 39 such boxes, in English and French. They were chosen by a rule: the sentences belong together in all six languages by the judgement of a second model, and no word keeps coming back.

[`languages/boxes.txt`](languages/boxes.txt) has 30 boxes: the 6 strongest, and 24 that were picked at random from the 400 that are strongest in all languages.

To test this without our own judgement, a second model [20] compared the boxes. It got the five strongest English sentences of each box, and the five strongest of each box in another language, and looked for the closest match among all boxes. The same was done with boxes that had learned nothing. Each value is the average over five languages, and the range is over three random starts.

| Boxes | The judge finds the same box | The translation is found among 1,000, with sets only | Boxes shared with the translation, of 8 | Boxes shared with another sentence |
|---|---|---|---|---|
| **trained** | **71 to 72%** | **81 to 82%** | 3.8 | 0.07 |
| random sentences as boxes, not trained | 67 to 68% | 72 to 73% | 4.1 | 0.04 |
| random directions | 12 to 13% | 47% | 1.9 | 0.04 |

Three things follow:

1. A box is usually about the same thing in different languages. This is far above random directions.
2. Most of this is already in the embedding model. Without boxes, the point alone finds the translation in 96 to 97%. A set of at most 8 box numbers still finds it in 81 to 82%. Training the boxes adds 5 points for the judge and 9 points for the translation.
3. It is not a proof that a box contains sentences of all six languages. That is so for 86% of the trained boxes, and for 100% of the boxes in random directions.

Boxes that were trained on English and French only did as well in the other four languages: 3.6 to 4.0 shared boxes of 8.

### 4.2 What a photo shows, and what no photo shows

The boxes for this test were trained on sentences only. Then 2,000 photos of the COCO collection [25] went through them for the first time. People have written captions for these photos.

| Box | Sentences that are strong in it | What is on its strongest photos |
|---|---|---|
| 221 | A horse passed my house. · Je sais monter à cheval. | horses in a field, a rider who jumps |
| 333 | It stopped snowing an hour ago. · Il neige souvent ici. | a snow-covered slope, a street in the snow |
| 1712 | The sea is deep. · Nous avons passé nos vacances à la mer. | surfers, waves, a beach |
| 865 | Cats have a nice, soft fur. · Nous avions un chat. | cats |
| 1802 | We have just a tiny bit of garden. · Il a un jacuzzi dans son jardin. | garden benches, people between plants |

These are 5 of the 14 boxes that are strongest in both. Among weaker boxes there are bad ones too: a box about ages finds trains.

| Boxes in common, of 8 | Trained boxes | Random directions |
|---|---|---|
| a photo and its caption | 2.0 | 0.4 |
| two captions of the same photo, by two people | 2.9 | 1.2 |
| a photo and the caption of another one | 0.14 | 0.04 |

So a photo has about two thirds as much in common with its caption as two people have with each other when they describe the same photo. Sentences that were used as boxes without any training do as well (2.0 and 3.0), so this comes from the reader.

**Boxes that stay dark.** Of the 752 boxes that have at least 10 sentences in each of the six languages, 128 have no photo. The box of *not yet* is one of them (number 485 in this encoder, because each training gives other numbers). It has none of the 2,000 photos, and 4 of 4,000 captions. These are others:

| Box | Two sentences that are strong in it |
|---|---|
| 1550 | I'd do anything to get there. · Il n'a qu'un seul but dans la vie, gagner de l'argent. |
| 1231 | You can say anything you want. · Tu es libre de faire ce que tu veux. |
| 1247 | Why are you smiling? · Pourquoi je dois faire ça ? |
| 906 | I'm worried about your health. · La mère se faisait du souci pour ses enfants. |
| 1367 | How long have you been away? · Je regrette de ne pas t'avoir écrit depuis si longtemps. |
| 878 | It all depends on you. · He's not sure that he's going to accept. |

That *not yet* would be dark, and that most dark boxes would be about what somebody wants, thinks, says or expects, and about time, was written down before the test. The reason is simple. An empty chair before a friend arrives and the same chair after the friend has left give the same photo. *Not yet* and *no longer* are not in the picture. They are in somebody who remembers and expects. In the companion work [21], this is a separate part of the model: besides the present and the memory, there is what is held in mind.

**One sentence, taken apart.** These are all eight boxes of the sentence *I want all the dogs*, the strongest first:

| Box | Other sentences that are strong in it | Photos, of 2,000 |
|---|---|---|
| 1849 | Our dog is never allowed in the house. · My dog barks if someone comes to the door. | 75 |
| 1510 | I want to see it with my own eyes. · I really want to do that. | **0** |
| 873 | I thank you all so much. · I invited all my friends. | 3 |
| 760 | I am writing. · I'm moving across the country. | 0 |
| 622 | There are horses in the field. · There were birds chirping everywhere. | 81 |
| 301 | Everyone turned to look at them. · Everyone had a good time at the party. | 4 |
| 1054 | How many does he want? · How many coats do you have? | 2 |
| 285 | People traveling abroad always have to get used to new food. | 0 |

The dogs can be photographed, and the wanting cannot. Both are in the same sentence, and the encoder keeps them apart. The same happens in *Do you have snow tires on your car?*: the boxes about snow (77 photos) and cars (106) have photos, and the one that holds *Do you have any change?* has none.

The data also contain *I was a butterfly in my dream*. It has a box of dreams, which is dark, and boxes about insects, flying and flowers, which have photos. No box is called butterfly.

This is an interpretation, and there are simpler reasons for some of the dark boxes. 50 of them have no caption either. Others could have a photo, such as the box about films, and 2,000 photos of everyday scenes do not show everything.

### 4.3 Fewer and fewer boxes

With 40,000 English and French sentences, each sentence was reduced to its 8, 4, 2 and 1 strongest boxes. Then the sentence that is nearest to what is left was looked up. This is *I was bitten on the leg by a dog*:

| Boxes | Nearest other sentence | Different sets among 40,000 | English and French have the same set |
|---|---|---|---|
| 8 | Monday morning I was bitten by a dog. | 39,943 | 0% |
| 4 | Monday morning I was bitten by a dog. | 39,538 | 1% |
| 2 | Tom's dog attacked me. | 29,593 | 12% |
| 1 | We have a black dog. | 1,953 | 38% |

The details go first. With one box left, the language matters least. For pairs that do not belong together, the last column is 0%.

What is left at the end is often a person. The last box says who it is about in 44% of the sentences that begin with *she*, in 29% with *he*, and in only 8% with *I*. *I* is the most frequent of the three, so a part of it may go away with the average sentence.

### 4.4 Sets of sentences

*The pilot could not see the runway* and *The driver could not see the road in the fog* were turned into sets. Each part was put back on the map, and the nearest everyday sentence was looked up:

| Part | Nearest everyday sentence |
|---|---|
| what both have | He can't see a thing. |
| only the first | The pilot was forced to make a crash landing. |
| only the second | There weren't many cars on the road. |

This is one of eight pairs, and there is no objective score for it. How much stays when only the numbers of the boxes are kept can be measured. With 8,192 boxes, a Python function finds its own description among 2,048 in 58% of the cases with the strengths, and still in 52% without them.

### 4.5 A memory that recalls a story from another language

The sets were given to a symbolic engine for associative memory, which is described in a companion work [21]. It stores each event as a set, and recalls the events that share the largest parts with the present. It uses no similarity scores.

It stored 48 short stories about other people, such as *He burned his hand on the hot pan* and *He washed the cold pan in the sink*. Then it was asked about 48 situations in English, such as *I am going to pick up the hot pan*.

| The stories were told in | The right story is recalled | Stories recalled, of 48 | The right story is recalled, with the words themselves instead of boxes |
|---|---|---|---|
| English | 98% | 2.9 | 96% |
| Russian | 94% | 4.1 | 0% |
| Mandarin | 79% | 3.9 | 0% |

If four stories were recalled at random, the right one would be among them in 8% of the cases.

In a second version, the part of the point that says who the sentence is about was removed first. The right story was then recalled in 96%, 96% and 83%. In this version, the boxes that connect *I am going to pick up the hot pan* with the burned hand were opened. They are about heat, fire and cooking, and they are the same three for the three languages. *I am going to pick up the cold pan* recalled the English stories about icy stairs and thin ice, because it shares a box about cold with them. Nobody had put hot or cold into the system. This is associative recall: one thing in common brings back the whole event.

Other recalled stories share only some letters with the situation. One box holds *pantry*, *pancakes* and *Paname* (a French nickname for Paris).

### 4.6 Technical vocabularies

The boxes were also tried on the descriptions of 4,310 fields of Cursor on Target, MAVLink and MSP. Names and units were not shown. The judge is the source code of the INAV flight controller, which writes 68 variables into both MSP and MAVLink.

| How a field is represented | The right meaning is the closest |
|---|---|
| the point, without boxes | 69% |
| the words of the description | 57% |
| sets of boxes, for five kinds of boxes | 41 to 56% |

For single fields, the point itself works best, and sets of boxes do mostly worse than plain words. The boxes also show why. Many of them hold one word and not one thing: the *pitch* of an aircraft is together with a sales pitch and the pitch of a tent.

For whole structures it is the other way round, and the boxes do much better than the words. [OCCID](https://github.com/xznhj8129/occid) is an ontology for drones and command systems that the author wrote by hand. For 14 of its models, the matching messages in MAVLink and MSP were written down first. That makes 25 questions:

| How a model is represented | The right message is the closest | In the first three |
|---|---|---|
| the point, without boxes | 64% | 80% |
| sets of boxes | 52% | 76% |
| the words | 28% | 60% |

## 5. What did not work

| Attempt | Result |
|---|---|
| Train the boxes on pairs that say the same in other words, so that they let go of the word | better for French (92% instead of 87%), and worse for the technical fields (50% instead of 60%) |
| No limit on the number of boxes | every text uses about 1,520 of 2,048 boxes, and a list of them says nothing any more |
| Blur a point by averaging it with its neighbours, to go from a narrow concept to a broad one | less precise, and not broader |
| Ask whether one thing is a kind of another | at the level of chance on four known doubtful cases. The model sees what is near, and not what something is |
| Read code without its names | with every name replaced, a function finds its description in 3% of the cases instead of 68%. The model reads the names |
| A model that is 20 times smaller and learns to copy the reader | 16 times faster, and two boxes in three are right |
| Take the person out of a sentence before it is stored | it can be separated, also in languages that were not used to learn it, but it did not help the recall |

[`EXPERIMENTS.md`](EXPERIMENTS.md) has the other experiments and their numbers.

## 6. Limitations

- **The meaning comes from the embedding model.** It has read text in many languages, and its authors also trained it on pairs of translations [18]. The boxes make a part of what it knows separate and countable. They do not add meaning. They find where it can be cut. The same holds for photos: the second reader had already learned to put a photo of a horse near a sentence about a horse.
- **The judge may have seen some of the sentences before.** It was trained on translations, and some of them are from Tatoeba [20], like ours. So the 72% may be too high. The random boxes had the same judge and got 12%, so the difference between them still counts.
- **The boxes are not unique.** When the training starts from other sentences, 34 to 35% of the boxes come back, by a strict count. A box counts as the same when the sentences that both have are more than half of all the sentences in the two. A box that was split into two can count as lost. So the cuts change from one training to the next, and the number of a box has no meaning. Whether the same meanings can still be built from the other boxes is an open question.
- **Spelling and names come through.** There are boxes for the name *Tom*, for the letter *x*, and for words that begin with *pan*.
- **Some tests are small, and some were written by an AI.** The 48 stories, their translations into Russian and Mandarin, and the right answers for the 14 models of OCCID were written by Claude. The translations were not checked by a speaker of these languages.
- **Few random starts.** Only the values in section 4.1 have several. Many of the other experiments were run a second time, after a mistake in the input was corrected, and the results stayed within about 5 points.
- **No comparison with other methods.** The results on technical vocabularies were not compared with existing systems for schema matching.
- **Who did what to whom is still open.** A set of boxes has no order and no roles. Whether *The dog bit the man* and *The man bit the dog* get different boxes was not tested.

## 7. Reproducing the results

### 7.1 Requirements

| | |
|---|---|
| Software | Python 3.11, `torch` 2.9, `transformers` 4.57, `sentence-transformers` 3.3, `scipy`, `pyyaml` |
| Hardware | a graphics card. All results are from an RTX 3060 with 12 GB |
| Reader | [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B). `READER` at the top of `encoder.py` says where it is |
| Reader for photos | [Qwen3-VL-Embedding-2B](https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B), 4.3 GB |
| Judge | [paraphrase-multilingual-MiniLM-L12-v2](https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) |

### 7.2 Start

```bash
python encoder.py make sentences/sentences.tsv     # trains the boxes, about 1 minute
python encoder.py "The floor was soaked with water." "Elle est toute mouillée."
```

The second command prints the boxes of each sentence, and how strong they are:

```text
The floor was soaked with water.  261:0.37 1476:0.36 324:0.25 ...
Elle est toute mouillée.          1215:0.51 934:0.25 261:0.22 ...
```

Box 261 is in both. In Python, `encode(texts)` gives the same as a tensor.

### 7.3 The results of each section

| Section | Program | It also needs |
|---|---|---|
| 4.1 | `languages/run.py`, `languages/controls.py` | the sentences and links of [Tatoeba](https://tatoeba.org/en/downloads) for the six languages, in `data/tat/` |
| 4.2 | `pictures/run.py` | the second reader, and the photos and captions of [COCO](https://cocodataset.org) val2017, in `data/coco/` |
| 4.3 | `levels/everyday.py`, `levels/somebody.py` | the French files of Tatoeba |
| 4.4 | `depth/run.py`, `levels/run.py` | long texts and Python files, WordNet |
| 4.5 | `who/run.py` | the engine of the companion work |
| 4.6 | `protocols/igor.py`, `through.py`, `occid.py` | the message definitions of MAVLink, the MSP reference of INAV, the public schemas of Cursor on Target, and [the schemas of OCCID](https://github.com/xznhj8129/occid/tree/e19f1607193a23822fbf7e70a832d6f888233bd6/lib/schema/core) |

`data/` is not in the repository. What was read once is kept there, and is not read again. Small differences between two runs are normal, because the training on a graphics card is not fully deterministic. The numbers of the boxes, such as 1668, can then be different too.

**These cannot be reproduced from this repository alone**
- Section 4.5 needs the engine, which is not public yet.
- `depth/run.py` was run on private documents and on the standard library of Python.

## 8. Repository structure

| Path | Contents |
|---|---|
| [`encoder.py`](encoder.py) | the encoder: reader, cutter, training and use |
| [`languages/`](languages) | six languages, and the controls |
| [`pictures/`](pictures) | photos, and the boxes that stay dark |
| [`levels/`](levels) | fewer boxes, sets of sentences, and who is left at the end |
| [`who/`](who) | stories in three languages, and recall |
| [`protocols/`](protocols) | the technical vocabularies |
| [`sentences/`](sentences) | the 40,000 sentences, and what comes out for them |
| [`depth/`](depth) | long texts and code, from the whole file down to one word |
| [`decoder/`](decoder) | attempts to go back from a point to words |
| [`letgo/`](letgo), [`student/`](student) | attempts that did not work |
| [`EXPERIMENTS.md`](EXPERIMENTS.md) | the record of the experiments |

## 9. Contributions and use of AI

frogmane had the idea, asked the questions, chose the direction of each step, and wrote OCCID and the MSP reference. Claude (Anthropic Opus 5.6), a large language model, wrote the programs, ran the experiments, wrote most of the test material, and wrote this text under the direction of frogmane. Astra 6.3 (OpenAI ChatGPT) provided scientific and mathematical guidance, reviewed the work and contributed corrections and experiments. An AI cannot be responsible for a publication, so the responsibility is with frogmane.

## 10. Citation and licence

```bibtex
@misc{frogmane2026encoder,
  author    = {frogmane},
  title     = {Fishtrap: A Sparse Semantic Encoder for Exploring Non-Linguistic Semantic Concepts},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25857413}
}
```

**Code:** [MIT](LICENSE).

**Text and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.txt). This is for `README.md`, `EXPERIMENTS.md`, `who/stories.tsv`, and the results in `protocols/*.md`.

**Sentences:** `sentences/sentences.tsv`, `languages/boxes.txt` and the examples in this text are from [Tatoeba](https://tatoeba.org), under [CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/). This also holds for `languages/no_word.md` and `pictures/dark.md`. They were written by its volunteers, and were not checked. Some are vulgar or offensive.

## References

1. Zhuangzi. *The Complete Works of Zhuangzi*, chapter 26. Translated by B. Watson. Columbia University Press, 2013.
2. B. A. Olshausen and D. J. Field. Emergence of simple-cell receptive field properties by learning a sparse code for natural images. *Nature* 381, 607–609, 1996. [doi:10.1038/381607a0](https://doi.org/10.1038/381607a0)
3. A. Makhzani and B. Frey. k-Sparse autoencoders. 2013. [arXiv:1312.5663](https://arxiv.org/abs/1312.5663)
4. H. Cunningham, A. Ewart, L. Riggs, R. Huben and L. Sharkey. Sparse autoencoders find highly interpretable features in language models. 2023. [arXiv:2309.08600](https://arxiv.org/abs/2309.08600)
5. L. Gao, T. Dupré la Tour, H. Tillman and others. Scaling and evaluating sparse autoencoders. 2024. [arXiv:2406.04093](https://arxiv.org/abs/2406.04093)
6. C. O'Neill, C. Ye, K. Iyer and J. F. Wu. Disentangling dense embeddings with sparse autoencoders. 2024. [arXiv:2408.00657](https://arxiv.org/abs/2408.00657)
7. W. Shin and S. Kim. Aligning sentence embeddings to human concepts via sparse autoencoders. 2026. [arXiv:2607.00023](https://arxiv.org/abs/2607.00023)
8. D. Kim, J. Yoon, C. Park and H. Lim. LANGSAE EDITING: improving multilingual information retrieval via post-hoc language identity removal. 2026. [arXiv:2601.04768](https://arxiv.org/abs/2601.04768)
9. J. Brinkmann, C. Wendler, C. Bartelt and A. Mueller. Large language models share representations of latent grammatical concepts across typologically diverse languages. 2025. [arXiv:2501.06346](https://arxiv.org/abs/2501.06346)
10. T. Formal, M. Louis, H. Dejean and S. Clinchant. Learning retrieval models with sparse autoencoders. 2026. [arXiv:2603.13277](https://arxiv.org/abs/2603.13277)
11. G. Paulo and N. Belrose. Sparse autoencoders trained on the same data learn different features. 2025. [arXiv:2501.16615](https://arxiv.org/abs/2501.16615)
12. B. Bussmann, N. Nabeshima, A. Karvonen and N. Nanda. Learning multi-level features with Matryoshka sparse autoencoders. 2025. [arXiv:2503.17547](https://arxiv.org/abs/2503.17547)
13. M. Artetxe and H. Schwenk. Massively multilingual sentence embeddings for zero-shot cross-lingual transfer and beyond. *Transactions of the Association for Computational Linguistics* 7, 597–610, 2019. [doi:10.1162/tacl_a_00288](https://doi.org/10.1162/tacl_a_00288)
14. T. Pires, E. Schlinger and D. Garrette. How multilingual is Multilingual BERT? 2019. [arXiv:1906.01502](https://arxiv.org/abs/1906.01502)
15. F. Feng, Y. Yang, D. Cer, N. Arivazhagan and W. Wang. Language-agnostic BERT sentence embedding. 2020. [arXiv:2007.01852](https://arxiv.org/abs/2007.01852)
16. E. Rahm and P. A. Bernstein. A survey of approaches to automatic schema matching. *The VLDB Journal* 10(4), 334–350, 2001. [doi:10.1007/s007780100057](https://doi.org/10.1007/s007780100057)
17. A. Wierzbicka. *Semantics: Primes and Universals*. Oxford University Press, 1996. [doi:10.1093/oso/9780198700029.001.0001](https://doi.org/10.1093/oso/9780198700029.001.0001)
18. Y. Zhang, M. Li, D. Long and others. Qwen3 Embedding: advancing text embedding and reranking through foundation models. 2025. [arXiv:2506.05176](https://arxiv.org/abs/2506.05176)
19. Tatoeba: collection of sentences and translations. [tatoeba.org](https://tatoeba.org)
20. N. Reimers and I. Gurevych. Making monolingual sentence embeddings multilingual using knowledge distillation. 2020. [arXiv:2004.09813](https://arxiv.org/abs/2004.09813)
21. frogmane. Semantic Associative Agency: a theory of association, written and checked in Lean. 2026. Not public yet.
22. T. Formal, B. Piwowarski and S. Clinchant. SPLADE: sparse lexical and expansion model for first stage ranking. 2021. [arXiv:2107.05720](https://arxiv.org/abs/2107.05720)
23. Y. Lu, P. Keung, F. Ladhak, V. Bhardwaj, S. Zhang and J. Sun. A neural interlingua for multilingual machine translation. 2018. [arXiv:1804.08198](https://arxiv.org/abs/1804.08198)
24. M. Li, Y. Zhang, D. Long and others. Qwen3-VL-Embedding and Qwen3-VL-Reranker: a unified framework for state-of-the-art multimodal retrieval and ranking. 2026. [arXiv:2601.04720](https://arxiv.org/abs/2601.04720)
25. T.-Y. Lin, M. Maire, S. Belongie and others. Microsoft COCO: common objects in context. 2014. [arXiv:1405.0312](https://arxiv.org/abs/1405.0312)
