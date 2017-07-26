## Table of Contents

> * [File structure](#File-structure-1)
> * [`alvisir-search`](#alvisir-search-1)
> * [`alternate-stylesheet`](#alternate-stylesheet-1)
> * [`extra-css`](#extra-css-1)
> * [`display-params`](#display-params-1)
>   * [`logo-png-path`](#logo-png-path-1)
>   * [`background-jgp-path`](#background-jgp-path-1)
>   * [`background-left-jgp-path`](#background-left-jgp-path-1)
>   * [`background-right-jgp-path`](#background-right-jgp-path-1)
>   * [`cheatsheet-html-path`](#cheatsheet-html-path-1)
>   * [`title`](#title-1)
>   * [`copyright-owner`](#copyright-owner-1)
>   * [`copyright-years`](#copyright-years-1)
>   * [`about-url`](#about-url-1)
>   * [`search-button-text`](#search-button-text-1)
>   * [`onto-names`](#onto-names-1)
>   * [`subpaths-header`](#subpaths-header-1)
>   * [`synonyms-header`](#synonyms-header-1)
>   * [`title-field`](#title-field-1)
>   * [`title-url-prefix`](#title-url-prefix-1)
>   * [`title-url-field`](#title-url-field-1)
>   * [`doc-field_N-header`](#doc-field_N-header-1)
>   * [`doc-field_N`](#doc-field_N-1)
>   * [`outlink_N-image`](#outlink_N-image-1)
>   * [`outlink_N-hint`](#outlink_N-hint-1)
>   * [`outlink_N-url-prefix`](#outlink_N-url-prefix-1)
>   * [`outlink_N-url-field`](#outlink_N-url-field-1)
>   * [`doc-score-header`](#doc-score-header-1)
> * [`resources`](#resources-1)
>   * [`ontology`](#ontology-1)
</toc>


<a name="File-structure-1" />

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


<a name="alvisir-search-1" />

## `alvisir-search` (mandatory)

Specify the [[Search configuration]] file.

If the value is a relative path, then it will be resolved from the directory where this Web UI configuration file was found.


<a name="alternate-stylesheet-1" />

## `alternate-stylesheet`

Use the specified XSLT file as the stylesheet instead of the default one.


<a name="extra-css-1" />

## `extra-css`

Use the specified CSS file as additional CSS rules.


<a name="display-params-1" />

## `display-params`

Display parameters set display details.


<a name="logo-png-path-1" />

### `logo-png-path`

The logo file.
This file should be a 293x120 PNG image.


<a name="background-jgp-path-1" />

### `background-jgp-path`

Middle background file.
This file should be a 8x201 JPEG image.


<a name="background-left-jgp-path-1" />

### `background-left-jgp-path`

Left background file.
This file should be a 417x201 JPEG image.


<a name="background-right-jgp-path-1" />

### `background-right-jgp-path`

Right background file.
This file should be a 1181x201 JPEG image.


<a name="cheatsheet-html-path-1" />

### `cheatsheet-html-path`

Cheat sheet contents.
This file must be an HTML file with a single `div` element.


<a name="title-1" />

### `title`

Page title of the search engine page.


<a name="copyright-owner-1" />

### `copyright-owner`

Copyright owner.


<a name="copyright-years-1" />

### `copyright-years`

Copyright years.


<a name="about-url-1" />

### `about-url`

Copyright link URL.


<a name="search-button-text-1" />

### `search-button-text`

Search button text.


<a name="onto-names-1" />

### `onto-names`

Names of ontologies separated by commas.


<a name="subpaths-header-1" />

### `subpaths-header`

Title of the explanation sub-paths list.


<a name="synonyms-header-1" />

### `synonyms-header`

Title of the explanation synonyms list.


<a name="title-field-1" />

### `title-field`

Field to extract for the response document title.


<a name="title-url-prefix-1" />

### `title-url-prefix`

Prefix of the URL of the response document link.


<a name="title-url-field-1" />

### `title-url-field`

Field to extract for the suffix of the URL of the response document link.


<a name="doc-field_N-header-1" />

### `doc-field_N-header`

Header of the response document N<sup>th</sup> field slot.


<a name="doc-field_N-1" />

### `doc-field_N`

Field to extract for the response document N<sup>th</sup> field slot.

The slots are presented as such:

1. Authors
2. Publication year
3. Source (journal)
4. Abstract or body
5. Abstract or body


<a name="outlink_N-image-1" />

### `outlink_N-image`

Icon for the N<sup>th</sup> link of the response document.


<a name="outlink_N-hint-1" />

### `outlink_N-hint`

Tool tip contents for the N<sup>th</sup> link of the response document.


<a name="outlink_N-url-prefix-1" />

### `outlink_N-url-prefix`

URL prefix for the N<sup>th</sup> link of the response document.


<a name="outlink_N-url-field-1" />

### `outlink_N-url-field`

Field to extract for the URL suffix for the N<sup>th</sup> link of the response document.


<a name="doc-score-header-1" />

### `doc-score-header`

Header for the response document relevance score.


<a name="resources-1" />

## `resources`


<a name="ontology-1" />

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
