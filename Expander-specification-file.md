## Table of Contents

> * [Intro](#0-Intro)
> * [Compound](#15-Compound)
> * [OBO resource](#34-OBO-resource)
>   * [`normalization`](#51-normalization)
>   * [`source`](#58-source)
>   * [`type`](#63-type)
>   * [`prefix`](#69-prefix)
>   * [`property`](#75-property)
>   * [`json-property`](#80-json-property)
> * [Sorted vertical resource](#86-Sorted-vertical-resource)
>   * [`normalization`](#119-normalization)
>   * [`source`](#126-source)
>   * [`type` and `type-column`](#131-type-and-type-column)
>   * [`prefix`](#142-prefix)
>   * [`suffix`](#148-suffix)
>   * [`synonym`](#154-synonym)
>   * [`canonical`](#160-canonical)
>   * [`label`](#166-label)
>   * [`property`](#172-property)
> * [Horizontal resource](#177-Horizontal-resource)
>   * [`normalization`](#208-normalization)
>   * [`source`](#215-source)
>   * [`type` and `type-column`](#220-type-and-type-column)
>   * [`prefix`](#231-prefix)
>   * [`suffix`](#237-suffix)
>   * [`first-synonym`](#243-first-synonym)
>   * [`canonical`](#249-canonical)
>   * [`label`](#255-label)
>   * [`property`](#261-property)
</toc>

<a name="0-Intro" />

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

<a name="15-Compound" />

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

<a name="34-OBO-resource" />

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

<a name="51-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="58-source" />

### `source` (mandatory)

The OBO file containing the ontology.
This property can be set either as an attribute or as a sub-element.

<a name="63-type" />

### `type` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
This property can be set either as an attribute or as a sub-element.

<a name="69-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="75-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.

<a name="80-json-property" />

### `json-property` (optional)

Store the ontology sub-tree `root-id` in JSON format as a property.
The contents of the element is the property name.
This property can be referenced in the [Web UI configuration](XXX).

<a name="86-Sorted-vertical-resource" />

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

<a name="119-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="126-source" />

### `source` (mandatory)

The sorted vertical tabular file containing the terms.
This property can be set either as an attribute or as a sub-element.

<a name="131-type-and-type-column" />

### `type` and `type-column` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
These properties can be set either as an attribute or as a sub-element.

It is mandatory to set one of the two properties.

If `type` is set, then all labels are of the same type.
Otherwise each label is of type the value of the column specified by `type-column`.

<a name="142-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="148-suffix" />

### `suffix` (optional)

Suffix to add to expanded query terms.
Usually the suffix is used in path expansions to append the separator (*e.g.* `,`).
This property can be set either as an attribute or as a sub-element.

<a name="154-synonym" />

### `synonym` (optional)

Column that contains the synonym.
By default, the synonym colum is `0`.
This property can be set either as an attribute or as a sub-element.

<a name="160-canonical" />

### `canonical` (optional)

Column that contains the canonical form (identifier).
By default, the synonym colum is `1`.
This property can be set either as an attribute or as a sub-element.

<a name="166-label" />

### `label` (optional)

Column that contains the label.
By default, the synonym colum is `2`.
This property can be set either as an attribute or as a sub-element.

<a name="172-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.

<a name="177-Horizontal-resource" />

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

<a name="208-normalization" />

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

<a name="215-source" />

### `source` (mandatory)

The horizontal tabular file containing the terms.
This property can be set either as an attribute or as a sub-element.

<a name="220-type-and-type-column" />

### `type` and `type-column` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
These properties can be set either as an attribute or as a sub-element.

It is mandatory to set one of the two properties.

If `type` is set, then all labels are of the same type.
Otherwise each label is of type the value of the column specified by `type-column`.

<a name="231-prefix" />

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

<a name="237-suffix" />

### `suffix` (optional)

Suffix to add to expanded query terms.
Usually the suffix is used in path expansions to append the separator (*e.g.* `,`).
This property can be set either as an attribute or as a sub-element.

<a name="243-first-synonym" />

### `first-synonym` (optional)

Column that contains the first synonym, the remaining columns until the last are considered as additional synonyms.
By default, the synonym colum is `3`.
This property can be set either as an attribute or as a sub-element.

<a name="249-canonical" />

### `canonical` (optional)

Column that contains the canonical form (identifier).
By default, the synonym colum is `1`.
This property can be set either as an attribute or as a sub-element.

<a name="255-label" />

### `label` (optional)

Column that contains the label.
By default, the synonym colum is `2`.
This property can be set either as an attribute or as a sub-element.

<a name="261-property" />

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.
