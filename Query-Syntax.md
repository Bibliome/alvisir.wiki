# Table of Contents

>   * [Single term](#Single-term-1)
>   * [Phrase](#Phrase-1)
>   * [Prefix](#Prefix-1)
>   * [And](#And-1)
>   * [Or](#Or-1)
>   * [Not](#Not-1)
>   * [Field selection](#Field-selection-1)
>   * [Lexical proximity](#Lexical-proximity-1)
>   * [Grouping](#Grouping-1)
>   * [Relations](#Relations-1)
>   * [Expansion inhibition](#Expansion-inhibition-1)
> * [Advanced mode](#Advanced-mode-1)
</toc>














<a name="Single-term-1" />

## Single term

```
transcription
lec2
sigma\(K\)
```

* Each term is expanded separately.
* Characters that require backslash (`\`) escaping: `( ) [ ] ~ =` and space (` `).
* any other character does not require escaping.


<a name="Phrase-1" />

## Phrase

```
"Bacillus subtilis"
"therapeutical treatment"
```

* Each phrase is **expanded as a whole**.
* Retrieved documents contain all terms in the phrase one next to another in the specified order


<a name="Prefix-1" />

## Prefix

```
Bacill*
pharma*
```

* Prefixes are **not expanded**.


<a name="And-1" />

## And

```
obesity and diabetes
bacteria AND transcription
obesity diabetes
```

* Operator is case-insensitive.
* Implicit operator between terms.


<a name="Or-1" />

## Or

```
inhibition or activation
diabete OR hypertension
```


<a name="Not-1" />

## Not

```
regulation not inhibition
diabetes NOT obesity
```

* Not is a **binary operator**, left operand is mandatory.


<a name="Field-selection-1" />

## Field selection

```
title=oral
kind=a1
```

* The default field depends on the search engine instance.
* Some search engine instances may define alias fields that concatenate other fields.


<a name="Lexical-proximity-1" />

## Lexical proximity

```
food ~4 bacteria
particle ~5 diameter
```

* Operands can be single terms, phrases or prefixes.
* Field qualifiers are not allowed in `~N` operands.


<a name="Grouping-1" />

## Grouping

```
(diabetes not obes*) or (diabetes non-obese)
(inhibition or activation) transcription
(melanoma or cancer or tumor) ~4 human
(kind=A1 or kind=B1) diabet*
```

* Operator precedence without parentheses: `or` > `and` > `not` > `~N` = `~REL`


<a name="Relations-1" />

## Relations

```
"produit fini" ~traite maladie
bacteria livesin food
bacteria LivesIn waste
lactobacillus lives in human
```

* Relation operator is case-insensitive.
* A single space may be inserted in the relation name.
* Use a phrase query to search for documents that contain the name of the relation.


<a name="Expansion-inhibition-1" />

## Expansion inhibition

```
[bacteria]
[human or mouse]
```

* Expansion is turned off between square brackets.

<a name="Advanced-mode-1" />

# Advanced mode

* Double quotes inhibit expansion
* Expansion through list of terms (longest wins)
