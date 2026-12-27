# Handback · asymmetric exact reports

**Yes, with absolute constants.** Write $`W(R,b,p)`$ for the worst minimum report length when the supplier has at most $p$ bits. With the contract below, my candidate result is

```math
\frac{b^2R}{65536(p+b)}
\le W(R,b,p)\le
\frac{150b^2R}{p+b},
\qquad R,b\ge1,\quad 0\le p\le b\sqrt R.
```

All three parameters are integers. At $p=0$ the exact value is $bR$. The bounds control the observer's report. Any supplier information needed by the reader must fit in that report.

## Contract and argument

Take the supremum over finite alphabets with nonempty legal domain $`P(x,z)\land Q(y,z)`$. On it the Boolean answer must equal both $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$ with $`|\beta|\le b`$ bits. The triangular length of $P$ is at most $R$. This is the largest number of ordered legal supplier–question pairs for which each earlier supplier misses all later questions. The implementation uses private deterministic messages of fixed lengths with a single decoder $`D(B(A(x),y),z)`$. Public tables and local computation are free.

**[Upper proof](upper.md).** Assign each question to its first legal representative. If a class of surviving suppliers misses questions in $d$ different blocks, append a witness from each touched block after its longest triangular list. The available length drops by at least $d$. This replaces the weight calculation of [the previous ticket](../sb-weight/proof.md) at `ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0`. For $`p\ge b`$ the threshold $`\lceil bR/p\rceil`$ gives at most $`2^p`$ leaves. A terminal code and the repeated leaf number fit the report budget. For $`p\lt b`$ the supplier can remain silent.

**[Lower proof](lower.md).** The cost of naming an entire position can exceed $b$. Instead partition positions by short tags and let each reader set admit at most one position per tag. Two counting arguments yield a family of these sets with both a short maximum triangular list and a question meeting any large projection while avoiding any small set of agreements. Counting unordered empty rectangles avoids a logarithm in the row length. The separate sender transmits a tag and one table entry. Every supplier partition leaves a large projection in some row. There, for any two tables, a question avoiding their agreements forces distinct reports. This works also for unbounded $b$ far below the logarithm of the row length.

**[Controls](controls.md) and [limited overlap](overlap.md).** Ordinary indexing supplies the bounded-word and small-parameter cases. Naming the full position works for sufficiently large $b$. If each question tests just one designated bit of the separate word, a common supplier message for a one-bit problem gives an upper bound of $`150bR/(p+1)`$ for $`p\le\sqrt R`$. A separate argument rules out combining many small, lightly overlapping pieces to attain the target when $`p=b`$ grows. Neither restriction is imposed on the theorem.

**[Comparison](comparison.md).** The parameter is the semi-ladder index of the complement. Binary inner product gives triangular length $d$ and fractional cover weight $`2^d-1`$. The question family uses list disjunctness together with the extra tag and triangle conditions. These connections distinguish the incidence problem from the cost of two compatible messages.

## Evidence for review

The following files all occur together at `062d83ef48ed09222eefc44e817fa6837c2276a1`. The three main arguments first appeared at the listed revisions.

| Argument | Revision | SHA-256 |
|---|---|---|
| Upper | `44b91ca2d061b792be8770886df962bf82ba26a5` | `e15ecc0242ec23aba51ca9d6719a0a6ad88bd2b8ff4caa4b4e1d893e74d034bf` |
| Controls | `c48b4648a717118cb8d7b525cf1260f65c3489b5` | `c4067eff6b1553edcec84def74263101ca6a86dc49005da9715d26f4224071de` |
| Lower | `04bb8f118f2374b5534d0d8e6a9bdc5770a49ee7` | `f5ad161940e1e689bce0192b1f2a9c76aeacbf204fff5367d7c4a502344b0589` |

* [Triangle.lean](Triangle.lean) proves `Triangular.progress` for the actual maximum over lists, given ordered witnesses missed by a child.
* [Hole.lean](Hole.lean) proves `TaggedHole.extract` and `bound`, including distinctness and the rounding of the two unordered sets.
* [Tags.lean](Tags.lean) verifies the separate decoder under tag uniqueness, the triangular bound across rows from the single-row cap, and report injectivity and cardinality for arbitrary message maps given the reach, agreement and first-budget inequalities. The formal bit is a truth condition.

All seven axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The terminal coding lemma, tree accounting, existence of the sampled question family, distance packing, numerical constants, controls and limited-overlap argument remain hand deductions.

[check.py](check.py) verified 60,354 progress inequalities on all nonempty three-by-three relations and 4,096 exact pairs of avoidance and conditional miss probabilities. It tested 384 parameter choices, including 138 with repeated tags, and the inner product rectangle count through dimension four.

The explicit six-position example uses three tags with two positions each. All eight transversals have membership incidence of triangular length four. All 154 projection and avoidance cases passed. Forty-nine affine words modulo seven have at most one agreement per distinct pair. The replay checks 36,456 legal local comparisons and 25,872 common-question witnesses. With two rows and one supplier bit, $`6^2\gt2\cdot4^2`$ forces a large projection. The separate alphabet has 21 tag-entry pairs, compared with 42 full position-entry pairs. The optimal report is six bits since it must distinguish the 49 tables and can send their index.

## Replay and decision

From the repository root with Lean 4.19.0 and the sibling mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for source in Triangle Tags Hole; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$source.lean" || exit 1
 done)
```

**Decision for the supervisor.** Seek independent review of both directions under the stated contract. Priority remains open. The result prices a worst-case fixed observation order with exact answers. It gives no claim about other schedules, bounded error, efficient codebook generation or unrestricted computation.
