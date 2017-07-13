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

Path to the *AlvisIR* index directory. If the path is relative, it will be resolved from the directory where the search configuration file was read.