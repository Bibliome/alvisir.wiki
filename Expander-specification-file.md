## Table of Contents

> * [Intro](#35-Intro)
> * [Compound](#52-Compound)
> * [OBO resource](#73-OBO-resource)
>   * [`normalization`](#92-normalization)
>   * [`source`](#101-source)
>   * [`type`](#108-type)
>   * [`prefix`](#116-prefix)
>   * [`property`](#124-property)
>   * [`json-property`](#131-json-property)
> * [Sorted vertical resource](#139-Sorted-vertical-resource)
>   * [`normalization`](#174-normalization)
>   * [`source`](#183-source)
>   * [`type` and `type-column`](#190-type-and-type-column)
>   * [`prefix`](#203-prefix)
>   * [`suffix`](#211-suffix)
>   * [`synonym`](#219-synonym)
>   * [`canonical`](#227-canonical)
>   * [`label`](#235-label)
>   * [`property`](#243-property)
> * [Horizontal resource](#250-Horizontal-resource)
>   * [`normalization`](#284-normalization)
>   * [`source`](#293-source)
>   * [`type` and `type-column`](#300-type-and-type-column)
>   * [`prefix`](#313-prefix)
>   * [`suffix`](#321-suffix)
>   * [`first-synonym`](#329-first-synonym)
>   * [`canonical`](#337-canonical)
>   * [`label`](#345-label)
>   * [`property`](#353-property)
</toc>

<a name="35-Intro" />

## Intro

The expander specification file is an XML file that specifies how to build the expander index for a search engine.
The expander index is built using the `alvisir-index-expander` command installed with AlvisIR:

```shell
alvisir-index-expander INDEX_DIR SPEC.xml
```

`INDEX_DIR` is the directory where the index will be created.
Any previous index in this directory is cleared.

`SPEC.xml` is the expander specification file.
The top tag indicated the type of resource, each type has different set of properties.

<a name="52-Compound" />

## Compound

```xml
<compound>
    <spec1>
       ...
    </spec1>
    <spec2>
       ....
    </spec2>
    ...
</compound>
```

A compound expander is an aggregate of several resource expanders.
Use a compound expander if you have several expansion types.

Each sub-element indicates a resource to include in the expander.

<a name="73-OBO-resource" />

## OBO resource

```xml
<obo
    normalization="..."
    source="..."
    type="..."
    prefix="..."
>
    <source>...</source>
    <type>...</type>
    <prefix>...</prefix>
    <property name="...">...</property>
    <json-property root-id="">...</json-property>
</obo>
```

<a name="92-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="101-source" />

### `source` (mandatory)

The OBO file containing the ontology.
This property can be set either as an attribute or as a sub-element.

<a name="108-type" />

### `type` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
This property can be set either as an attribute or as a sub-element.

<a name="116-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="124-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.

<a name="131-json-property" />

### `json-property` (optional)

Store the ontology sub-tree `root-id` in JSON format as a property.
The contents of the element is the property name.
This property can be referenced in the [Web UI configuration](XXX).

<a name="139-Sorted-vertical-resource" />

## Sorted vertical resource

Sorted-vertical resources are tab-separated tabular text files, in which each line represents a synonym.
The synonym, the label and the identifier are contained each in one specific column.

**The lines are assumed to be sorted**, all synonyms of the same canonical form must be together.

**Column numbers start at zero.**

```xml
<sorted-vertical
    normalization="..."
    source="..."
    type="..."
    type-column="..."
    prefix="..."
    suffix="..."
    synonym="..."
    canonical="..."
    label="..."
>
    <source>...</source>
    <type>...</type>
    <type-column>...</type-column>
    <prefix>...</prefix>
    <suffix>...<suffix>
    <synonym>...</synonym>
    <canonical>...</canonical>
    <label>...</label>
    <property name="...">...</property>
</sorted-vertical>
```

<a name="174-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="183-source" />

### `source` (mandatory)

The sorted vertical tabular file containing the terms.
This property can be set either as an attribute or as a sub-element.

<a name="190-type-and-type-column" />

### `type` and `type-column` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
These properties can be set either as an attribute or as a sub-element.

It is mandatory to set one of the two properties.

If `type` is set, then all labels are of the same type.
Otherwise each label is of type the value of the column specified by `type-column`.

<a name="203-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="211-suffix" />

### `suffix` (optional)

Suffix to add to expanded query terms.
Usually the suffix is used in path expansions to append the separator (*e.g.* `,`).
This property can be set either as an attribute or as a sub-element.

<a name="219-synonym" />

### `synonym` (optional)

Column that contains the synonym.
By default, the synonym colum is `0`.
This property can be set either as an attribute or as a sub-element.

<a name="227-canonical" />

### `canonical` (optional)

Column that contains the canonical form (identifier).
By default, the synonym colum is `1`.
This property can be set either as an attribute or as a sub-element.

<a name="235-label" />

### `label` (optional)

Column that contains the label.
By default, the synonym colum is `2`.
This property can be set either as an attribute or as a sub-element.

<a name="243-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.

<a name="250-Horizontal-resource" />

## Horizontal resource

Horizontal resources are tab-separated tabular text files, in which each line represents a term.
The label and the identifier are contained each in one specific column.
All synonyms of a term are contained in the last columns.

**Column numbers start at zero.**

```xml
<sorted-horizontal
    normalization="..."
    source="..."
    type="..."
    type-column="..."
    prefix="..."
    suffix="..."
    first-synonym="..."
    canonical="..."
    label="..."
>
    <source>...</source>
    <type>...</type>
    <type-column>...</type-column>
    <prefix>...</prefix>
    <suffix>...<suffix>
    <first-synonym>...</first-synonym>
    <canonical>...</canonical>
    <label>...</label>
    <property name="...">...</property>
</sorted-horizontal>
```

<a name="284-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="293-source" />

### `source` (mandatory)

The horizontal tabular file containing the terms.
This property can be set either as an attribute or as a sub-element.

<a name="300-type-and-type-column" />

### `type` and `type-column` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
These properties can be set either as an attribute or as a sub-element.

It is mandatory to set one of the two properties.

If `type` is set, then all labels are of the same type.
Otherwise each label is of type the value of the column specified by `type-column`.

<a name="313-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="321-suffix" />

### `suffix` (optional)

Suffix to add to expanded query terms.
Usually the suffix is used in path expansions to append the separator (*e.g.* `,`).
This property can be set either as an attribute or as a sub-element.

<a name="329-first-synonym" />

### `first-synonym` (optional)

Column that contains the first synonym, the remaining columns until the last are considered as additional synonyms.
By default, the synonym colum is `3`.
This property can be set either as an attribute or as a sub-element.

<a name="337-canonical" />

### `canonical` (optional)

Column that contains the canonical form (identifier).
By default, the synonym colum is `1`.
This property can be set either as an attribute or as a sub-element.

<a name="345-label" />

### `label` (optional)

Column that contains the label.
By default, the synonym colum is `2`.
This property can be set either as an attribute or as a sub-element.

<a name="353-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.
