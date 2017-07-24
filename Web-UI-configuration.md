## Table of Contents

> * [File structure](#0-File-structure)
> * [`alvisir-search`](#23-alvisir-search)
> * [`alternate-stylesheet`](#29-alternate-stylesheet)
> * [`extra-css`](#33-extra-css)
> * [`display-params`](#37-display-params)
>   * [`logo-png-path`](#41-logo-png-path)
>   * [`background-jgp-path`](#43-background-jgp-path)
>   * [`background-left-jgp-path`](#45-background-left-jgp-path)
>   * [`background-right-jgp-path`](#47-background-right-jgp-path)
>   * [`cheatsheet-html-path`](#49-cheatsheet-html-path)
>   * [`title`](#51-title)
>   * [`copyright-owner`](#53-copyright-owner)
>   * [`copyright-years`](#55-copyright-years)
>   * [`about-url`](#57-about-url)
>   * [`search-button-text`](#59-search-button-text)
>   * [`onto-names`](#61-onto-names)
>   * [`subpaths-header`](#63-subpaths-header)
>   * [`synonyms-header`](#65-synonyms-header)
>   * [`title-field`](#67-title-field)
>   * [`title-url-field`](#69-title-url-field)
>   * [`title-url-prefix`](#71-title-url-prefix)
>   * [`doc-field_N`](#73-doc-field_N)
>   * [`doc-field_N-header`](#75-doc-field_N-header)
>   * [`outlink_N-image`](#77-outlink_N-image)
>   * [`outlink_N-hint`](#79-outlink_N-hint)
>   * [`outlink_N-url-field`](#81-outlink_N-url-field)
>   * [`outlink_N-url-prefix`](#83-outlink_N-url-prefix)
>   * [`doc-score-header`](#85-doc-score-header)
> * [`resources`](#87-resources)
>   * [`ontology`](#89-ontology)
</toc>

<a name="0-File-structure" />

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

<a name="23-alvisir-search" />

## `alvisir-search` (mandatory)

Specify the [[Search configuration]] file.

If the value is a relative path, then it will be resolved from the directory where this Web UI configuration file was found.

<a name="29-alternate-stylesheet" />

## `alternate-stylesheet` (optional)

Use the specified XSLT file as the stylesheet instead of the default one.

<a name="33-extra-css" />

## `extra-css` (optional)

Use the specified CSS file as additional CSS rules.

<a name="37-display-params" />

## `display-params`

Display parameters set display details.

<a name="41-logo-png-path" />

### `logo-png-path` (optional)

Specify the logo file.
This file should be a 293x120 PNG image.

<a name="43-background-jgp-path" />

### `background-jgp-path`

Specify the middle background file.
This file should be a 8x201 JPEG image.

<a name="45-background-left-jgp-path" />

### `background-left-jgp-path`

Specify the left background file.
This file should be a 417x201 JPEG image.

<a name="47-background-right-jgp-path" />

### `background-right-jgp-path`

Specify the right background file.
This file should be a 1181x201 JPEG image.

<a name="49-cheatsheet-html-path" />

### `cheatsheet-html-path`

<a name="51-title" />

### `title`

<a name="53-copyright-owner" />

### `copyright-owner`

<a name="55-copyright-years" />

### `copyright-years`

<a name="57-about-url" />

### `about-url`

<a name="59-search-button-text" />

### `search-button-text`

<a name="61-onto-names" />

### `onto-names`

<a name="63-subpaths-header" />

### `subpaths-header`

<a name="65-synonyms-header" />

### `synonyms-header`

<a name="67-title-field" />

### `title-field`

<a name="69-title-url-field" />

### `title-url-field`

<a name="71-title-url-prefix" />

### `title-url-prefix`

<a name="73-doc-field_N" />

### `doc-field_N`

<a name="75-doc-field_N-header" />

### `doc-field_N-header`

<a name="77-outlink_N-image" />

### `outlink_N-image`

<a name="79-outlink_N-hint" />

### `outlink_N-hint`

<a name="81-outlink_N-url-field" />

### `outlink_N-url-field`

<a name="83-outlink_N-url-prefix" />

### `outlink_N-url-prefix`

<a name="85-doc-score-header" />

### `doc-score-header`

<a name="87-resources" />

## `resources`

<a name="89-ontology" />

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
]
"descendantnb" : ...,
"sublevelnb" : ...,
"children": [
{ ... },
{ ... },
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
