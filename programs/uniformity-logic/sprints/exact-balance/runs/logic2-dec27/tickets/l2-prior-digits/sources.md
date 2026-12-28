# Source ledger and replay

PRIOR · [Comparison](comparison.md) · [Accuracy](accuracy.md) · [Boundary transfer](reuse.md)

The starting revision was `da44cb0dc116c8fac734ec4d0cdef8a692f3b3a9`. The assigned comparisons are [the free digit count](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) and [the changed coefficient](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md). Their published ticket directories agreed with those versions at handback preparation. I followed the linked mass, path and timer records, checked the [sprint screen](../../../../LITERATURE.md) and [search log](../../../../SEARCH.md) and searched the program and cumulative records by operation. This is a literature and applicability check. The two candidates retain their own verification requirements.

## Evidence by version

* For entropy I used the [2010 Annals article](https://doi.org/10.4007/annals.2010.171.2011) and the [published Marcus–Pavlov text](https://personal.math.ubc.ca/~marcus/pubs_electronic/Marcus_Pavlov_pub.pdf#page=30), comparing Theorems 7.2 and 8.1 with [v1](https://arxiv.org/pdf/1009.3063v1). The sources agree on the decisive hypotheses. Related results were located through incoming citations, including [Callard–Vanier](https://doi.org/10.4230/LIPIcs.ICALP.2021.122) and [Adams et al.](https://doi.org/10.1007/s10955-015-1433-4). For the latter use the theorem number of v1. For finite approximation I used [Chen et al., v2](https://arxiv.org/pdf/2410.23225v2) ([FOCS record](https://doi.org/10.1109/FOCS63196.2025.00036)), [Li–Yang, v3](https://arxiv.org/pdf/2609.12352v3) and its citing [Yin–Zhang, v1](https://arxiv.org/pdf/2611.41741v1).
* For arithmetic tiles compare the [1996 Kari text](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf) with the [Culik record](https://doi.org/10.1016/S0012-365X(96)00118-5). The 13-tile conventions discussed here are those of [Siefken, v2](https://arxiv.org/pdf/1410.1572v2) ([journal](https://doi.org/10.1017/etds.2015.118)), [Durand et al., v2](https://arxiv.org/pdf/1312.4126v2) ([conference](https://doi.org/10.1007/978-3-319-09698-8_15), [journal](https://doi.org/10.1016/j.tcs.2016.12.013)) and the comparison in [Labbé, v3](https://arxiv.org/pdf/2403.03197v3) ([journal](https://doi.org/10.1017/fms.2025.10098)). The two Canfora–Cedeño manuscripts linked in [the dictionary](comparison.md#an-exact-match-to-the-open-wang-statistic) were read for the finite variable, the numerical procedure and its output.
* For backgrounds, [Jeandel–Vanier, 2009, p. 12](https://arxiv.org/pdf/0909.3997v1#page=12) synchronize squares. The counting argument used here is the later [2013 v1, §5](https://arxiv.org/pdf/1303.2462v1#page=18). I inspected Figure 14 and the two Richard presentations linked in [the transfer](reuse.md), including the origin and the change to time coordinates. The independent evidence for the regular axes is in the texts accompanying the figures. I rely on those texts for the Kari ingredient. I did not verify the 1992 original or extract a complete machine-readable inventory from the simplified drawings. An attempted HAL retrieval of the Le Gloannec–Ollinger comparison timed out. No implication relies on it.
* For counting I compared the [PODS author text](https://homes.cs.washington.edu/~beame/papers/symm-count-pods.pdf#page=7) ([publication](https://doi.org/10.1145/2745754.2745760)) to [v3](https://arxiv.org/pdf/1412.1505v3#page=7) for the two lemmas. I used [Goldsmith et al., v1](https://arxiv.org/pdf/cs/9809002v1) ([publication](https://doi.org/10.1006/inco.1999.2810)) for the different tally quantifiers. The [Chen–Xie version record](https://arxiv.org/abs/2610.42063) lists v1 on 30 October and v2 on 2 November 2026. Both include the tableau and final quotient results. All detailed locators here use v2. The deduction for a unary side depends on their stated path simulation and remainder bounds and the **particular** linear-length map. Their full preprint was not independently verified.

## Discovery and limits

The local index reported the 10 November 2026 Semantic Scholar CS v2 snapshot with CS-to-CS edges from citing year 2020, July 2026 Crossref matches and arXiv 316 with updates through 25 December 2026. Program vectors were available. The historical and DOI shards reported stale vectors and fell back to lexical search. The search included free digit counts, strong spatial mixing, period lattices, deterministic borders, unary path counts and open square tilings. Web queries included primary versions, related terminology, earlier proofs and correction searches. Representative commands from the checkout follow.

```sh
python3 -B graph/ontology.py scholar status
for term in 'Kari Culik entropy' 'deterministic aperiodic' 'counting periodic points' 'Filling curves constructed' 'counting square tilings' 'strong spatial mixing' 'unary path count'
do
  python3 -B graph/ontology.py search "$term" --semantic --source all --limit 5
done
python3 -B graph/ontology.py scholar find 'tilings entropy' --titles --limit 24
python3 -B graph/ontology.py scholar find 'Filling curves constructed' --titles --limit 6
for id in arxiv:math/0703206 arxiv:1009.3063 arxiv:1508.06590 arxiv:0905.2419 arxiv:0909.3997 arxiv:1303.2462 arxiv:1312.4126 arxiv:1410.1572 arxiv:1412.1505 arxiv:cs/9809002 arxiv:2403.03197 arxiv:2410.23225 arxiv:2507.13268 arxiv:2601.18968 arxiv:2605.03391 arxiv:2606.24693 arxiv:2609.12352 arxiv:2610.42063 arxiv:2611.41741 \
  doi:10.4007/annals.2010.171.2011 doi:10.1017/S0143385711000824 doi:10.1007/s10955-015-1433-4 doi:10.4230/lipics.icalp.2021.122 doi:10.1109/focs63196.2025.00036 \
  'doi:10.1016/0012-365X(95)00120-L' 'doi:10.1016/S0012-365X(96)00118-5' doi:10.1017/etds.2015.118 doi:10.1007/978-3-319-09698-8_15 doi:10.1016/j.tcs.2016.12.013 doi:10.1017/fms.2025.10098 doi:10.1016/j.physa.2025.131187 \
  doi:10.1017/etds.2013.60 doi:10.1137/0221036 doi:10.1007/s000390050090 doi:10.1007/978-3-642-30870-3_47 doi:10.1007/s00236-020-00390-7 doi:10.4230/LIPIcs.STACS.2017.54 doi:10.1007/978-3-319-58631-1_13 \
  doi:10.1006/inco.1999.2810 doi:10.1145/2745754.2745760 doi:10.4086/toc.2013.v009a002
do
  python3 -B graph/ontology.py scholar cite "$id" --direction both --all
done
```

I screened returned metadata for relevant claims, with targeted primary reading. Retrieving all local edges does not imply reading every paper. The shared refresh on 28 December returned incoming OpenAlex lists for Marcus–Pavlov, Jeandel–Vanier and Beame et al., but no outgoing lists there. One OpenAlex lookup for Hochman–Meyerovitch failed authorization. Semantic Scholar supplied an incoming list for it and both directions for Chen–Xie and Li–Yang, then rate limits curtailed other refreshes. Several printed identifiers had no separate local match or no local edges, including gaps on Siefken, the entropy journal version and the Richard chapter. The searches did not establish a superseding correction. Full edition reconciliation, comprehensive citation coverage and priority remain open.

## Local verification

From the repository root run the [arithmetic checks](accuracy.md#checks-and-limits), [recoding checks](reuse.md#reproduction) and the following.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-digits
python3 -B "$here/wang.py"
node graph/github_math.cjs "$here/"*.md
node --test graph/test_markdown_math.cjs
```

The only formal claims are the five named lemmas reported in the two companion records. In particular [the loss for globally occurring patterns](comparison.md#how-much-the-plane-language-can-miss) is an elementary counting argument with finite checks, and the unary consequences use the source hypotheses. The original count algorithm, unrestricted size decision and independent review remain separate questions.
