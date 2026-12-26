# A second obstruction with no bound on simultaneous rank

**HOST · family · candidate.** At the [same dense weights and promises](vectors.md#price-and-promises), arbitrary overlap is allowed both within a clause and across clauses. The following conditions constrain the individual tests, with **no** rank limit on all their rows. Take at most $`n^A`$ CNFs with at most $`n^A`$ clauses altogether, for any fixed $`A\ge1`$. In a clause, OR any list of tests, with literals allowed as well.

Suppose a test reads at most $b$ bits and, after any partial assignment under which it is still possible, has probability at least $`\sigma`$ of being true on independent remaining bits of bias $`\rho`$, uniformly for $`1/64\le\rho\le1/8`$. Use common bounds $`b\ge1`$ and $`0\lt\sigma\le1`$. Then no such cover works when

```math
 b/\sigma\le \zeta_A k/L
 \qquad (1)
```

for a sufficiently small fixed $`\zeta_A\gt0`$. Here $`k/L=\Theta(\ell^{3/2})`$. This already follows from rejection on the single-missing losers.

* **Unrestricted membership sets.** Every possible test on $b$ bits has conditional probability at least $`64^{-b}`$ whenever satisfiable. Thus one may take arbitrary weighted residue tests, arbitrary vector tests or exact subset counts tested against any set of counts on supports of size up to $`\lfloor(3/2-\epsilon)\log_{64}\ell\rfloor`$, for any fixed $`0\lt\epsilon\lt3/2`$. This arity grows. There can be enough independent supports to span all $m$ positions.
* **Periodic subset counts.** Test the count on any chosen subset modulo any positive integer at most a fixed $d$ against any residue set. On these supports the count is available exactly from its value modulo the field size $m$, so this is an allowed single atom. Conditional on any partial assignment, if there are at least $`d-1`$ bits left in the subset, expose all but $`d-1`$ of them. The remaining counts span every residue for the chosen period, and one successful pattern has probability at least $`64^{-(d-1)}`$ for a nonempty membership set. With fewer free bits use any successful pattern when possible. Thus supports of size up to $`\zeta_{A,d} k/L`$ are covered. This includes arbitrary overlapping parity tests.
* The two preceding classes may also be mixed, with the corresponding small constant on periodic tests. In fact (1) may be imposed on each test **separately** using its own size and conditional success bound, as proved below.

No bound on the number of live positions read by one accepting atom is presumed. The argument first controls the entire clause on **every** completion of one exterior assignment.

## From an ordinary path tail to all live completions

Use [the single-exchange draw](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#keeping-two-kinds-of-positions-live). A uniform random polynomial image $S$ and independent uniform $2k$-set $R$ give the live set $`\Lambda=S\cup R`$. It satisfies $`\Pr[J\subseteq\Lambda]\le q^{|J|}`$ up to order $c$, with $`q=3k/m`$. We will fix exactly $`p-k`$ ones outside $`\Lambda`$.

First take a full independent Bernoulli $`\rho`$ word $x$ independent of $`\Lambda`$ and expose its exterior only. Let $T$ be any fixed bit decision tree without repeated queries along a path. Fix $`s\le c`$ and $`W\ge s`$. Suppose $`\Pr[\text{path on } x\text{ uses more than }W\text{ queries}]\le e_0`$. Except with probability at most

```math
 64^s\left(\binom Ws q^s+ e_0\right),
 \qquad (2)
```

every path compatible with the exterior stops by $W$ and queries fewer than $s$ live positions.

Indeed, if some compatible path encounters its $s$-th live query by step $W$, fill the live bits independently at the same bias. The chance to follow its prefix through that query is at least $`64^{-s}`$. Unconditionally the resulting full word is independent of $`\Lambda`$, so the probability of seeing $s$ live positions in the first $W$ queries is at most $`\binom Ws q^s`$ by fixing the full path first. If no such prefix occurs but a compatible path continues beyond $W$, following its first $W$ answers costs probability at least $`64^{-s}`$ as well. This proves (2). Compare [Rossman, Lemma 3.1](https://www.math.utoronto.ca/rossman/criticality-circuits.pdf#page=3) for syntactic tree shrinkage under product restrictions. The prefix argument uses bounded inclusion of the live positions and also covers tails in the original query length.

## Clause trees

For each clause, discard atoms already impossible under the known partial assignment. If none remain, return false. Otherwise choose the first remaining atom and inspect all its still unqueried bits. Return true if it holds and continue on failure. Constants can be removed. This is just an analytical decision tree and can use unlimited computation.

Allow each atom $i$ its own $`b_i,\sigma_i`$ with $`b_i/\sigma_i\le a`$. On each attempt conditional on the previous answers, all unqueried bits are still independent and the failure probability is at most $`1-\sigma_i\le\exp(-b_i/a)`$. Each attempt costs at most $`b_i\le a`$ queries. To continue past $W$ the path must first have failed attempts using more than $`W-a`$ queries. The probability is bounded by

```math
 e_0=\exp(1-W/a).
```

For clarity, distribute probability mass down the failed attempts only, multiplying by $`\exp(j/a)`$ when an attempt reads $j$ new bits. At each node the total mass sent is at most the mass received. Stop a branch the first time its failed attempts exceed $`W-a`$ queries. The resulting total bounds the probability of reaching that stopping set times $`\exp(W/a-1)`$. This accounts for input-dependent choices of the next atom.

## Switch the resulting CNFs

Take $`s=\lceil L\rceil`$, $`W=\lfloor\theta k\rfloor`$ with $`\theta\gt0`$ small enough that $`512qW\le1/4`$ eventually, using $`k^2=O(m)`$. Take $`a=\zeta_A k/L`$ with $`\zeta_A`$ sufficiently small that $`e_0\le 2^{-(A+12)L}`$. Because $`qW=O(1)`$, (2) pays for all $`n^A`$ clauses with failure probability $`2^{-\Omega_A(L)}`$ or less.

Before sampling, truncate each clause tree at $W$ with arbitrary answers at truncated leaves. Express the tree as the conjunction of clauses forbidding the paths to its false leaves, one clause per path. This gives a fixed signed literal CNF for each original term, with literal widths at most $W$. We use this expansion for counting only. On success of (2) for the original clauses it is exact on **every** live completion.

There can be exponentially many false paths in $W$. A union bound paying for these paths in (2) is unnecessary. Each new literal clause unsatisfied by the exterior alone corresponds to a path compatible with that exterior. Thus it contains fewer than $s$ live positions. Every clause queried in the [switching decoder](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#decoding-without-seeing-the-live-set) has this property, since a literal made true by the exterior stays true. The decoder needs the live count only on the queried blocks. Take $`t=\lceil(A+2)L\rceil`$, so $`t+s-1\le c`$. The chance of a path of depth at least $t$ in the switched tree **jointly** with success of the prefix tests is at most

```math
 \sum_{j=t}^{t+s-1}(512 qW)^j
 \le 2\cdot 4^{-t}
```

per term. Here each query has at most $W$ positions in its clause, eight choices of answer, old bit and end flag together, and a factor at most 64 for forcing its literal false. The proof reconstructs the queried positions from the full modified word and advice. It does not condition the inclusion law on prefix success. This is the [partial witness method of Lyu, §5](https://arxiv.org/pdf/2301.10102v1#page=13).

After summing over terms, impose the exact count outside the live set by [the modal comparison](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#exact-count-outside-the-live-set). Each needed bias $`(p-k)/(m-|\Lambda|)`$ lies in the specified interval eventually. The factor at most $`(m+1)^2`$ preserves high probability. We have short trees simultaneously. But the [minimal winner and reserve](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md#an-accepting-path-must-read-many-positions) force depth at least a constant times $k$ in any accepting term on this same restriction, with high probability. This contradicts $`t=o(k)`$.

## What remains possible

For a large support, fixing nearly all the ones needed by a count condition can leave an unlikely final pattern. In particular a test of all ones already has probability $`\rho^b`$ without any fixing. Arbitrary residue membership on a region of size order $`L^2/\ell^2`$ is outside (1). A single parity on such a region has constant conditional success whenever still undetermined, but every exact deterministic tree for it must read the whole region. This also violates the path-tail condition for $`W=\lfloor\theta k\rfloor`$. The [large-support result](vectors.md) can handle many such tests when their **joint** rank is bounded.
