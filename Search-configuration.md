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

## General properties

```xml
<alvisir-search
    index="..."
    expander-index="..."
    default-field="..."
    query-expansion="..."
    >
```

### `index` (mandatory)

Path to the *AlvisIR* index directory. This index must have been created with AlvisNLP. 

If the path is relative, it will be resolved from the directory where the search configuration file was read.

### `expander-index` (optional)

Path to the expander indexer.

If the path is relative, it will be resolved from the directory where the search configuration file was read.

If this property is not specified, the queries will not be expanded.

### `default-field` (mandatory)

Default query fields. Terms without a field qualifier will be searched in the specified default field.

### `query-expansion` (optional)

Query expansion method. This property accepts two values:

* `basic`: each term and each phrase are expanded individually.
* `advanced`: term sequences are expanded, phrases are never expanded.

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

## Field fragments

```xml
<field-fragments field="FIELD" fragments="FRAGMENTS" annotation="SENT" />
```

Specify which how to build the snippet fragments for the specified field or alias (`FIELD`).

`FRAGMENTS` is the fragment building method, it accepts one of the following values:

* `silent`: never build a fragment for the specified field.
* `whole`: build a single fragment with the whole contents of the field.
* `sentence`: build fragments that respect sentence boundaries, in this case `SENT` specifies the token that indicates a sentence boundary.

## Mandatory fields

```xml
<mandatory-field>FIELD</mandatory-field>
```

Always return a fragment from the specified field, even if it does not contain a search term. Mandatory fields fragments always contain the whole field contents (overrides `field-fragments`).

## Expansions

```xml
<expansion type="TYPE" method="METHOD" max-depth="DEPTH" max-sub-paths="MAX" />
```

Specify the expansion parameters for `TYPE` entities. 

`METHOD` is the expansion method, it accepts two values:

* `term`: terms are expanded as entity canonical representations.
* `path`: terms are expanded as concept paths, in this case `DEPTH` and `MAX` are used to limit the sub-concept listing in the explanation slot.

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

### `name` (mandatory)

Name of the facet. The name is displayed on screen.

### `field` (mandatory)

Field or alias from which to extract facet terms.

### `term-prefix` (mandatory)

Prefix of terms to include in facet.

### Facet display options (optional)

#### `regexp` and `group`

`regexp` specifies a regular expression.
The facet term label is the capturing group specified by `group`.
If `group` is omitted, then the label is the whole match.
If the regular expression has no match in the term, then the term is used as is.

#### `capitalize` (boolean)

Capitalize the term.

#### `upper-case` (boolean)

Turn all characters into upper case.

#### `lower-case` (boolean)

Turn all characters into lower case.

### Query refinement options

#### `query-type`
