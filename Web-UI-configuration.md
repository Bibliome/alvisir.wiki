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

## `alvisir-search` (mandatory)

Specify the [[Search configuration]] file.

If the value is a relative path, then it will be resolved from the directory where this Web UI configuration file was found.

## `alternate-stylesheet` (optional)

Use the specified XSLT file as the stylesheet instead of the default one.

## `extra-css` (optional)

Use the specified CSS file as additional CSS rules.

## `display-params`

Display parameters set display details.

### `logo-png-path`

### `background-jgp-path`

### `background-left-jgp-path`

### `background-right-jgp-path`

### `cheatsheet-html-path`

### `title`

### `copyright-owner`

### `copyright-years`

### `about-url`

### `search-button-text`

### `onto-names`

### `subpaths-header`

### `synonyms-header`

### `title-field`

### `title-url-field`

### `title-url-prefix`

### `doc-field_N`

### `doc-field_N-header`

### `outlink_N-image`

### `outlink_N-hint`

### `outlink_N-url-field`

### `outlink_N-url-prefix`

### `doc-score-header`

## `resources`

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
