## Table of Contents

> * [File structure](#File-structure-1)
> * [General properties](#General-properties-1)
>   * [`index`](#index-1)
>   * [`expander-index`](#expander-index-1)
>   * [`default-field`](#default-field-1)
>   * [`query-expansion`](#query-expansion-1)
> * [Field aliases](#Field-aliases-1)
> * [Normalization filters](#Normalization-filters-1)
> * [Field fragments](#Field-fragments-1)
> * [Mandatory fields](#Mandatory-fields-1)
> * [Expansions](#Expansions-1)
> * [Facets](#Facets-1)
>   * [`name`](#name-1)
>   * [`field`](#field-1)
>   * [`term-prefix`](#term-prefix-1)
>   * [Facet label properties](#Facet-label-properties-1)
>     * [`regexp` and `group`](#regexp-and-group-1)
>     * [`capitalize`](#capitalize-1)
>     * [`upper-case`](#upper-case-1)
>     * [`lower-case`](#lower-case-1)
>   * [Query refinement properties](#Query-refinement-properties-1)
>     * [`query-type`](#query-type-1)
>     * [`query-field`](#query-field-1)
>     * [`label-query`](#label-query-1)
>   * [Facet list properties](#Facet-list-properties-1)
>     * [`sort`](#sort-1)
>     * [`cutoff`](#cutoff-1)
>     * [`max-facets`](#max-facets-1)
> * [Search counts](#Search-counts-1)
>   * [`facets`](#facets-1)
>   * [`snippets`](#snippets-1)
</toc>






<a name="File-structure-1" />

## File structure

```xml
<alvisir-search
    index="..."
    expander-index="..."
    default-field="..."
    query-expansion="..."
>

    <normalization field="...">...</normalization>

    <field-alias alias="...">
        ...
    </field-alias>

    <field-fragments field="..." fragments="..."/>

    <mandatory-field>...</mandatory-field>

    <expansion method="path" type="..." max-depth="..." max-sub-paths="..."/>

    <global-facet name="..." term-prefix="..." field="..." sort="..." cutoff="..." max-facets="..."/>

    <document-facet name="..." term-prefix="..." field="..." sort="..." label-query="..."/>

    <search-counts facets="..." snippets="..."/>
</alvisir-search>
```


<a name="General-properties-1" />

## General properties

```xml
<alvisir-search
    index="..."
    expander-index="..."
    default-field="..."
    query-expansion="..."
>
```


<a name="index-1" />

### `index` (mandatory)

Path to the *AlvisIR* index directory. This index must have been created with AlvisNLP.

If the path is relative, it will be resolved from the directory where the search configuration file was read.


<a name="expander-index-1" />

### `expander-index` (optional)

Path to the expander indexer.

If the path is relative, it will be resolved from the directory where the search configuration file was read.

If this property is not specified, the queries will not be expanded.


<a name="default-field-1" />

### `default-field` (mandatory)

Default query fields. Terms without a field qualifier will be searched in the specified default field.


<a name="query-expansion-1" />

### `query-expansion` (optional)

Query expansion method. This property accepts two values:

* `basic`: each term and each phrase are expanded individually.
* `advanced`: term sequences are expanded, phrases are never expanded.


<a name="Field-aliases-1" />

## Field aliases

```xml
<field-alias alias="ALIAS">
    <field>FIELD1</field>
    <field>FIELD2</field>
    ...
</field-alias>
```

Declare the field alias `ALIAS`. `ALIAS` will be treated as a field in queries and configuration.

`FIELD1`, `FIELD2`, ... must be indexed fields. A search for a term in a `ALIAS` is equivalent to a search of this term in either `FIELD1`, `FIELD2`, ...


<a name="Normalization-filters-1" />

## Normalization filters

```xml
<normalization field="FIELD">FILTER</normalization>
```

Applies a normalization filter on terms and phrases. The normalization filter is performed before expansion.

The normalization filter is applied for terms and phrases for the specified field or alias (`FIELD`). If the field is omitted, then the normalization filter is applied on all fields.

`FILTER` is the filter specification, it can take one of the following values:

* `case`, `lowercase`, `lower`, `case-folding`: transliterate all characters to lowercase, perform case-insensitive search.
* `ascii`, `ascii-folding`: transliterate all characters to ASCII characters, perform diacritics-insensitive search.
* `english`, `english-stemming`: replace terms by their English stem.
* `french`, `french-stemming`: replace terms by their French stem.

Several consecutive filters are specified by separating them with commas (`,`).


<a name="Field-fragments-1" />

## Field fragments

```xml
<field-fragments field="FIELD" fragments="FRAGMENTS" annotation="SENT" />
```

Specify which how to build the snippet fragments for the specified field or alias (`FIELD`).

`FRAGMENTS` is the fragment building method, it accepts one of the following values:

* `silent`: never build a fragment for the specified field.
* `whole`: build a single fragment with the whole contents of the field.
* `sentence`: build fragments that respect sentence boundaries, in this case `SENT` specifies the token that indicates a sentence boundary.


<a name="Mandatory-fields-1" />

## Mandatory fields

```xml
<mandatory-field>FIELD</mandatory-field>
```

Always return a fragment from the specified field, even if it does not contain a search term. Mandatory fields fragments always contain the whole field contents (overrides `field-fragments`).


<a name="Expansions-1" />

## Expansions

```xml
<expansion type="TYPE" method="METHOD" max-depth="DEPTH" max-sub-paths="MAX" />
```

Specify the expansion parameters for `TYPE` entities.

`METHOD` is the expansion method, it accepts two values:

* `term`: terms are expanded as entity canonical representations.
* `path`: terms are expanded as concept paths, in this case `DEPTH` and `MAX` are used to limit the sub-concept listing in the explanation slot.


<a name="Facets-1" />

## Facets

```xml
<global-facet
    name="NAME"
    field="FIELD"
    term-prefix="PREFIX"

    regexp="REGEXP"
    group="GROUP"
    capitalize="CAPS"
    upper-case="UPPER"
    lower-case="LOWER"

    query-type="QTYPE"
    query-field="QFIELD"
    label-query="QLABEL"

    cutoff="CUTOFF"
    max-facets="MAX"
    sort="SORT"
/>
```

```xml
<document-facet
    name="NAME"
    field="FIELD"
    term-prefix="PREFIX"

    regexp="REGEXP"
    group="GROUP"
    capitalize="CAPS"
    upper-case="UPPER"
    lower-case="LOWER"

    query-type="QTYPE"
    query-field="QFIELD"
    label-query="QLABEL"

    cutoff="CUTOFF"
    max-facets="MAX"
    sort="SORT"
/>
```

`global-facet` produces facets for the response set.

`document-facet` produces facets for each document in the response set.


<a name="name-1" />

### `name` (mandatory)

Name of the facet. The name is displayed on screen.


<a name="field-1" />

### `field` (mandatory)

Field or alias from which to extract facet terms.


<a name="term-prefix-1" />

### `term-prefix` (mandatory)

Prefix of terms to include in facet.


<a name="Facet-label-properties-1" />

### Facet label properties (optional)

These properties control the facet label.


<a name="regexp-and-group-1" />

#### `regexp` and `group`

`regexp` specifies a regular expression.
The facet term label is the capturing group specified by `group`.
If `group` is omitted, then the label is the whole match.
If the regular expression has no match in the term, then the term is used as is.

If `regexp` is omitted, the label is the canonical form of the expansion of the facet term.
If the expansion yields no result, then the facet label is equal to the facet term.


<a name="capitalize-1" />

#### `capitalize` (boolean)

Capitalize the term.


<a name="upper-case-1" />

#### `upper-case` (boolean)

Turn all characters into upper case.


<a name="lower-case-1" />

#### `lower-case` (boolean)

Turn all characters into lower case.


<a name="Query-refinement-properties-1" />

### Query refinement properties

These properties control how queries are refined when the facet is activated.


<a name="query-type-1" />

#### `query-type` (optional)

Type of the query. This property accepts three values:

* `term`: the facet term is queried as a single term.
* `prefix`: the facet term is queried as a term prefix.
* `phrase`: the facet is queried as a phrase.

If omitted, the default query type is `phrase`.


<a name="query-field-1" />

#### `query-field` (mandatory)

Field name or alias where the facet term is searched.


<a name="label-query-1" />

#### `label-query` (boolean)

Query with the facet label instead of the facet term.
If omitted, then the refinement query uses the facet term.


<a name="Facet-list-properties-1" />

### Facet list properties


<a name="sort-1" />

#### `sort` (optional)

Sort criterion for the facets.
This property accepts two values:

* `term`: number of occurrences of the facet term.
* `document`: number of documents where the facet term occurs.

If omitted, the default sort criterion is `term`.


<a name="cutoff-1" />

#### `cutoff` (number, optional)

Exclude facet terms with lower count than this property.
The count is specified by `sort`.
IF omitted the lowest count is `0`.


<a name="max-facets-1" />

#### `max-facets` (number, optional)

Only include the number of facet terms specified by this property.
If omitted, the number of facet terms is unlimited.


<a name="Search-counts-1" />

## Search counts (optional)

```xml
<search-counts
    facets="FACETS"
    snippets="SNIPPETS"
/>
```


<a name="facets-1" />

### `facets` (number)

Number of documents to scan for global facets.
If omitted, then scan all documents in the response set: this is not recommended because it may slow down the response.


<a name="snippets-1" />

### `snippets` (number)

Number of snippets to return.
If omitted, then `10` snippets are produced.
