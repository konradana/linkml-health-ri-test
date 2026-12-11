---
search:
  boost: 5.0
---

# Slot: description 

<div data-search-exclude markdown="1">



URI: [dcterms:description](http://purl.org/dc/terms/description)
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
| Slot URI | [dcterms:description](http://purl.org/dc/terms/description) |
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
| self | dcterms:description |
| native | ex:description |




## LinkML Source

<details>
```yaml
name: description
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcterms:description
domain_of:
- Dataset
range: string
required: true
multivalued: true

```
</details></div>