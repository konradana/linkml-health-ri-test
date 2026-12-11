---
search:
  boost: 5.0
---

# Slot: title 


_Name of the dataset._



<div data-search-exclude markdown="1">



URI: [dcterms:title](http://purl.org/dc/terms/title)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dataset](Dataset.md) | A collection of data, published or curated by a single agent |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [String](String.md) |
| Domain Of | [Dataset](Dataset.md) |
| Slot URI | [dcterms:title](http://purl.org/dc/terms/title) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcterms:title |
| native | ex:title |




## LinkML Source

<details>
```yaml
name: title
description: Name of the dataset.
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcterms:title
domain_of:
- Dataset
range: string
required: true
multivalued: true

```
</details></div>