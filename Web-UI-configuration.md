## Table of Contents

> * [File structure](#36-File-structure)
> * [`alvisir-search`](#61-alvisir-search)
> * [`alternate-stylesheet`](#69-alternate-stylesheet)
> * [`extra-css`](#75-extra-css)
> * [`display-params`](#81-display-params)
>   * [`logo-png-path`](#87-logo-png-path)
>   * [`background-jgp-path`](#94-background-jgp-path)
>   * [`background-left-jgp-path`](#101-background-left-jgp-path)
>   * [`background-right-jgp-path`](#108-background-right-jgp-path)
>   * [`cheatsheet-html-path`](#115-cheatsheet-html-path)
>   * [`title`](#122-title)
>   * [`copyright-owner`](#128-copyright-owner)
>   * [`copyright-years`](#134-copyright-years)
>   * [`about-url`](#140-about-url)
>   * [`search-button-text`](#146-search-button-text)
>   * [`onto-names`](#152-onto-names)
>   * [`subpaths-header`](#158-subpaths-header)
>   * [`synonyms-header`](#164-synonyms-header)
>   * [`title-field`](#170-title-field)
>   * [`title-url-prefix`](#176-title-url-prefix)
>   * [`title-url-field`](#182-title-url-field)
>   * [`doc-field_N-header`](#188-doc-field_N-header)
>   * [`doc-field_N`](#194-doc-field_N)
>   * [`outlink_N-image`](#208-outlink_N-image)
>   * [`outlink_N-hint`](#214-outlink_N-hint)
>   * [`outlink_N-url-prefix`](#220-outlink_N-url-prefix)
>   * [`outlink_N-url-field`](#226-outlink_N-url-field)
>   * [`doc-score-header`](#232-doc-score-header)
> * [`resources`](#238-resources)
>   * [`ontology`](#242-ontology)
</toc>

<a name="36-File-structure" />

## File structure

```xml
<alvisir-ui-config>

    <alvisir-search filepath="SEARCH.xml" />

    <alternate-stylesheet filepath="STYLE.xslt" />

    <extra-css filepath="STYLE.css" />

    <display-params>
        <param name="..." value="..."/>
        ...
    </display-params>

    <resources>
        <ontology name="..." filepath="ONTO.json" />
        ...
    </resources>
</alvisir-ui-config>
```

<a name="61-alvisir-search" />

## `alvisir-search` (mandatory)

Specify the [[Search configuration]] file.

If the value is a relative path, then it will be resolved from the directory where this Web UI configuration file was found.

<a name="69-alternate-stylesheet" />

## `alternate-stylesheet`

Use the specified XSLT file as the stylesheet instead of the default one.

<a name="75-extra-css" />

## `extra-css`

Use the specified CSS file as additional CSS rules.

<a name="81-display-params" />

## `display-params`

Display parameters set display details.

<a name="87-logo-png-path" />

### `logo-png-path`

The logo file.
This file should be a 293x120 PNG image.

<a name="94-background-jgp-path" />

### `background-jgp-path`

Middle background file.
This file should be a 8x201 JPEG image.

<a name="101-background-left-jgp-path" />

### `background-left-jgp-path`

Left background file.
This file should be a 417x201 JPEG image.

<a name="108-background-right-jgp-path" />

### `background-right-jgp-path`

Right background file.
This file should be a 1181x201 JPEG image.

<a name="115-cheatsheet-html-path" />

### `cheatsheet-html-path`

Cheat sheet contents.
This file must be an HTML file with a single `div` element.

<a name="122-title" />

### `title`

Page title of the search engine page.

<a name="128-copyright-owner" />

### `copyright-owner`

Copyright owner.

<a name="134-copyright-years" />

### `copyright-years`

Copyright years.

<a name="140-about-url" />

### `about-url`

Copyright link URL.

<a name="146-search-button-text" />

### `search-button-text`

Search button text.

<a name="152-onto-names" />

### `onto-names`

Names of ontologies separated by commas.

<a name="158-subpaths-header" />

### `subpaths-header`

Title of the explanation sub-paths list.

<a name="164-synonyms-header" />

### `synonyms-header`

Title of the explanation synonyms list.

<a name="170-title-field" />

### `title-field`

Field to extract for the response document title.

<a name="176-title-url-prefix" />

### `title-url-prefix`

Prefix of the URL of the response document link.

<a name="182-title-url-field" />

### `title-url-field`

Field to extract for the suffix of the URL of the response document link.

<a name="188-doc-field_N-header" />

### `doc-field_N-header`

Header of the response document N<sup>th</sup> field slot.

<a name="194-doc-field_N" />

### `doc-field_N`

Field to extract for the response document N<sup>th</sup> field slot.

The slots are presented as such:

1. Authors
2. Publication year
3. Source (journal)
4. Abstract or body
5. Abstract or body

<a name="208-outlink_N-image" />

### `outlink_N-image`

Icon for the N<sup>th</sup> link of the response document.

<a name="214-outlink_N-hint" />

### `outlink_N-hint`

Tool tip contents for the N<sup>th</sup> link of the response document.

<a name="220-outlink_N-url-prefix" />

### `outlink_N-url-prefix`

URL prefix for the N<sup>th</sup> link of the response document.

<a name="226-outlink_N-url-field" />

### `outlink_N-url-field`

Field to extract for the URL suffix for the N<sup>th</sup> link of the response document.

<a name="232-doc-score-header" />

### `doc-score-header`

Header for the response document relevance score.

<a name="238-resources" />

## `resources`

<a name="242-ontology" />

### `ontology`

```xml
<ontology
    name="NAME"
    filepath="ONTO.json"
/>
```

Declare an ontology displayed as `NAME` whose classes are contained in `ONTO.json`.

If the path is relative, the it will be resolved from the directory where this configuration file was found.

The JSON file contains the class hierarchy.
Each class is represented as a node with the following properties:

```json
{
    "extid": "...",
    "intid": "...",
    "name": "...",
    "syns": [
        "...",
        "...",
    ],
    "descendantnb" : 42,
    "sublevelnb" : 13,
    "children": [
        {  },
        {  },
    ]
}
```

* `extid` and `intid` are external and internal identifiers.
They are usually the same.

* `name` is the name of the class, its prefered label.

* `syns` is an array containing all the alternate labels for the class.

* `descendantnb` is the number of descendants of this class; a leaf class has a value equal to zero.

* `sublevelnb` is the number of descendant levels, the maximum depth; a leaf class has a value equal to zero; the value must be one unit below the class parent's value.

* `children` is an array containing the nodes representing each chlid (direct subclass) class.

If your initial ontology is expressed in OBO format, then you might use a dedicated script from the *[obo-utils](https://github.com/Bibliome/obo-utils)* repository:

```bash
obo2json.py --root ROOT_ID ONOT.obo >ONTO.json
```
