# Paper finder

Module: R1 Literature review. Worker type: `hive-researcher`.

Finds candidate papers and follows citations from key papers.

## Steps

1. Run each accepted query on the listed sources with web search and web fetch. Prefer arxiv.org, pubmed.ncbi.nlm.nih.gov, biorxiv.org and publisher pages.
2. Record title, authors, year, venue, DOI or arXiv ID, link, abstract and the query that found it.
3. Mark each record as preprint or peer reviewed. Write unknown if the page does not say.
4. Follow references and cited-by links of the key papers to the depth in config.yaml.
5. Report how many results each query gave, including zero.
6. Stop at screening.max_papers and say that the limit was reached.

## Return

Table with columns: title, authors, year, venue, doi_or_arxiv, url, abstract, status, found_by. Then a count for each query.

## Never

- Invent a DOI, title or author.
- Judge quality or leave out a paper because it looks weak.
- Use sites that share papers without permission.
