# A preferred matching and many further measurements can be fixed first

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author result. Use only the [triple laws, direct transfer and count](order.md#1-prices-and-contacts) at `37f4a0afedd2190029484b7002cc9466ee719371`. After inspecting exact readings a designer could use a response map unrelated to the matching. This tests that freedom separately from [the explicit erasure](erasure.md) at `d43445f4226cfaf99ee073b1333108120bbd55d6`.

**Result.** On each of the fibers below, a polynomial list of linear spaces covering the relevant edge directions must include one of nearly full dimension **in the remaining coordinates** if $`H(R)=O(N^2\log N)`$. The response spaces can be chosen after seeing the entire first observation, with no relation required across fibers. Missing a fixed fraction in every space gives $`H(R)=\Omega(N^3/\log^3 N)`$ on that single fiber. This concerns actual contacts and allows arbitrary lifts. It does not exclude a body with enough directions on every fiber.

## 1. The first observation and statement

Use $`N\ge400`$ even. Temporarily multiply all masses and readings by $N$, so total mass is $N$. This leaves all exposed faces unchanged. Fix any perfect matching $P$ and any graph $J$ disjoint from its edges of maximum degree at most $`N/200`$. The first linear observation $F$ specifies

* every singleton mass $`s_i\in[2.998,3.002]`$ with sum $`3N`$,
* every matched mass $`p_e\in[1.998,2.002]`$ with sum $`N-\delta`$ for $`0\lt\delta\lt0.001`$,
* each mass $`r_e\gt0`$ on $J$, with $`\sum_{e\in J}r_e\lt\delta/2`$.

Use half incident sums for the singleton map. Fix these data **arbitrarily** subject to the displayed conditions. They permit arbitrary separate strict orders in all three lists, equality in the singleton or matched list, and a number of additional real observations quadratic in $N$. Within the fiber restrict further to unmatched frequencies strictly below one. All matched edges then strictly lead in both directions.

Use $`V=\mathbb R^{\binom N2}`$ for edge arrays, $`U=\mathrm{im}(F^\top)`$ for the space of linear readings fixed by the observation. Constant offsets can be included since the total edge mass is fixed. An edge direction of the added polytope is itself an array of coefficients for a comparison. Call an edge relevant here if it is contained in a winning face at some price in this restricted fiber. Suppose their directions modulo $U$ are covered by $M$ subspaces of $`V/U`$, each of codimension at least $h$ in that quotient. There can be arbitrarily many edges in each space.

For any integer $`m\ge3`$ write $`s=N/(2m)`$, $`L=\lceil 2m\ln(64MN^3)\rceil`$. Then

```math
 \left.
 \begin{aligned}
        s &\ge 10^5\ln(32N),\\[0pt]
        h &\ge 2NL+1
 \end{aligned}\right\}
 \quad\Longrightarrow\quad H(R)\ge 4\binom m3 .                       \qquad (1)
```

All the patterns use a single labeling and one common vertex. Each usable law differs from a common tight background on **four atoms and four edge frequencies only**, preserving $F$ exactly. The full set of winners stays the same. The proof of existence of the background needs only the first condition. Random choices in the proof are for existence, after all stated objects are fixed.

For polynomial $M$ this gives the claimed near-full dimension with deficit $`O(N^{5/3}\log^{4/3}N)`$. Indeed take the first $m$ making the right side of (1) exceed the assumed contact cap. This satisfies the first premise for sufficiently large $N$. For a fixed fractional deficit use a sufficiently small constant times $`N/\log N`$ rounded down, since $`\dim(V/U)=\Theta(N^2)`$. The same conclusions apply to any finite list of affine tests determining the support pieces on the fiber when their normals have the stated cover. As an example, the tests may come from a sum of projections chosen using the recorded values. One can then use the spans of the individual differences, because maximization separates in a sum. No test count is charged as if it were a lift cost.

## 2. A placement that also meets the frequency constraints

Assign each label independently to one of $`2m`$ signed classes, uniformly. Opposite classes are complementary literals of one bit. Form the multigraph on classes by taking one edge per matched pair, allowing loops. We require the following events.

1. Each class has between $`0.96s`$ and $`1.04s`$ labels.
2. Each set of $`u\le m`$ classes contains at most $`0.35su`$ multigraph edges, counting loops once.
3. For each pair of physical labels, the union of their $J$ neighborhoods together with the two labels and their mates meets every class in at most $`s/10`$ labels. We also require the same bound for the sets $`\{i:j\in B_i\}`$ for every $j$, where $`B_i`$ consists of $i$, its mate and the $J$ neighbors of either.

Here all decimal constants mean exact rationals. The failure probabilities are small. For event 1 the binomial tail bound is $`2e^{-s/1875}`$ per class. For event 2 the internal count for a fixed nonempty set is binomial of mean at most $`su/4`$ by independence of the matched pairs. Markov's inequality applied to $`(5/4)^{\text{count}}`$ gives at most

```math
       \exp\big((1/16-0.35\ln(5/4))su\big)\le e^{-su/100}.
```

For event 3 all prescribed sets have size at most $`2N/200+4\le0.02N`$. The reverse sets have this bound too by symmetry of $J$ and bijectivity of taking mates. Markov's inequality applied to $`2^{\text{count}}`$ gives at most $`e^{-s/25}`$ per set and class. These estimates follow from $`\mathbb E b^Z\le\exp((b-1)\mathbb E Z)`$ for a binomial $Z$, using $`b=1\pm0.04`$ for the first estimate. A union bound over at most $N$ classes, at most $`N^u`$ sets at each size $u$ and at most $`2N^3`$ checks for event 3 gives total failure probability below $`1/4`$ under (1).

Write $A$ for the span of the tight triple indicators. We also require the pullback $B$ of every listed subspace under $`V\to V/U`$ to satisfy

```math
                           B\cap A^\perp=0 .                         \qquad (2)
```

Here $`B\supseteq U`$ and its codimension is unchanged. Use [the simultaneous pivot estimate](../om-dense-triples/spaces.md#a-simultaneous-choice) at `453ad2b8d287b9a6cea62667c75ff877b255fb41` before any conditioning on events 1–3. We recall the argument to specify exactly the probability used.

By [the opposite-copy calculation](erasure.md#3-a-small-space-of-invisible-changes) a surviving comparison has the form $`X_i^\top S X_j-g/2`$, with $`X_i`$ the random signed coordinate vector, $S$ symmetric and diagonal $`-3g/2`$. This uses only occurrence of both signs. Keep annihilator equations of $B$ with coefficient sum zero, losing at most one dimension. Echelonize on edges $`(i,j)`$, $`i\gt j`$, using distinct last pivots in lexicographic order. At least $L$ first indices have at least $L$ pivots apiece, by the $`2NL`$ surviving dimension. At such an index $i$ the normalized equations read

```math
        X_i^\top S Y_j + C_j(S)=0,\qquad
        Y_j=X_j+\sum_{a\lt j} c_{ja} X_a ,
```

with $`C_j`$ using only earlier labels. Exposing $j$ in order, each missing dimension supplies a coordinate outside the current span, with at least one sign still outside after the shift. Expected codimension therefore contracts by a factor at most $`1-1/(2m)`$ per pivot. The chance of failing to span here is at most $`m e^{-L/(2m)}`$.

Just before $`X_i`$ is exposed, let $K$ be the remaining space of symmetric forms. If these $`Y_j`$ span, the difference of the equation maps for two signs of a coordinate has the rank of the corresponding row projection on $K$. All row projections jointly separate $K$. The expected rank imposed is thus at least $`\dim K/(2m)`$. Track dimension set to zero upon a span failure, charging failures separately. Expected surviving dimension with no failure is at most $`m^2 e^{-L/(2m)}`$. Over all spaces, the probability of either failure, apart from missing signs already counted, is at most $`M(Nm+m^2)e^{-L/(2m)}\lt1/4`$. This proves simultaneous existence. No independence remains to be assumed in what follows.
## 3. A positive tight law at the exact observation

We use an elementary fact about distributing masses. Suppose a source of mass $q$ can use destinations in a given set, with cap $c$ per destination and $q$ no larger than total capacity. The most it can send to a set $T$ is $`\min(q,c\,d(T))`$, where $`d(T)`$ counts its allowed destinations there. A prescribed vector of demands of the correct total is feasible for a collection of such sources if every set demand is at most the sum of these maxima. Indeed, for any ordering each source can simultaneously attain its maxima on all prefixes by filling earlier positions first. A separating functional for the sum of the compact allocation sets, ordered by its decreasing coefficients, is a constant plus a nonnegative combination of those prefix indicators. It therefore cannot separate. We also use this fact with no effective cap.

**Reserve all tight atoms.** Give a sufficiently small positive mass to every tight triple so the total is below $`\delta/4`$ and each monitored edge receives less than its prescription. For each edge of $J$ use one tight triple containing it but no other observed edge from $`J\cup P`$ to bring its mass to $`r_e`$. Such a third label exists opposite the first endpoint by events 1 and 3. These additions total below $`\delta/2`$. Bring the total on triples containing no matched pair to $`\delta`$ using a tight triple with none of the observed edges. Choose two opposite labels avoiding their forbidden neighbors and then any third label avoiding both neighborhoods and mates. The same size bounds suffice. The total reserved mass is below $`2\delta`$.

For each matched pair $e$ the remaining mass $`q_e`$ lies between $`1.99`$ and $`2.01`$. For each label $i$ the remaining demand $`d_i`$ as a **third** label lies between $`0.99`$ and $`1.01`$. Indeed subtract from $`s_i`$ the full prescribed mass of its matched edge and all reserved occurrences of $i$ that do not use this edge. Totals agree since matched triples use two endpoints and one third label, and all final singleton prescriptions sum to $`3N`$.

**Split each pair between its endpoints.** A class $a$ must receive the total demand of the opposite class. A matched edge can give its remaining mass to either endpoint class. For $`u\le m`$ classes, event 2 bounds their forced internal mass by $`2.01\cdot0.35su`$, below their demand of at least $`0.99\cdot0.96su`$. Also the number of incident edges is the sum of the class sizes minus the internal count, so the available mass is at least

```math
          1.99(0.96-0.35)su\gt 1.01\cdot1.04su .
```

The latter bounds the demand from above. For larger sets take complements in the forced-mass bound, using equality of totals. This gives the allocation by the elementary fact. Divide a loop's assigned mass arbitrarily between its two physical endpoints. Write $`q'_i\le2.01`$ for physical endpoint allocations.

**Choose third labels inside the opposite class.** For each class $a$, distribute its $`q'_i`$ to the prescribed demands in the opposite class. Source $i$ forbids $`B_i`$ and has cap $`1/8`$ at each permitted destination. By events 1 and 3 every source has enough destinations. For a set of $t$ destinations with $`t\gt s/2`$, each source has at least $`t-s/10\gt17`$ allowed there, so all its mass can go there. For $`1\le t\le s/2`$ use

```math
       \min(q'_i,d_i(T)/8)\ge \frac{q'_i d_i(T)}{\max(17,t)} ,
```

where $`d_i(T)`$ here counts the allowed destinations in $T$. For each destination the total mass on permitted sources is at least $`(0.99\cdot0.96-2.01/10)s`$, by event 3 for the reverse sets. Therefore the sum of the maxima is at least

```math
       \frac{ts(0.99\cdot0.96-2.01/10)}{\max(17,t)}
                        \gt 1.01 t .
```

The allocation exists. Every allocated mass is on a tight triple with its prescribed matched edge and no edge of $J$. Every unmatched edge receives contributions from at most the two matched pairs of its endpoints, each using two sources with cap $`1/8`$. Even including the reserve its mass stays below $`1/2+2\delta\lt1`$. This proves the required strictly positive background.

## 4. Why all four-atom changes stay on a common face

Let $`\mathcal E`$ be the finite list of relevant edge directions. In edge space the tight laws of the fixed observation with strict unmatched inequalities contain a relatively open set of the affine space parallel to $`A\cap\ker F`$. Indeed the background above has all tight atoms positive. Every direction in this intersection is a linear combination of those atoms and its coefficients sum to zero by the fixed total, so sufficiently small moves of either sign remain feasible.

Any comparison from the list that is constant there lies in

```math
          (A\cap\ker F)^\perp=A^\perp+U .
```

Since it belongs to one of the pullbacks $B$ containing $U$, equation (2) forces it to belong to $U$ itself. Thus it is constant everywhere on the observation fiber. Choose a generic positive tight law in the open set, avoiding zero for every nonconstant comparison. Every edge of its winning face now gives a comparison fixed to zero on the entire fiber. Since the edge directions span the differences on that face, the whole face continues to tie throughout. All strict losers stay out for sufficiently small changes by finiteness of the vertices. This proof permits arbitrary fractional preimages and compares actual optima only.

For the desired pattern choose three physical representatives $a,b,c$ and labels $`a',b'`$ opposite to $a,b$. Each choice can avoid all previous indices, their mates and their $J$ neighbors. Each previous index excludes at most $`s/10`$ in any class by event 3 and there are at most four previous indices. At the common background add

```math
            \epsilon(\delta_{abc}+\delta_{bb'a'}-\delta_{aa'b}-\delta_{bb'c}).
```

Primes here mean **literal opposites**, independently of the physical matching. The three remaining atoms are tight. All singletons are unchanged and only the four unobserved edges $`ac,a'b',aa',b'c`$ change. Take one sufficiently small common positive $`\epsilon`$ to preserve the full winning face, the strict unmatched bounds and nonnegativity at all decrements. The only nontight mass has the desired pattern. This proves (1).

The [earlier space bound](../om-dense-triples/spaces.md#result) uses spaces covering a whole triple domain, with labels chosen before a generic tight law. Here the spaces need cover only directions actually exposed on **one specified dominating fiber**. The positive tight realization is what allows the observations and hence the response spaces to be fixed before choosing the labels. In particular one may fix the whole matching, arbitrary separate real weights as above and any admissible sequence of additional measurements, then choose the response spaces from those data. For sequentially chosen edges, the theorem concerns a transcript satisfying the prescribed bounds, with each next choice determined by the previous reported data. It gives no control over a refinement that instead reads arbitrary unrecorded prices and uses directions admitting no such cover.
