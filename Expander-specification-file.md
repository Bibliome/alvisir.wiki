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

### `normalization` (optional)

Set normalization filters for labels found in this resource.
Normalization filters are described in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#135-Normalization-filters) page.

The default normalization filter is `lowercase,ascii,english-stemming`.

### `source` (mandatory)

The OBO file containing the ontology.
This property can be set either as an attribute or as a sub-element.

### `type` (mandatory)

Type of the expansion.
This type can be referenced in the [Search configuration](https://github.com/Bibliome/alvisir/wiki/Search-configuration#172-Mandatory-fields).
This property can be set either as an attribute or as a sub-element.

### `prefix` (optional)

Prefix to add to expanded query terms.
Usually the prefix takes the form `{entitytype}`.
This property can be set either as an attribute or as a sub-element.

### `property` (optional)

Stores a property in the expander index with the specified name.
Several properties can be stored.

### `json-property` (optional)

Store the ontology sub-tree `root-id` in JSON format as a property.
The contents of the element is the property name.
This property can be referenced in the [Web UI configuration](XXX).

## Sorted vertical resource

Sorted-vertical resources are tab-separated tabular text files, in which each line represents a label.
The label and the identifier are contained each in one specific column.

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