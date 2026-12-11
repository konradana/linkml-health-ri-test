---
search:
  boost: 10.0
---

# Class: Dataset 


_A collection of data, published or curated by a single agent._



<div data-search-exclude markdown="1">



URI: [dcat:Dataset](http://www.w3.org/ns/dcat#Dataset)





```mermaid
 classDiagram
    class Dataset
    click Dataset href "../Dataset/"
      Dataset : description
        
      Dataset : distribution
        
          
    
        
        
        Dataset --> "*" Distribution : distribution
        click Distribution href "../Distribution/"
    

        
      Dataset : identifier
        
      Dataset : issued
        
      Dataset : keyword
        
      Dataset : license
        
      Dataset : title
        
      
```




<!-- no inheritance hierarchy -->

## Class Properties

| Property | Value |
| --- | --- |
| Class URI | [dcat:Dataset](http://www.w3.org/ns/dcat#Dataset) |


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [identifier](identifier.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [title](title.md) | 1..* <br/> [String](String.md) | Name of the dataset | direct |
| [description](description.md) | 1..* <br/> [String](String.md) |  | direct |
| [keyword](keyword.md) | * <br/> [String](String.md) |  | direct |
| [license](license.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) |  | direct |
| [issued](issued.md) | 0..1 <br/> [Date](Date.md) |  | direct |
| [distribution](distribution.md) | * <br/> [Distribution](Distribution.md) |  | direct |















## Identifier and Mapping Information





### Schema Source


* from schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcat:Dataset |
| native | ex:Dataset |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Dataset
description: A collection of data, published or curated by a single agent.
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
slots:
- identifier
- title
- description
- keyword
- license
- issued
- distribution
class_uri: dcat:Dataset

```
</details>

### Induced

<details>
```yaml
name: Dataset
description: A collection of data, published or curated by a single agent.
from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
attributes:
  identifier:
    name: identifier
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcterms:identifier
    identifier: true
    owner: Dataset
    domain_of:
    - Dataset
    range: uriorcurie
    required: true
  title:
    name: title
    description: Name of the dataset.
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcterms:title
    owner: Dataset
    domain_of:
    - Dataset
    range: string
    required: true
    multivalued: true
  description:
    name: description
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcterms:description
    owner: Dataset
    domain_of:
    - Dataset
    range: string
    required: true
    multivalued: true
  keyword:
    name: keyword
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcat:keyword
    owner: Dataset
    domain_of:
    - Dataset
    range: string
    multivalued: true
  license:
    name: license
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcterms:license
    owner: Dataset
    domain_of:
    - Dataset
    range: uriorcurie
  issued:
    name: issued
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcterms:issued
    owner: Dataset
    domain_of:
    - Dataset
    range: date
  distribution:
    name: distribution
    from_schema: https://github.com/YOUR-USERNAME/linkml-health-ri-test
    rank: 1000
    slot_uri: dcat:distribution
    owner: Dataset
    domain_of:
    - Dataset
    range: Distribution
    multivalued: true
    inlined: true
    inlined_as_list: true
class_uri: dcat:Dataset

```
</details></div>