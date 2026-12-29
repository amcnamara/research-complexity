# The best positive one-sided factor has order the width

Consider either sum $`S=A_*`$ or $`S=B_*`$ from [the physical matching obstruction](matching.md). Ask for a nonnegative score with positive cuts in absences and

```math
                         S\le R\le f S.
                         \qquad (7)
```

Equivalently one may put the factor on the other side by rescaling. For every growing $`w\le\ell`$ the optimal order of $f$ at any sufficiently large fixed polynomial degree, including eight, is **$`\Theta(w)`$**. The lower bound holds even just on $`U\cap Z`$ with the preliminary tests passing. The upper approximation holds on every surviving graph under the model. This concerns one-sided factors. The symmetric convention $`S/f\le R\le fS`$ has order $`\sqrt w`$ by rescaling if rational thresholds are used. A factor approximation alone gives no one-unit premium test.

## Large imbalance at small probability cost

Keep exactly the same physical substitution. Change the test distribution in [the promise argument](sunflower.md). Independently color every left vertex one with probability $`1/w`$ and every right vertex zero with that same probability. Condition on the sum of these minority counts being at most $`4n/w`$, an event of probability at least one half by Markov's inequality. Retain the equal-color edges as before. The subset colored one has a surplus of at least $`n-4n/w`$ right centers. All its contact components lie inside this subset. Thus by the [component inequality](matching.md#what-survives-and-how-much-it-costs), for all large orders,

```math
 S\le 2mn-(2-6/w)m(n-4n/w)+E\le15mn/w ,
```

since $`E=O(n^2\log P)=o(mn/w)`$. A matching still gives at least $`2mn`$. For $`f\le w/8`$ the cut of $R$ at $`2mn`$ would separate.

Here are the details of the approximation argument at this bias. Let $`d=\log_2 n`$ as before and take

```math
 k=\left\lfloor d/(16\log_2 w)\right\rfloor,\qquad
 q=\left\lceil w^k d^3\right\rceil .
```

The auxiliary coloring to obtain the blocked sunflower is unchanged. Given all core colors before conditioning, any petal edge with one endpoint exposed is satisfied with probability at least $`1/w`$. For two unexposed endpoints the probability is $`2(1-1/w)/w\ge1/w`$. Independent extensions of petals still give error at most $`2\exp(-d^3)`$ per replacement after conditioning. Each single remaining term holds before conditioning with probability at least $`w^{-k}`$. Its event involves at most $`2k=o(n/w)`$ vertices. Regardless of the colors there, the expected remaining minority count is at most $`2n/w`$, so the conditioning event still has conditional probability at least $`1/3`$ eventually by Markov. Thus the term has probability at least $`w^{-k}/3`$ on the conditioned tests.

The family bound now has $`\log_2 B\le 2k^2\log_2 w+O(k\log d)`$. For circuit size at most $`2^{kd/4}`$, the lost-acceptance estimate has base-two logarithm at most

```math
 kd/4+4k^2\log_2 w-kd+O(k\log d)\le-kd/2+O(k\log d).
```

The added-acceptance estimate stays $`o(w^{-k})`$. The same contradiction proves a lower bound of $`2^{\Omega(\ell^2/\log_2 w)}`$. This dominates **every** fixed power, on every sufficiently large order and also on every unbounded subsequence there. A positive implementation promising $`f=o(w)`$ even on this one family cannot exist at those sizes.

## A matching factor for both sums

Count only components of size at least $w$. This eligibility is positive by reachability from any incident equation. The sum $D$ of their excesses is positive by unary label thresholds, gated by reach from a label to at least $w$ nodes. Counting all of these bits once gives

```math
                      A_*\le D\le O(w) A_* .
```

Indeed $`c_C=O(s_C)`$ by bounded degree, and $`s_C\le2w\lfloor s_C/w\rfloor`$ on eligible components.

For the premium use one further count $J$. For an active root in an eligible component require that the [single-root cuts](pool.md#interface-on-the-fixed-family) give $`c_C+b_C\ge1`$. Require also that no earlier index be reachable in the following positive test. For a target $y$ initialize $`H_{uy}^0=[u\ne y]`$ and use, on fixed incidences with activation $`A_v`$,

```math
 H_{uy}^{h+1}=H_{uy}^h\land\bigwedge_{a\ni u}
          \bigvee_{v\ne u,\ v\ni a}(A_v\land H_{vy}^h) .
```

Require $`H_{uy}^N`$ for every $`y\lt u`$ and count qualifying roots. This is exact on a component with no excess. At any other component it **still** rules out a path to an earlier index using only multiplicity-two labels, since such a label forces its unique other neighbor in the OR. This follows by induction from active starts. So at most one root per ordinary connected piece can be counted. There are at most

```math
                1+\sum_{a:r_a\ge3}(r_a-1)\le1+2c_C
```

such pieces inside $C$. Replacing each exceptional clique on incidences by a tree and then deleting that tree can increase the number by at most the number of deleted edges. At excess zero the count is exactly $`b_C`$. At positive excess we need only the upper bound just proved.

Use $`R=2D+J`$. On eligible components of positive excess the premium score is at most $`c_C+1\le 2c_C`$, and the proposed charge is at most $`4c_C+1`$, within the stated factor by the same size bound. Ineligible components contribute zero. The supplier proof already gives a price of $`O(P^5)`$ physical gates even if all single-root tables are computed separately. Eligibility, the extra propagation, sorting the counts and output cuts fit this price. Duality gives the corresponding raw upper cuts. One may also cap these overestimates at $`\lfloor N/w\rfloor`$ without spoiling (7). They can spend far more than one extra unit on feasible branch sites, which is why this approximation does not decide inconsistency.
