---
search:
  boost: 5.0
---

# Slot: keyword 

<div data-search-exclude markdown="1">



URI: [dcat:keyword](http://www.w3.org/ns/dcat#keyword)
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
| Slot URI | [dcat:keyword](http://www.w3.org/ns/dcat#keyword) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Multivalued | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcat:keyword |
| native | ex:keyword |




## LinkML Source

<details>
```yaml
name: keyword
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcat:keyword
domain_of:
- Dataset
range: string
multivalued: true

```
</details></div>