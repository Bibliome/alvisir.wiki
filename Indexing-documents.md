## Table of Contents

> * [Intro](#0-Intro)
> * [`indexDir`](#23-indexDir)
> * [`tokenPositionGap`](#28-tokenPositionGap)
> * [`fieldNames`](#34-fieldNames)
> * [`relations`](#39-relations)
> * [`propertyKeys`](#45-propertyKeys)
> * [`documents`](#50-documents)
>   * [`instances`](#61-instances)
>   * [`fields`](#69-fields)
>     * [`normalization`](#91-normalization)
>     * [`instances`](#97-instances)
>     * [`field-name`](#105-field-name)
>     * [`field-value`](#113-field-value)
>     * [`tokens`](#122-tokens)
>     * [`annotations`](#130-annotations)
>       * [`instances`](#151-instances)
>     * [`keyword`](#160-keyword)
</toc>

<a name="0-Intro" />

## Intro

Index documents annotated with [AlvisNLP/ML](https://github.com/Bibliome/alvisnlp)'s module `AlvisIRIndexer`.

```xml
<alvisnlp-plan id="test">
    ...
    <index class="AlvisIRIndexer">
        <indexDir>...</indexDir>
        <tokenPositionGap>...</tokenPositionGap>
        <fieldNames>...</fieldNames>
        <relations>
            <rel>arg1,arg2</rel>
            ...
        </relations>
        <propertyKeys>...</propertyKeys>
        <documents>
            ...
        </documents>
    </index>
</alvisnlp-plan>
```

<a name="23-indexDir" />

## `indexDir` (mandatory)

Path to the directory where the index will be written.
Any previously index in this directory will be cleared.

<a name="28-tokenPositionGap" />

## `tokenPositionGap` (optional)

Estimated annotation density.
By default this parameter has a value of `256`.
If indexing fails, try raising this value.

<a name="34-fieldNames" />

## `fieldNames` (mandatory)

Name of all indexed and stored field, separated by commas.
Fields with a name that is not included in this list will not be indexed.

<a name="39-relations" />

## `relations` (optional)

Name of all indexed relations and their arguments.
Relations with a name that is not included in this list will not be indexed.
Relations with arguments that do not match this property will not be indexed.

<a name="45-propertyKeys" />

## `propertyKeys` (optional)

Name of all indexed token properties.
Properties with a name that is not included in this list will not be stored.

<a name="50-documents" />

## `documents` (mandatory)

```xml
<documents>
    <instances>...</instances>
    <fields>
        ...
    </fields>
    ...
```

<a name="61-instances" />

### `instances` (optional)

An [Expression](https://github.com/Bibliome/alvisnlp/wiki/Element-expression-examples) evaluated from the corpus as a list of elements.
Each element is indexed as a document.

By default this expression is `documents`, meaning all documents in the corpus are indexed.
In order to select certain documents, use an expression like `documents[COND]`.

<a name="69-fields" />

### `fields` (mandatory)

Each `field` property specify a set of document fields to store and index.
At least one field specification is mandatory.

```xml
<fields
    normalization="..."
>
    <instances>...</instances>
    <field-name>...</field-name>
    <field-value>...</field-value>
    <tokens>
        ...
    </tokens>
    <annotations>
        ...
    </annotations>
    <keyword>...</keyword>
</fields>
```

<a name="91-normalization" />

#### `normalization` (optional)

[Normalization filters](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) to apply to each indexed token and annotation in this field.

By default the normalization is `case-folding,ascii-folding,english-stemming`.

<a name="97-instances" />

#### `instances` (optional)

An [Expression](https://github.com/Bibliome/alvisnlp/wiki/Element-expression-examples) evaluated from the document element as a list of elements.
Each element is indexed and stored as a field.

By default this expression is `sections`, meaning all sections in the document are indexed.
In order to select certain sections, use an expression like `sections[COND]`, or `sections:NAME`.

<a name="105-field-name" />

#### `field-name` (optional)

An [Expression](https://github.com/Bibliome/alvisnlp/wiki/Element-expression-examples) evaluated from the section element as a string.
The string result is the name of the field.

By default this expression is `@name`, meaning the value of the feature `name`.
In order to give the same name to all fields in this field specification, use a string literal like `"..."`.

<a name="113-field-value" />

#### `field-value` (optional)

An [Expression](https://github.com/Bibliome/alvisnlp/wiki/Element-expression-examples) evaluated from the section element as a string.
The string result is the value (contents) of the field.

By default this expression is `contents`, meaning the contents of the section.

**Setting this property is not recommended, unless using the `keyword` property.**

<a name="122-tokens" />

#### `tokens` (optional)

Specify the base tokens to index.

By default the base tokens are annotations in the `words` layer, using their coordinates in the section contents and their feature `form`.

**Setting this property is not recommended.**

<a name="130-annotations" />

#### `annotations` (optional)

Specify the annotations to index.

```xml
<annotations>
    <instances>...</instances>
    <identifier>...</identifier>
    <text>...</text>
    <fragments>
        ...
    </fragments>
    <arguments>
        ...
    </arguments>
    <properties>
        ...
    </properties>
</annotations>
```

<a name="151-instances" />

##### `instances` (mandatory)

An [Expression](https://github.com/Bibliome/alvisnlp/wiki/Element-expression-examples) evaluated from the section element as a list of elements.
Each element is an indexed additional token.

In order to select annotations in a layer, use an expression like `layer:NAME`.

In order to select tuples in a relation, use an expression like `relations:REL.tuples`.

<a name="160-keyword" />

#### `keyword` (optional)
