# An exact geometric alternative for the original raw terminal counts

This result concerns a particular reading of [the physical block test](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#arbitrary-restricted-contexts). A bag $S$ offers **all** subwords with the prescribed low counts on those blocks. Its capacity must cover the raw count on a negative for it to be used there. Only the residual gap and the two residual packing tests from [the earlier local result](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#a-geometric-consequence-on-actual-rows) are used to bound survival. An output certificate requires a gap on the same two laws. We distinguish the certificate from actual acceptance outside its guarantees.

Use [the fixed K3 premises and notation](merge.md#charging-the-surviving-physical-projections-at-successive-unions), including an original supplier. In particular $`\lambda=\log_2\log_2m`$, $`r=\Theta(L)`$, $`s=r-1`$. Use the original [partition assignment tests](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires) with the fixed list of upward column views and include the positive root $X$ as a fourth set for the small-union condition. This extra test is free up to a polynomial factor by the original estimate since $`|X|\ge p`$ on the starts considered. **No** individual block balance is imposed in this section.

## Two statements on the fixed family

**Packing condition.** For some fixed $`0\lt\eta_0\lt1/2`$ and $`H,D,J\ge1`$ the following holds eventually. Fix any size $`k/2\le l\le k`$, disjoint coordinate sets $C,E$ and a false input $Q$ with

```math
 |C|\ge(1-\eta_0)l,\quad |E|\le\eta_0m,\quad\space
 C\subseteq Q,\qquad |Q\setminus(C\cup E)|\ge Hm/\lambda .
 \qquad (1)
```

Among **inclusion-minimal true words** of size $l$ between $C$ and $`C\cup E`$, a family separated by Hamming distances greater than $`\lfloor DL\rfloor`$ has size at most $`n^J`$. This is intrinsic to the eligible image sets and a false reservoir. It does not refer to the supplier, laws or how a partition is chosen.

**Uniform raw criterion.** For some fixed $`0\lt\eta\lt1/2`$, fixed polynomial prices, numerical constants, inverse polynomial advantage and start allowance $`P\ge1`$, the following holds eventually. For every admissible common supplier and every remaining context of **any** allowed partition assignment at the indicated fraction, the raw numerical test suffices for every pair of laws. Allow the initial range below $`Pm/\lambda`$ and up to $`Pm/\lambda`$ further exceptional starts through $`m-r`$. Allow a polynomial list of choices of the ordinary positive subclass $`\mathcal A`$ and polynomial refinements on either side. At any under-capacity value and matched pair, test the residual gap and existence of large separated residual sets on both sides. Use the subclass quantifiers of [local (1)](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/local.md#restrict-both-sides-by-the-same-projection) if refining. For each choice use the lower guarantee

```math
 \Pr_+[\mathcal A]-\Pr_-[\text{survival of the numerical tests}].
 \qquad (2)
```

One can OR choices by using the union of the positive coverage events and the union of their possible negative acceptance events. Fixed prices here bound the counts, cutoffs and test parameters. The ordinary price for applying the criterion can additionally depend on the polynomial degree of the given supplier. Count a dummy empty bag if needed. The word **any** in the statement is material. It asks for a rule that works even if an allowed partition list is given in advance. Selecting a specially balanced list in the rank proof is a different option.

**Claim.** Under the stated ordinary and supplier premises these two statements are equivalent. In particular if the numerical criterion works with this uniformity, the packing condition must hold. The claim leaves the truth of (1) with its packing bound open. It does not assert this condition necessary for the desired rank.

### Sufficiency

At a remaining context use as $E$ the union of the changing blocks and as $C$ the fixed part of $V$ off them. The [small-union tests](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#price-of-observing-all-increasing-column-tests) apply to all changing blocks at once. The common positive size of $V$ is $l$. Take $Q$ to be any actual negative root. Since $V$ is contained in the root on both sides, $`C\subseteq Q`$. The root is fixed off $E$, hence

```math
 |Q\setminus(C\cup E)|\ge(1-\eta_0)p-l .
```

Take $`\eta=\eta_0`$, $`P=4H`$. This gives (1) eventually since $`k=o(m/\lambda)`$. Empty classes admit constants. The empty projection already has small positive packing by hypothesis. The ball comparison succeeds throughout, giving advantage one. This also proves the rank implication at a single degree by the accounting in [the parent](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/result.md#one-total-polynomial-and-the-conditional-root-budget).

### Necessity, with the quantifiers reversed

Suppose the packing condition fails. Fix **in advance** the fraction $`\eta`$, the start allowance $P$, all the polynomial prices and the desired advantage $`n^{-R}`$. Bound the sum of all numbers of classes and uses of tests, including all pairs, by $`n^B`$, and the packing cutoffs by $`n^B`$, increasing $B$ as necessary. The raw capacities are at most $`n^B`$ as well. The requested separation radii are bounded by $`D_1 L`$ and the small gaps by $`\alpha L/\lambda`$ for fixed constants.

Choose $`\theta=\eta/8`$, $`\eta_0=\theta/4`$ in the negation of (1) with its packing bound, $`H=16(P+1)`$, $`D\gt D_1+1`$ and $`J\gt 4B+2R+10`$. At arbitrarily large lengths we obtain $`C,E,Q,l`$ and more than $`n^J`$ separated minimal true words $V$ as above. Denote by $`C'`$ a subset of $C$ of size $`l-f`$, $`f=\lfloor\theta l\rfloor`$. We have removed at least $`\theta l/2`$ fixed true positions for all sufficiently large lengths. **No** new assumption of falsity after adding to $Q$ is made. All negative terminals and fillers will be chosen from inside this same $Q$.

## Distribute the deficit

Let $`b=\lfloor s/2\rfloor`$ and $`t=\lfloor\sqrt{\tau}\rfloor`$. Use $b$ ordinary changing blocks and $t$ more changing blocks with larger increments. The other blocks are stable.

1. Take one point of $`C'`$ in each of the $b$ ordinary changing blocks. There the low terminal contains that point and the high terminal contains it and one fixed extra point of $`Q\setminus(C\cup E)`$. Thus all these increments are one.
2. Distribute $`C\setminus C'`$ as evenly as possible among the $t$ further blocks. Distribute $E$ among those same blocks by any fixed rule. All low terminals outside $`C'`$ lie here. Split them by their $t$ counts, keeping the largest class. This costs at most $`(l+1)^t=n^{o(1)}`$ in cardinality. Denote the retained counts on the $t$ blocks by $`a_j`$. Each is at least $`\theta l/(3t)`$. Choose integers $`g_j`$ summing to $`s-b`$, differing by at most one, and put $`b_j=a_j+g_j`$.
3. On each of these $t$ blocks reserve $`2b_j`$ fresh positions from $`Q\setminus(C\cup E)`$. Use on the negative side any $`b_j`$ of these, **none** of the old positions. Off the changing blocks both terminals use exactly the remaining positions of $`C'`$.

The terminal sizes are $l$ and $`l+s`$. The negative terminal is false by containment in $Q$. The low projections vary at genuine positions of minimal true words. Each large-increment block loses a positive share of the common required positions of the sampled true terminals. Here deficit refers to these missing positions in a comparison with the sampled terminals, with no claim about distance to the nearest alternative witness.

Every such block **alone** costs superpolynomially many raw words on every high input of the context. Indeed

```math
 \log_2\binom{a_j+g_j}{g_j}\ge g_j\log_2(a_j/g_j)\space
 \ge \Omega_\eta(L\tau/t)=\omega(L).
 \qquad (3)
```

Here $`a_j/g_j=\Omega_\eta(k/L)=\Omega_\eta(\ell^{3/2})`$. Thus every bag under capacity and every union of two such bags misses **all** these blocks. In particular the unobserved gap is at least $`s-b=\Theta(L)`$. The number of blocks carrying this large remaining gap tends to infinity. The total number of changing blocks is linear in $L$.

For the negative law we can keep more than $`n^J`$ separated terminals just from the fresh choices. Pair the $`2b_j`$ positions locally, picking one of each pair. There are $`2^{f+s-b}`$ choices and Hamming distances double the binary distances. Removing a ball of radius $`\lceil DL\rceil`$ in the underlying choices removes at most $`2^{O_D(L\log_2(k/L))}=2^{o(k)}`$ by the binomial sum. A maximal separated subfamily therefore has size $`2^{\Omega_\eta(k)}`$. All this separation remains outside every affordable pair. The same is true of the positive separation since only identical low positions can have been observed.

## Attainment and laws

Take the [simultaneous supplier](replay.md#attaching-dense-starts) with $F$ the union of the terminal positions just used, including the two sorts of fresh high positions. It can include $`C\cup E`$. At most $`O(k)`$ fresh positions have been consumed. From the spare part of $Q$ allocate the two sign groups, the high filler and the fixed stock in that construction. This fits by (1) and $`w=o(m/\lambda)`$. Place the coding area and high filler set in the first large-increment block. Use one fixed filler per start outside changing blocks. Use this **one supplier** for every integer start

```math
 \lceil(P+1)m/\lambda\rceil\le p\le\lfloor(4P+4)m/\lambda\rfloor .
 \qquad (4)
```

This is within the required range for large lengths and exceeds the entire exceptional allowance. At all other lengths the old supplier can be used. The degree for the modified family is fixed.

In the joint observation the first two words are the root, all five remaining words are the terminal. In every changing block the number of full columns increases, and the number of columns having only the root bits present is unchanged except for one extra in the first large-increment block. Thus every proper nonconstant upward test has a strictly positive increment there and fixed counts on each side. All class labels, comparison conditions, replays and stable bits agree as required for the [restricted context](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#price-of-observing-all-increasing-column-tests). The varying signs of the code have the same total on every positive, and the separate high filler takes one more position. These signs are physical positions of the root only.

For completeness, the union of the changing blocks has size at most $`\eta_0m+O(k+w)`$, positive terminal count $`f+b`$ and positive loss count $w$. The fourth set, the root, has count $`f+b+w`$ there. These quantities are below one quarter of the respective allowed totals $`\eta m,\eta l,\eta(p-l),\eta p`$ eventually. To control **every** union of at most $`h_0=7|\mathcal F|r`$ blocks for the fixed list $`\mathcal F`$ of column views, use at least $`4h_0/\eta`$ stable blocks. Distribute the rest of the terminal, fixed filler and unused positions separately and evenly. On a set of total size $v$ among the four sets this adds at most $`\eta v/4+3h_0`$, with $`h_0=o(v)`$. This is a permissible first partition in the covering list, with a sufficiently large fixed block constant. As usual the list and the fixed filler can depend on the start. The supplier does not.

Take the uniform laws on the resulting positive and negative samples, independently of the test menu. Each eligible bag and each pair has a single distinguished low value given by the fixed positions there. Every positive realizes that value, and **every negative offers it**. These distinguished choices agree simultaneously across the entire menu. The residual gap and packing bounds hold on both sides. They also hold in the complete context by inclusion. This is a construction of executed, truth-preserving witnesses and offers, conditional precisely on failure of the geometric condition.

## Subclasses and the scope of failure

Even the optional ordinary refinements cannot repair (2) at these prices. If a positive subclass has mass above $`n^{-R-B-1}`$, it contains more than $`n^{2B}`$ supported rows by the choice of $J$. In each cover of that subclass by at most $`n^B`$ pieces some piece has more than $`n^B`$ of them. For every eligible distinguished projection these are still separated outside it. On the negative side discard the union, over all uses, of pieces with at most $`n^B`$ sampled rows. Its mass is at most $`n^{2B-J}`$. Every remaining high row lies only in relevant pieces with more than $`n^B`$ separated residuals. Thus each substantial positive subclass supplies simultaneous survival on all but this negligible negative mass. A union of only smaller positive classes has mass at most $`n^{-R-1}`$. Even after union the directed lower guarantee is below $`n^{-R}`$. The same argument bounds averages over input-independent mixtures. The two underlying laws did not change. This proves the necessity direction.

There are useful distinctions.

* A fixed point of $`C\setminus C'`$ accepts every sampled low and rejects every sampled high. The numerical obstruction does not even imply hardness of the **sampled** promise. More generally, the coding-area OR separates all the low markers from all the high markers.
* The result applies to [the raw count](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/overlap.md#arbitrary-restricted-contexts). Allowing an arbitrary positive filter to delete offers, consulting branches of the supplier, or restricting admissible partitions by individual balance changes the question. In particular this example does **not** meet the balance used in [the union test](merge.md#counting-after-the-two-numerical-tests). A balanced partition isolating one of the fixed missing positions in a stable block would split off the displayed comparison.
* No claim of an unconditionally large common-core packing on the fixed K3 seed is made. Deriving such a packing solely from the number of structural candidates, coding positions or negative alternatives would be circular.


## Unconditional geometry check on K3

One can already test everything in this construction **except** the large positive packing without presuming failure of (1). Here the geometric existence is unconditional, and the realization uses the two original circuit premises. Fix the fraction $`\eta`$ and let $`\eta_0,\theta`$ be as above. Take a size-$`\lfloor m/16\rfloor`$ pool $Q$ at deficit $`\delta=\lfloor\eta_0 k/4\rfloor`$ by [the seed distance crossing](https://github.com/amcnamara/research-complexity/blob/e7b7be778e483295497f95a8c0176d4969be612c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-filters/patch.md#a-protected-set-of-false-inputs). At density at most $`1/16`$ the union bound $`2^{(1/2-\gamma)k}2^k16^{-3k/8}=o(1)`$ gives a point of deficit greater than $`k/8`$. Exchange to a padded true word, changing deficit by at most one at each step. Add the missing positions of a closest witness and minimize, obtaining $I$ of size $l$. Necessarily $`|I\setminus Q|=\delta`$. Put $`C=I\cap Q`$, $`E=I\setminus Q`$. Then (1) holds for any fixed $H$ eventually. Use the single positive terminal $I$ and all the construction above, even on $`\lceil m/32\rceil\le p\le\lfloor m/24\rfloor`$ since the stock fits in this larger pool.

On these laws every affordable bag and pair has an **actual** positive extension, residual gap $`\Omega(L)`$ and negative packings of $`2^{\Omega_\eta(k)}`$ at distances above any fixed multiple of $L$. Each high misses a growing number of positions of $I$ in each of the large-increment blocks. Since each high lies in $Q$ its deficit against all witnesses is at least $`\delta`$. The positive law itself is a singleton. We have no lower bound here on the packing of all positive extensions in the complete context beyond one. This is why the full adverse conclusion above needs its additional geometric premise.


[Raw.lean](Raw.lean) checks spare capacity, residual gap, terminal weights, separation under restriction, the finite cover count and a common offer. [raw.py](raw.py) tests 15 affordable bags and 225 ordered pairs on a small abstract incidence table with 32 words per side. All 223,200 residual distance checks pass. This table illustrates the premise of the packing transfer. It supplies no such packing theorem for K3.
