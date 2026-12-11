---
search:
  boost: 5.0
---

# Slot: identifier 

<div data-search-exclude markdown="1">



URI: [dcterms:identifier](http://purl.org/dc/terms/identifier)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dataset](Dataset.md) | A collection of data, published or curated by a single agent |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Dataset](Dataset.md) |
| Slot URI | [dcterms:identifier](http://purl.org/dc/terms/identifier) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |


### Slot Characteristics

| Property | Value |
| --- | --- |
| Identifier | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcterms:identifier |
| native | ex:identifier |




## LinkML Source

<details>
```yaml
name: identifier
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcterms:identifier
identifier: true
domain_of:
- Dataset
range: uriorcurie
required: true

```
</details></div>