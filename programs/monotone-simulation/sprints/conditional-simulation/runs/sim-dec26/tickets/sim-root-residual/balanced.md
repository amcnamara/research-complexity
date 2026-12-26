# Removing the supplier from a balanced terminal comparison

Assume the fixed ordinary family premise and the existence of one common polynomial supplier, with [the conventions of the fixed point test](stationary.md#necessity-by-waiting-for-a-fixed-point). Here is a two-way reduction for **numerical guarantees**. The surviving obstruction can be stated using just sets of seed coordinates, the truth function and one positive test at a specified weight. It allows high terminals that do **not** all lie in a common false pool. In the last section such terminals actually occur on K3.

## A problem on the seed alone

Fix a constant $`b_0\gt0`$ and a positive test price $`n^d`$. Use constants $`0\lt\zeta\lt1/2`$ and $`H\ge1`$. Give the following data.

1. Terminal sizes $`k/2\le l\le k`$, $`q=l+g`$ and $`1\le g\le s=r-1`$.
2. Pairwise disjoint sets $C,E,W$ of physical positions with
   $`(1-\zeta)l\le|C|\le l`$, $`|E|\le\zeta m`$ and $`|W|\ge Hm/\lambda`$.
3. Partition $E$ into blocks, with positive-side and negative-side counts $`a_j,b_j`$ satisfying
   $`0\le a_j\le b_0\ell^{3/2}`$, $`g_j=b_j-a_j\ge1`$, $`\sum_j a_j=l-|C|`$ and $`\sum_j g_j=g`$. There are at most $s$ such blocks. Take the integer bound on $`a_j`$ with a floor.
4. One positive $D$ of the given price accepting **every true word of size** $`q-r`$. Use the following two full sets as domains.

```math
 \begin{aligned}
 X_*&=\{x:\ C\subseteq x\subseteq C\cup E,\ |x\cap j|=a_j\ \forall j,\space
 x\text{ is minimal true}\},\\[0pt]
 Y_*&=\{y:\ C\subseteq y\subseteq C\cup E,\ |y\cap j|=b_j\ \forall j,\space
 h(y\cup W)=0,\ D(y)=0\}.
 \end{aligned}
 \qquad (1)
```

The two sets are ordinary polynomial predicates. If $`q-r\lt\lceil k/2\rceil`$ use $`D=0`$ to test the largest possible $`Y_*`$. In general, there is no assumed positive test of truth on $`X_*`$ versus $`Y_*`$.

Ask for the [raw numerical guarantee](raw.md#two-statements-on-the-fixed-family) at fixed polynomial prices for **every pair of laws** on (1). In detail use arbitrary polynomial menus of terminal block bags, requiring capacity at least $`\prod_{j\in S}\binom{b_j}{a_j}`$ for bag $S$ in use. On a negative keep nonempty sets of offers that match into every other bag as in [the local comparison](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#restrict-both-sides-by-the-same-projection). For each retained value and chosen pair require residual gap above the cutoff and more than the prescribed number of separated residuals on **each** side. These are precisely (1)–(2) of [the union test](merge.md#counting-after-the-two-numerical-tests) applied to the union of the queried bags. Use all exact extensions on the low side, all negative offers on the high side, including rows of zero probability. The tests may also use the ordinary subclass and cover quantifiers of [local (1)](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#restrict-both-sides-by-the-same-projection) with these numerical requirements in place of hardness. All bounds, including ordinary predicates, description selection, menu size, capacities, radii $`O(L)`$, small gaps $`O(L/\lambda)`$ and packing cutoffs, have fixed constants.

Use the probability of the tested positive subclass minus the probability of negative survival. Allow the same OR of polynomially many choices as in [raw (2)](raw.md#two-statements-on-the-fixed-family), taking unions in both probabilities. Seek advantage at least $`n^{-J}`$. Empty sides have constant solutions. Neither the tests nor the laws are fixed across instances.

## Equivalence with a test on actual rows

Here are the quantifiers. Keep $`b_0`$ fixed. In both assertions prices and constants can depend on the initial degree bound but must work eventually at every length.

* **Seed assertion.** For every fixed $d$ there exist $`\zeta,H`$, polynomial prices and $J$ giving the guarantee just stated on (1).
* **Execution assertion.** For every fixed supplier degree bound there exist $`0\lt\eta\lt1/2`$, $`P\ge1`$, polynomial prices and $J$ giving the same numerical guarantee in every remaining actual context after [the longer fresh trace](stationary.md#necessity-by-waiting-for-a-fixed-point), for any common supplier within that bound and **any** allowed balanced partition assignment. Allow the initial range below $`Pm/\lambda`$ and up to $`Pm/\lambda`$ further exceptional integer starts through $`m-r`$. The guaranteed starts must work for every context and both laws. The other, already decided comparisons do not require a menu.

Use the positive terminal block bound $`b_0\ell^{3/2}`$ in the assignment. Include all [increasing column views](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#price-of-observing-all-increasing-column-tests) and the four small-union tests of [the raw comparison](raw.md#an-exact-geometric-alternative-for-the-original-raw-terminal-counts). Fix $`h_0=7|\mathcal F|r`$ for the list $`\mathcal F`$ of views. Use a sufficiently large fixed multiple of $r$ for the number of blocks. In particular leave at least $`4h_0/\eta`$ stable blocks after $s$ changing ones and enough to make the mean terminal count at most $`b_0\ell^{3/2}/4`$. This convention still allows the [balanced covering list](merge.md#counting-after-the-two-numerical-tests).

**Claim.** These assertions are equivalent. This is a comparison of criteria for arbitrary admissible partitions. It does not require a rank construction to handle every partition.

### Restriction of a successful menu

We will use one direction of monotonicity twice. Restrict both row domains, push the given laws into the larger domains and pull a menu back to the restrictions. Require a polynomial ordinary description of the inclusion or lift on rows. Positive coverage on the given laws is unchanged. The residual sets used at any exact value or pair can only shrink. Hence the negative survival event can only shrink. For refinements, any witness index in the smaller problem also works in the larger one for the lifted negative. Membership of this negative in each indexed piece is unchanged and its two witnessing packings remain valid. The same applies through simultaneous matching and the union over choices. Thus the guarantee does not decrease. This argument also applies to many-to-one maps on rows preserving the exact terminal, with projected laws. Distinct residuals in the smaller problem still give distinct residuals in the larger one.

One may discard all blocks with zero increment. They are fixed identically on the two sides since the terminal itself is one of the column views. Add those fixed bits back inside parameter tests as necessary. Removing them changes no raw capacity, overlap, distance or residual gap. Keep distinct bag indices even if their images become identical. Inside any block, coordinates that are always zero may be omitted and restored just as easily.

### From the seed to actual executions

For any supplier of a fixed degree, choose $d$ covering [the necessary positive test](stationary.md#necessity-by-waiting-for-a-fixed-point), and take the constants of the seed assertion. Use $`\eta\le\zeta`$ and $`P=4H`$. On a remaining pair take the union of the terminal blocks of positive increment for $E$ and the common terminal positions elsewhere for $C$. At most $`h_0`$ blocks change for **any** column view altogether. Off this larger union take the fixed one bits of the original root except the positions of $C$ for $W$. The small-union tests on the positive side give

```math
 |E|\le\eta m,\quad |C|\ge(1-\eta)l,\quad\space
 |W|\ge(1-\eta)p-l\ge Hm/\lambda
```

eventually. Every actual high terminal is stationary and its union with $W$ lies in the false original root. Thus its word is in $`Y_*`$, with the same $D$ for all of them. Every low terminal belongs to $`X_*`$. Push forward both laws and restrict a successful menu. This proves the execution assertion, even without further exceptional starts.

### From executions to the seed

Fix $d$ first. The degree for [the two caps and root markers](stationary.md#two-caps-give-the-converse) is bounded in terms of $d$, the ordinary degree and one initial supplier degree alone. Use the execution assertion at that bound. Take $`\zeta=\eta/8`$ and $`H=16(P+1)`$. Given (1) take $`F=C\cup E`$ and the displayed stock $W$. Lift **all** of (1) with the same supplier by [the dense construction](stationary.md#dense-starts-for-many-different-false-pools), at every start

```math
 \lceil(P+1)m/\lambda\rceil\le p\le\lfloor(4P+4)m/\lambda\rfloor .
 \qquad (2)
```

This fits since the code has half-size $`w=o(m/\lambda)`$. It exceeds the exceptional allowance. If some earlier short interval test would decide the gap uniformly already, the empty bag with that fixed gap cutoff suffices directly. Otherwise take the indicated remaining comparison. At a given length a different supplier can be used from the original at other lengths, since the bound is nonuniform. Equivalently any infinite sequence of counterinstances would give a single bounded-degree family on those lengths.

Here is the promised assignment. Use the given changing blocks and put the entire code area and the $`r-g`$ extra high filler positions into one of them. This adds only zeros to the terminal. Use stable blocks for the common part of the terminal, common filler and unused positions. Distribute each of those three groups separately as evenly as possible. The stable terminal counts fit the individual bound, including rounding. On the changing blocks every column is full, empty or has only the two root bits present. The full count increases by $`g_j`$, the root-only count never decreases and increases by $`r-g`$ in the block with the code. Thus all relevant count labels are fixed on each side and every nonconstant upward view increases in each of these blocks. The positive and negative words and all guards of the two replays have exactly the prescribed joint comparisons.

The entire changing region contains at most $`\zeta m+2w+r`$ positions, $`\zeta l`$ positive terminal positions, $w$ positions of the positive loss and $`\zeta l+w`$ positions of the positive root. These are eventually below one quarter of the respective allowed totals $`\eta m,\eta l,\eta(p-l),\eta p`$. For any of these four sets of size $z$, the stable part contributes at most $`\eta z/4+3h_0`$ to any union of at most $`h_0`$ blocks, and $`h_0=o(z)`$. Use this partition first in the ordinary covering list for the start. Hence **all** the indicated low and high samples occur in a single admissible context at that start.

At a guaranteed start push both given laws forward to those lifted executions. The lift, including annotations and guards, is ordinary polynomial, with the list encoding and stocks fixed. Pull the numerical menu back to (1) by the restriction argument. The added zero positions in the terminal and the stable blocks have no effect. This proves the seed assertion.

The same two reductions hold for the basic guarantee with no optional subclasses or refinements. Conditioning on root data to **remove offers by a new graph**, or deciding values by arbitrary positive local separators, is outside the equivalence. The coded roots themselves allow a perfect positive comparison of the displayed samples.


## A distributed deficit on the fixed seed

Here the two laws are fixed across the **entire** menu at each start. For every pair of affordable bags considered separately, most high samples offer the exact positive projection. They also supply exponentially many separated residuals, on the very same support. In contrast, **no** high sample has genuine positive extensions at all singleton bags simultaneously. The positive packing is small. This control distinguishes two quantifier issues in an attempted counterexample.

Fix $`b_0,\zeta,H`$ as above and choose $`\delta=\lfloor c_* k\rfloor`$ for a sufficiently small positive constant $`c_*`$. By [the distance crossing](raw.md#unconditional-geometry-check-on-k3) take a pool $Q$ of size $`\lfloor m/16\rfloor`$ whose minimum number of missing witness positions is $`\delta`$. Add a set $B$ of that many positions attaining truth. Every true word in $`Q\cup B`$ contains $B$. Take a minimal true $`I\subseteq Q\cup B`$ of size $l$.

Use $s$ changing blocks, each of increment one. Put $`a=\lfloor\delta/s\rfloor=\Theta(\ell^{3/2})`$. Make $`B_j\subseteq B`$ disjoint sets of size $a$ indexed by the changing blocks. Take $`C=I\setminus\bigcup_j B_j`$. By the choice of $`c_*`$ we have $`as\le\zeta l`$ and $`a\le b_0\ell^{3/2}`$. In block $j$ use the positions $`B_j`$ and $`2(a+1)`$ fresh positions of $`Q\setminus I`$, paired locally. All fresh sets are disjoint. Take their union with the $`B_j`$ for $E$. We have $`|E|=O(k)`$. Use the remaining part of $`Q\setminus I`$ as $W$. The required positive test in (1) can be

```math
 D(x)=[x\not\subseteq Q\cup B]\lor[B\subseteq x].
```

Indeed this accepts every true word. This test justifies the replay. The numerical packings are checked below.

Take the low law at $I$. Use the following high law, with $`\tau=\log_2\ell`$. The high terminal includes $C$. Choose a set $T$ of blocks uniformly at the indicated size, with

```math
 |T|=
 \begin{cases}
 \lfloor\sqrt{\tau}\rfloor & \text{with probability }1-1/\tau,\\[0pt]
 \lfloor s/2\rfloor & \text{with probability }1/\tau .
 \end{cases}
 \qquad (3)
```

On blocks outside $T$ take $`B_j`$ and one fixed fresh position each. On blocks in $T$ omit all of $`B_j`$ and take one position from each fresh pair, independently and uniformly. Every such terminal has weight $`l+s`$ and lies in $`Y_*`$. Its deficit is at least $`a|T|`$, since compared to $Q$ it adds at most $`\delta-a|T|`$ positions of $B$. Its union with $W$ is still false. Yet the union of the high support contains $I$ since each block can be outside $T$. No single false set contains the whole high support.

Lift these laws as above. One supplier works for every start (2), even for $`\lceil m/32\rceil\le p\le\lfloor m/24\rfloor`$ since the stock fits. In the **complete lifted context** every low terminal is still $I$. Indeed all changing positions, including the code and extra fillers, are in $`Q\cup B`$. The terminal is frozen elsewhere. Thus $B$ is necessary, which fills every changing count. Under any prescribed fixed capacity exponent $M$, the union $U$ of two under-capacity bags involves at most

```math
 \frac{2ML}{\log_2(a+1)}=O_M(L/\tau)
 \qquad (4)
```

changing blocks since the raw count per such block is $`a+1`$. Here and below $U$ ignores stable blocks. This gives all of the following for the same samples.

* **Large gap.** The remaining gap is $`s-|U|=\Theta(L)`$.
* **A genuine extension and many high offers.** The low projection is offered exactly when $`U\cap T=\varnothing`$. For every fixed $U$ this has probability at least
  $`1-1/\tau-|U|\lfloor\sqrt{\tau}\rfloor/s=1-O_M(1/\sqrt{\tau})`$.
  Also choose one $T$ of the second size disjoint from $U$, possible by (4). The corresponding high words give $`(a+1)\lfloor s/2\rfloor=\Theta(k)`$ independent binary choices outside $U$. Hamming distances double the number of differing choices. By [the ball count](raw.md#distribute-the-deficit) this support alone has $`2^{\Omega(k)}`$ residuals at distances above any fixed multiple of $L$. This size claim does not require that this part have a large conditional probability for that $U$.
* **No joint survival.** Every high word misses all the essential positions of each block of its nonempty $T$. Every singleton block fits the capacity. On such a missing block none of the offers has any genuine low extension. Even without the positive packing cutoff, using all the singleton tests gives advantage one. With the cutoff the empty bag already works by the singleton low family. The AND of the essential positions also works.

So this example supplies a distributed deficit, fixed actual laws, large negative packings and a guarantee for each pair separately. It **does not** show joint failure of the two numerical tests. Thus pairwise estimates alone cannot guarantee simultaneous agreement even on the fixed seed.


[Balanced.lean](Balanced.lean) checks the cover quantifiers and matching under inclusion, loss of joint survival when each high has a damaged block, and room and weight inequalities. [balanced.py](balanced.py) checks 81 ordered pairs of bags on eight abstract blocks with a mixture of deficits on one and four blocks. Every pair matches with probability at least $`69/112`$. No high matches all eight singletons. For each pair the larger deficit supplies 128 high offers with residual distances at least four. All 658,368 distance comparisons also check invariance on adding zero and fixed positions. The asymptotic construction, actual K3 geometry and quantifiers over prices are hand proofs.
