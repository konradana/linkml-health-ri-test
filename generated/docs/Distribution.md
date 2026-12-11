---
search:
  boost: 5.0
---

# Slot: distribution 

<div data-search-exclude markdown="1">



URI: [dcat:distribution](http://www.w3.org/ns/dcat#distribution)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dataset](Dataset.md) | A collection of data, published or curated by a single agent |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Distribution](Distribution.md) |
| Domain Of | [Dataset](Dataset.md) |
| Slot URI | [dcat:distribution](http://www.w3.org/ns/dcat#distribution) |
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
| self | dcat:distribution |
| native | ex:distribution |




## LinkML Source

<details>
```yaml
name: distribution
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcat:distribution
domain_of:
- Dataset
range: Distribution
multivalued: true
inlined: true
inlined_as_list: true

```
</details></div>