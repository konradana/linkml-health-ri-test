---
search:
  boost: 5.0
---

# Slot: access_url 

<div data-search-exclude markdown="1">



URI: [dcat:accessURL](http://www.w3.org/ns/dcat#accessURL)
<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Distribution](Distribution.md) | A specific representation of a dataset |  no  |






## Properties

### Type and Range

| Property | Value |
| --- | --- |
| Range | [Uriorcurie](Uriorcurie.md) |
| Domain Of | [Distribution](Distribution.md) |
| Slot URI | [dcat:accessURL](http://www.w3.org/ns/dcat#accessURL) |
### Cardinality and Requirements

| Property | Value |
| --- | --- |
| Required | Yes |












## Identifier and Mapping Information





### Schema Source


* from schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcat:accessURL |
| native | ex:access_url |




## LinkML Source

<details>
```yaml
name: access_url
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
rank: 1000
slot_uri: dcat:accessURL
domain_of:
- Distribution
range: uriorcurie
required: true

```
</details></div>