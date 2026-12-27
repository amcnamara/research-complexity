# Common live inputs for testing every redesign

The counting bounds in [the cut argument](cuts.md) can be strengthened. There are **two fixed uniform distributions**, chosen before the encoder, on which most of the work must be done by ports needing large witnesses at the sampled input itself. A cheap guard change can cross the weight threshold on only a small fraction of either set.

This extends [the common-set argument (7)–(8)](https://github.com/amcnamara/research-complexity/blob/66995a67ec90014b9763ae37f09b6998597a6203/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/patterns.md#the-simultaneous-test). Counting all possible balanced majority assignments directly would lose a factor of order the new input length. We instead find sets for the **outer** arrays with a bound linear in the individual price. We then average over the inner restriction, paying for small trees only on success.

## A variable price for each test

Use [the expansion (3)](pullback.md#input-and-price) and suppose

```math
H=S_0(f)-2s-2\gt0,\qquad
T=1+n\ln(2r),\qquad
2\le h\le r/16 .
```

Call a signal safe on the true side if it vanishes on all live false inputs. Its success is output one on a live true input. On the false side require output one on all live true inputs and count zeros on live false inputs. All safety requirements are deterministic. Both live sets are nonempty since otherwise one frozen branch suffices.

First consider only the outer arrays on $`nr^2`$ independent inputs, before replacing each entry by a majority. Allow any increasing signal $J$ with two positive branches of size at most $c$ apiece on these arrays. It must select between them at a weight threshold on increasing labels with both certificate bounds at most $h$. The branches include the cost of supplying any labels that they use. A positive signal alone qualifies with identical branches.

There are nonempty sets of live true lower endpoints and live false upper endpoints, each using [the representations for (7)](pullback.md#finite-estimate), such that on each respective uniform set **every** signal safe on that side satisfies

```math
\Pr[\text{success}]\le 2(c+3)T/H .
\qquad (16)
```

In particular the signal and its price are chosen after the sets. To prove this, start with all possible endpoints on one side. There are at most $`(r+1)^n`$, as each array is constant or uses one chosen row or column. If no nonempty subset works, remove the successful points of a violating signal repeatedly. Starting with $m$ points, deleting $k$ of the $j$ still present pays $`c+3\lt Hk/(2Tj)`$. Charging the last $k$ summands of the harmonic sum up to $j$ gives

```math
\sum(c+3)\lt H(1+\ln m)/(2T)\le H/2 .
```

Now choose common rows and columns as in (7). For each signal, a positive substitute between the endpoint values costs at most $`(3/2)(c+2)`$ gates in expectation. This follows from the same face tree and merge proof since both certificate bounds hold. On the true side OR the substitutes. Every live true lower endpoint was covered and no live false upper endpoint can pass. Dually AND the substitutes on the false side. With at most one combining gate per signal the expected cost is below $H$. Feeding this bit between the two original branches costs at most $`2s+2`$ more. This contradicts the definition of $`S_0(f)`$ and proves (16).

## A uniform lift without counting inner assignments

Independently of those sets choose the random balanced singleton restrictions of [equation (1)](pivots.md). Apply the resulting substitution to a uniform endpoint of the appropriate set. Denote the laws on expanded inputs by $`\mu_+,\mu_-`$. They are uniform on sets of live winners and losers. Indeed each array bit becomes a uniform block of the corresponding central weight. The two binomial coefficients agree and the resulting blocks recover their original bits by majority. Thus different outer words have disjoint fibers of equal cardinality.

Take an arbitrary safe increasing signal on expanded inputs, switched at a threshold on $N$ labels $Q$. Allow positive branches of cost $u$ each reading raw inputs and the labels, **excluding** the cost of $Q$. The independent labels are supplied by any mix of direct separators and paths as in [equation (13)](layers.md#what-counts-as-an-allowed-separator), with $J$ auxiliary gates. A direct label can be any increasing function with one certificate bound at most $`M/32`$. Only the delay bound in (13) is needed here. Then on the corresponding law,

```math
\Pr[\text{success}]
\le (J+N)8^{-h}+\frac{2T}{H}\left(u+3+\frac73 N\right).
\qquad (17)
```

Indeed the failure probability for the gates and labels to achieve depth below $h$ is at most the first term by [the argument for (14)](layers.md#applying-the-intervals-gate-by-gate). On success of the depth test the labels now have both certificates short. If $a$ gates produce the labels by monotone reconstruction, use (16) at price $`c=u+a`$. This signal is safe on the entire live outer side because the fixed substitution decodes each array exactly. The expectation of $a$ multiplied by the indicator of passing the depth test is at most $`2(7/6)N`$ by (14) and the identical estimate for the direct labels. This proves (17) by averaging. In particular no concentration of the reconstruction cost is assumed. For a standalone positive signal of cost $u$ the bound is just $`2T(u+3)/H`$.

Here $J$ counts gates of optional descriptions of the separators. As in (13), these gates are only used in the probability estimate. The proof pays for all actual gates of the resulting binary circuits.

## Each pattern and each input

Consider any representation of price $t$ as in [the cut argument](cuts.md), any internal bank $W$ of length $b$ and cost $v$, and any one pattern $w$. If the pairs (8) for just that pattern have qualifying separators $`Q_j`$, then

```math
\mu_+[W=w]\le (J+N)8^{-h}
 +\frac{2T}{H}\left(t+v+b+4+\frac73 N\right).
\qquad (18)
```

Use $`[W\ge w]\land g(Q)`$. On a passing loser $`Q\le P`$ and on every assigned winner $`Q\ge P`$. Hence this signal is safe and covers the pattern. It uses the two global clips on the replacement words. The mask and the final AND cost at most $`v+b+1`$. For $`\mu_-`$ assign losers by equality, test winners with $`W\le w`$, and use $`[W\not\le w]\lor g(Q)`$. The mask is the OR over the zero positions of $w$. This gives the dual bound. Each pattern can have different witnesses and different paths.

There is also an input-specific conclusion. Take the exceptional labels of (12) grouped by equality on the live sets. On a true input $y$, call a present exceptional label difficult there if **at that very input** it has no witness of size at most $`M/32`$ against the whole loser set $`Z_j`$ from (4) with trivial masks. Consider the following event for a fixed subset $I$ of the exceptional groups.

* All groups of $I$ are present.
* After turning off all labels difficult there except those in $I$, the independent bit $g$ is still one.

Its probability on $`\mu_+`$ is bounded by the right hand side of (18) with $`J=0`$, $`v+b\le t`$. To see this, use a mask requiring the groups of $I$. Put those labels at constant one. Give each nonexceptional label its direct separator from (4). For every other exceptional label OR the terms from **all** its short true witnesses, using zero if there are none. These are direct labels. At a passing loser the resulting word is at most the actual code. At a winner in the event it contains every one of the modified word. This proves the bound. Dually at a false word turn on all difficult absent labels except the selected absent groups and use short zero witnesses. Equality of live label functions implies equality of their witness tests.

Consequently if $e$ is the number of exceptional groups, the probability that **some** positive certificate of the independent bit at the encoded word needs at most $k$ difficult groups is at most

```math
\left(N8^{-h}+\frac{2T}{H}\left(2t+4+\frac73 N\right)\right)
\sum_{i=0}^k\binom ei .
\qquad (19)
```

Here the certificate is a subset of ones forcing acceptance. The dual conclusion holds for a subset of zeros forcing rejection. Indeed take $I$ to be the difficult groups touched by that certificate and use the union bound. The selection of the certificate is unrestricted. This goes beyond omitting globally easy labels. A port that is hard elsewhere can still be supplied at this input by a short witness and then costs no difficult group in the test.

On [the family of (11)](cuts.md#a-quantitative-distinction-on-the-same-functions) under its premise, choose $`h=\lfloor r/16\rfloor`$. For $`t\le l^{\alpha+o(1)}`$, $`1\le\alpha\lt2`$, the parenthesis in (19) is at most $`l^{\alpha-2+o(1)}`$. In particular on all but this fraction of either fixed set, **every** certificate touches a label needing more than $`M/32=l^{1-o(1)}`$ coordinates at the sampled word and having a comparably wide witness requirement somewhere on the opposite side. For $`e=O(\log l)`$ every certificate typically touches $`\Omega(\log l)`$ such groups. Indeed for $`1\le k\le e/2`$ the sum is at most $`(\mathrm e e/k)^k`$, by weighting it with powers of $`k/e`$ and using the binomial theorem. Here $`\mathrm e`$ is Euler's number. Take a sufficiently small fixed positive multiple of $`\log l`$ for $k$, using (12).

The sets are common to all redesigns. The exceptional points may depend on the redesign. No simultaneous success of every restriction for every circuit has been assumed.
