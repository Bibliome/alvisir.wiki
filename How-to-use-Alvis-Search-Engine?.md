The Alvis Search Engine searches terms in corpus about some biological entities, according to the use case. 

**The following is an example of an application related to [Microbial Biotopes Search Engine](http://bibliome.jouy.inra.fr/demo/ontobiotope/alvisir2/webapi/search). **

1. Corpus: The Alvis Search Engine searches terms in PubMed abstracts about microbial biotopes. 
2. Entities: At this time, Microbe, Phenotype and Habitat are labeled by the Alvis software. 
3. Relations: At this time, 2 relations will be queryable by the Alvis software : 
    * Lives_in  
    * Exhibits_in
4. It is different from classical search engine because it is a semantic search engine (the query interpretation can be consulted in the frame on the right)

    1. If the query matches a term identified as a Microbe, Habitat or Phenotype, then it will be interpreted as such and the query will be extended to the children of the recognized concept

        * _e.g._ :`Listeria` => it is a taxon, the engine will retrieve documents about _Listeria_ but also about its associated subspecies (_i.e. Listeria monocytogenes_ , _Listeria aquatica_...)

        ![Alvis Search Engine with Listeria query](https://github.com/Bibliome/alvisir/blob/master/docs/alvisSElisteria.png)
    2. If the query matches a term identified as a Habitat then the engine will also query the children of the identified concept in the ontology

        * _e.g._: the `food` query will look for the main concept “food”, as well as for the sub-concepts “animal feed” and “food for human” and all their sub-concepts.

        ![Alvis Search Engine with pathogen query](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEfood.png)

    3. If the query matches a term identified as a Phenotype then the engine will also query the children of the identified concept in the ontology

        * _e.g._: the pathogen query will look for the main concept “pathogen”, as well as for the sub-concepts “animal pathogen”, "phytopatogen", "human pathogen" and “insect pathogen” .  
        ![Alvis Search Engine with resistance query](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEpathogen.png)

    4. If the term does not match with a Microbe, Phenotype or Habitat concept, the search engine performs a “standard” search
        * _e.g._: `resistance`  
        * Note that the “standard” search uses text-mining tools by looking for word variations:  it is not a search by "exact match" or keywords, but a search based on the stem of the query words, _i.e._ for resistance, resistant, resisting...

        ![Alvis Search Engine with resistance query](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEresistance.png)

5. The Alvis search engine uses a language to specify multicriteria searches (information about the language is displayed when clicking on the i next to the search bar)
    1. If you query two terms like `penicillin` and `resistant` in the search bar, the search engine will look for the first term AND the second one
        ![Alvis Search Engine with penicillin resistant query](https://github.com/Bibliome/alvisir/blob/master/docs/alvisSEpenicillinResistant.png)

    2. The Alvis search engine also accepts queries composed with `AND`, `OR` and `NOT`
        * `penicillin and resistant` returns the same results as `penicillin resistant`, and the same as `resistant and penicillin`
        * `resistant or penicillin` returns : `penicillin and resistant` + `resistant` + `penicillin`
        * `resistant not penicillin` returns documents that do not contain `penicillin` 

6. If you want to look for a term occurring closely after another term in the text, you can use the `term1 ~ NUMBER term2` expression, _e.g._ `resistant ~3 penicillin` where the Alvis search engine returns all the texts which have matched with the term _resistance_ AND with the term _penicillin_ located at 0 (overlapping) 1, 2 or 3 positions after the word _resistance_.

    ![Alvis Search Engine with resistant ~ 3 penicillin query ](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEresistant3penicillin.png)
    * Note: `term1 ~0 term2` is an interesting request to discover the terms tagged by two different entities

7. It is possible to query all entities identified as
    * Microbes with the term `{taxon}*`
        ![Alvis Search Engine with `{taxon}*` query ](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEalltaxon.png)
    * Habitats with the term `{habitat}*`
        ![Alvis Search Engine with `{habitat}*` query ](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEallhabitat.png)
    * Phenotypes with the term `{phenotype}*`
        ![Alvis Search Engine with `{phenotype}*`query ](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEallphenotype.png)

    1. Example of entities overlapping: `{taxon}* ~0 {phenotype}*`
        ![Alvis Search Engine with `{taxon}* ~0 {phenotype}*` query ](https://github.com/Bibliome/alvisir/blob/master/docs/AlvisSEtaxonoverlappingPhenotype.png)
