This file contains help text for the main languages supported by CQP/Tree (to be used in Korp's frontend).

## About the Grew-match query language

Grew-match queries allow searching for syntactic structure based on dependency relations between words, rather than or in addition to relying on their sequential order.
A typical query describes the characteristics of one or more tokens (words) and the relation(s) between them.

Through a plugin based on the CQP/Tree query translation tool, Korp can convert Grew-match queries into CQP, the query language used for native Korp queries. 


Example (ditransitive predicates): 

```
pattern {
    verb[pos=VB];
    verb -[OO]-> obj;
    verb -[IO]-> iobj;
}
```

Read more:

- [Grew-match tutorial and documentation](https://match.grew.fr/)
- [more information about query translation](https://lrec.elra.info/lrec2026-main-914)


## About the depsearch query language

Depsearch queries allow searching for syntactic structure based on dependency relations between words, rather than relying on their sequential order.
A typical query describes the characteristics of a token (words) and its dependents.

Through a plugin based on the CQP/Tree query translation tool, Korp can convert depsearch queries into CQP, the query language used for native Korp queries. 


Example (ditransitive predicates): 

```
pos=VB >OO _ >IO _
```

Read more:

- [depsearch documentation](https://orodja.cjvt.si/drevesnik/help/en/)
- [more information about query translation](https://lrec.elra.info/lrec2026-main-914)


## About the deptreepy query language

Deptreepy queries allow searching for syntactic structure based on dependency relations between words, rather than relying on their sequential order.
A typical query describes the characteristics of a token (words) and its dependents.

Through a plugin based on the CQP/Tree query translation tool, Korp can convert deptreepy queries into CQP, the query language used for native Korp queries. 


Example (ditransitive predicates): 

```
TREE_ (pos VB) (deprel OO) (deprel IO)
```

Read more:

- [deptreepy examples](https://github.com/GrammaticalFramework/deptreepy/blob/main/examples.sh)
- [more information about query translation](https://lrec.elra.info/lrec2026-main-914)