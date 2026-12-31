# Verification and comparison

[The adverse test](failure.md) concerns only [the fixed control, sections 1 and 3](https://github.com/amcnamara/research-complexity/blob/838e8edcaf69575fd5b0c04c9acc4dd84edf111e/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md). It is an author result. No external compilation theorem or complexity assumption is used.

## Replay

From the checkout root with Lean and Mathlib v4.19.0 (Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout) run

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-construct
python3 -B "$d/replay.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Fade.lean"
)
```

**Finite evidence.** [replay.py](replay.py) passed on all 508 words over lengths 2 through 8. It uses price numerators over $`60\cdot32D_n^2`$, checks the true winner set and all mask readings at $`60t\in\{60,30,21,20,19,15,12,6,0\}`$ and at the transition with the additional step $`h=1/60`$. It checks both prefix signs at zero tag prices. The table reports the signed error $`F-h_{U_n}`$ at the negative unit prefix endpoint.

| $n$ | $`D_n`$ | $k$ | Buckets | Error |
|---|---|---|---|---|
| 2 | 87 | 2 | 28 | $-1$ |
| 3 | 522 | 2 | 129 | $-2$ |
| 4 | 2210 | 4 | 440 | $-2$ |
| 5 | 6981 | 4 | 1161 | $-3$ |
| 6 | 18109 | 4 | 2584 | $-4$ |
| 7 | 40964 | 4 | 5117 | $-5$ |
| 8 | 82890 | 8 | 9206 | $-5$ |

For fractional readings the replay checks the upper bound for **each possible starting member**, using the forced prefix and the lower bound on retained true features. The source does not prescribe a unique gate layout. The test needs no such choice and makes no claim of exact intermediate scores. It does not generate lifts.

**Formal coverage.** [Fade.lean](Fade.lean) checks real inequalities. `constant`, `reading`, `complement`, `meet` and `join` show closure of the change bound. `forced` proves the equality of a switching prefix bit with the common reading. `high`, `transition` and `boundary` check the read thresholds and the $4h$ displacement. `noExtra` checks the one-sided inequality for a perturbed slot assuming sign and clip slack. `nearLoss` and `farLoss` bound complete sums of clips under the stated endpoint, price and change hypotheses.

`faceSlope` checks the finite maximizing-vertex argument without a fixed optimizer. For a point $`x\in R^w`$ take the vertices of $`U_n+Q`$, center scores $p$, directional scores $v$, center maximum $`m=h_R(w)=h_{U_n+Q}(w)`$ and slope $`z=v(x)`$. Local domination supplies the step inequalities. The conclusion gives a vertex winning at the center whose slope is at least $z$. Along the strict direction at the transition use $`z=v(x)+4d`$. This proves the required comparison for every such $x$. The output of `#print axioms` for all 13 statements uses only `propext`, `Classical.choice` and `Quot.sound`. Encoding, endpoint interpretation, continuity, applying the inequalities to the graph, convex separation and identification of the translated witnesses are hand arguments.

## Prior work and costs

* Eppstein, Goodrich and Hirschberg, [SIAM J. Comput. 36 (2007), Lemma 1 and Theorem 1](https://ics.uci.edu/~dhirschb/pubs/cgta.pdf#page=3), also [arXiv v1, May 2005](https://arxiv.org/abs/cs/0505048v1), give the residue exclusion principle and an asymptotic test count $`O(k^2\log^2 N/(\log k+\log\log N))`$. For $`N=2^n`$ and $`n/2\lt k\le n`$ this gives $`O(n^4/\log n)`$ binary tests. Their observations are actual group responses. The fixed hull uses $`n^2+1`$ primes, $`\sum_p p=O(n^4\log(n+1))`$ buckets and $n+1$ tag coordinates per bucket. At a zero-tag price the readout has lost the responses even though private coordinates still exist.
* Maksimenko, [2013 original and 2014 translation](https://www.mathnet.ru/php/archive.phtml?jrnid=fpm&option_lang=eng&paperid=1501&wshow=paper), [author text, Lemma 1 and Theorems 5–6](https://www.researchgate.net/publication/264204903_k-neighborly_faces_of_the_Boolean_quadric_polytopes), gives neighborliness at least $`p+\lfloor p/2\rfloor`$ for Boolean power degree $p$. Invoking that sufficient bound at order $k$ on $n$ bits needs $`p\ge\lceil 2k/3\rceil`$, hence exponentially many monomial coordinates $`\sum_{i=1}^p\binom ni`$. This comparison concerns the stated sufficient bound only. The separate face embedding and fixed-order corollary give no shared inequality count for the two support terms here.

The counterexample is independent of both comparisons. The tagged display has $`D_n=n(n+1)/2+(n+1)\sum_p p=O(n^5\log(n+1))`$ coordinates. For the sampled rational prices $`O(D_n\log D_n)`$ bits suffice in dense form. General eligible prices are real. The published polynomial cost concerns the canonical neighborhoods. Neither the number of tests nor the number of coordinates charges physical inequalities once across a redesigned pair. The first missing implication would have to force a comparable loss for arbitrary low-cost pairs despite their freedom to change both supports. The unrestricted [construction obligation](../../../../../../OBLIGATIONS.md) stays open.

**Priority open.** Program and cumulative semantic searches for the canonical decoder and unused tags, a Boolean quadric literature search and offline title and citation checks were compared with the primary texts. Local coverage included S2AG CS of 10 November 2026, arXiv 316 with changes through 29 December 2026 and July 2026 Crossref links. The group testing preprint and journal DOI `10.1137/050631847` shared a record with sparse outgoing links. The neighborliness DOI `10.1007/s10958-014-2171-x` lacked a resolved corpus ID in the bulk citation lookup despite title matches in updates. Older references and edition coverage are incomplete. No priority or independent review verdict follows.
