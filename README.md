# korp-cqp-tree
A tree query translation plugin for Korp, based on [CQP/Tree](https://github.com/Niklas-Deworetzki/cqp-tree/i).

This plugin translates tree patterns expressed in [Grew-match](https://grew.fr/grew_match/help/), [depsearch](https://orodja.cjvt.si/drevesnik/help/en/), [deptreepy](https://github.com/GrammaticalFramework/deptreepy) and more into sequential CQL queries for Korp.
This allows searching for syntactic patterns in dependency-annotated corpora.

For instance, the Grew-style pattern describing ditransitive predicates

```
pattern {
    verb[pos=VB];
    verb -[OO]-> obj;
    verb -[IO]-> iobj;
}
```

is translated to


```
(a:[(deprel = "OO")] []* b:[(deprel = "IO")] []* c:[(pos = "VB") & a.dephead = ref & b.dephead = ref]) | (a:[(deprel = "OO")] []* c:[(pos = "VB") & a.dephead = ref] []* b:[(deprel = "IO") & dephead = c.ref]) | (b:[(deprel = "IO")] []* a:[(deprel = "OO")] []* c:[(pos = "VB") & a.dephead = ref & b.dephead = ref]) | (b:[(deprel = "IO")] []* c:[(pos = "VB") & b.dephead = ref] []* a:[(deprel = "OO") & dephead = c.ref]) | (c:[(pos = "VB")] []* a:[(deprel = "OO") & dephead = c.ref] []* b:[(deprel = "IO") & dephead = c.ref]) | (c:[(pos = "VB")] []* b:[(deprel = "IO") & dephead = c.ref] []* a:[(deprel = "OO") & dephead = c.ref])
```

which can be run on most corpora available through Korp (matches on the Dagens Arena corpus, for example, can be inspected [here](https://spraakbanken.gu.se/korp/#search_tab=2&search=cqp%7C%28a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref+%26+b.dephead+%3D+ref%5D%29+%7C+%28a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref+%26+b.dephead+%3D+ref%5D%29+%7C+%28b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+b.dephead+%3D+ref%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28c%3A%5B%28pos+%3D+%22VB%22%29%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28c%3A%5B%28pos+%3D+%22VB%22%29%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D%29&corpus=da&cqp=%28a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref+%26+b.dephead+%3D+ref%5D%29+%7C+%28a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+a.dephead+%3D+ref+%26+b.dephead+%3D+ref%5D%29+%7C+%28b%3A%5B%28deprel+%3D+%22IO%22%29%5D+%5B%5D*+c%3A%5B%28pos+%3D+%22VB%22%29+%26+b.dephead+%3D+ref%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28c%3A%5B%28pos+%3D+%22VB%22%29%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D%29+%7C+%28c%3A%5B%28pos+%3D+%22VB%22%29%5D+%5B%5D*+b%3A%5B%28deprel+%3D+%22IO%22%29+%26+dephead+%3D+c.ref%5D+%5B%5D*+a%3A%5B%28deprel+%3D+%22OO%22%29+%26+dephead+%3D+c.ref%5D%29)).

More information about CQP/Tree's features, inner workings and limitation is available in [Niklas Deworetzki and Arianna Masciolini. _Syntactic Sugar for Syntactic Queries: Sequential Representations for Dependency Queries_ (LREC 2026)](https://doi.org/10.63317/2vfu2ssa33us). 
If you use this tool in your research, you are welcome to cite this paper.
