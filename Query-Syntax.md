## Table of Contents

> * [Single term](#28-Single-term)
> * [Phrase](#42-Phrase)
> * [Prefix](#54-Prefix)
> * [And](#65-And)
> * [Or](#78-Or)
> * [Not](#87-Not)
> * [Field selection](#98-Field-selection)
> * [Lexical proximity](#110-Lexical-proximity)
> * [Grouping](#122-Grouping)
> * [Relations](#135-Relations)
> * [Expansion inhibition](#150-Expansion-inhibition)
</toc>












<a name="28-Single-term" />

## Single term

```
transcription
lec2
sigma\(K\)
```

* Each term is expanded separately.
* Characters that require backslash (`\`) escaping: `( ) [ ] ~ =` and space (` `).
* any other character does not require escaping.

<a name="42-Phrase" />

## Phrase

```
"Bacillus subtilis"
"therapeutical treatment"
```

* Each phrase is **expanded as a whole**.
* Retrieved documents contain all terms in the phrase one next to another in the specified order

<a name="54-Prefix" />

## Prefix

```
Bacill*
pharma*
```

* Prefixes are **not expanded**.

<a name="65-And" />

## And

```
obesity and diabetes
bacteria AND transcription
obesity diabetes
```

* Operator is case-insensitive.
* Implicit operator between terms.

<a name="78-Or" />

## Or

```
inhibition or activation
diabete OR hypertension
```

<a name="87-Not" />

## Not

```
regulation not inhibition
diabetes NOT obesity
```

* Not is a **binary operator**, left operand is mandatory.

<a name="98-Field-selection" />

## Field selection

```
title=oral
kind=a1
```

* The default field depends on the search engine instance.
* Some search engine instances may define alias fields that concatenate other fields.

<a name="110-Lexical-proximity" />

## Lexical proximity

```
food ~4 bacteria
particle ~5 diameter
```

* Operands can be single terms, phrases or prefixes.
* Field qualifiers are not allowed in `~N` operands.

<a name="122-Grouping" />

## Grouping

```
(diabetes not obes*) or (diabetes non-obese)
(inhibition or activation) transcription
(melanoma or cancer or tumor) ~4 human
(kind=A1 or kind=B1) diabet*
```

* Operator precedence without parentheses: `or` > `and` > `not` > `~N` = `~REL`

<a name="135-Relations" />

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

<a name="150-Expansion-inhibition" />

## Expansion inhibition

```
[bacteria]
[human or mouse]
```

* Expansion is turned off between square brackets.

# Advanced mode

* Double quotes inhibit expansion
* Expansion through list of terms (longest wins)
