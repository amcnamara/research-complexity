# One negative literal per clause already defeats the list bound

SYNTH · candidate for [family](../../../../../../OBLIGATIONS.md). Consider the fixed [HOST winner law and split](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md). Even with **all regional predicates in the same region**, density alone gives a negative answer. We determine the leading exponent for one outside literal per clause. A single accepting term suffices. There is no assumption that it rejects the required losers.

Use base-two logarithms. Let
```math
L=\log_2 n,\quad \ell=\log_2 L,\quad
m=\Theta(L^2\ell^3),\quad \lambda=\log_2 m,\quad \nu=\log_2\lambda,
\quad b=\lfloor L\rfloor\lfloor L/\ell^2\rfloor .
```
Here $m$ is the specified least prime. Use $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$, $`m/32\le p\le m/16`$ integral, and define
```math
\sigma=p/m,\qquad \alpha=-\log_2(1-\sigma),\qquad
\beta=(p-k)/(m-k).
```
In particular $`1/64\le\beta\le1/8`$ eventually. Take the [prescribed partition](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/reserve.md#target-and-model) into $`O(\ell^5)`$ regions of size at most $b$. We can use any such fixed partition. Choose one largest region $H$, of size $`\Theta(b)`$ by averaging. All positions count, even unused ones.

For a term $`F=\bigwedge_i(r_i\lor p_i)`$ and a predicate $G$ define its covered set on the weight slice by
```math
E_G=\{x: |x|=p,\ G(x)=1,\ p_i(x)=1\text{ whenever }G\not\Rightarrow r_i\}. \qquad (1)
```
Implication is on the **whole weight slice**. The question allows $G$ to be a conjunction of any subcollection of the $`r_i`$. Every lower bound below even allows an arbitrary predicate $G$ in (1). Let $`\mu`$ denote the fixed conditional winner law. Let $`M(F)`$ be the minimum number of permitted conjunctions covering at least $`\mu(F)/2`$.

**Claim.** For each fixed $`A\ge1`$, among terms of price at most $`n^A`$ with $`\mu(F)\ge n^{-A}`$, with each $`r_i`$ a single signed literal outside $H$ and each $`p_i`$ a predicate on $H$,
```math
\max_F\log_2 M(F)=\left(\frac{A}{\alpha}+o(1)\right)L\ell . \qquad (2)
```
In the lower example all raw literals are negative and distinct, and each regional test uses a **single modular sum and membership set**. The term has description polynomial in $m$. As $`c\nu=\Theta(L\sqrt\ell\log_2\ell)=o(L\ell)`$, every list of the requested size $`\lfloor2^{2^{-19}c\nu}\rfloor`$ covers at most $`2^{-\Omega(L\ell)}`$ of the accepting mass there.

## The part of the planting law used here

In the [draw before conditioning](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#a-small-live-reserve-inside-the-larger-pool), use fictitious independent background bits of probability $`\beta`$ also inside the ordered $k$-set $C$. Denote the full product vector by $Z$. It is independent of $C$ and of the polynomial image $S$. Write $`U=C\cup S`$. Always $`|U|\le2k`$, and
```math
\Pr[J\subseteq U]\le(2k/m)^{|J|}\qquad (|J|\le c) . \qquad (3)
```
This follows by assigning each point to one of the two sets and using the [interpolation bound (2)](https://github.com/amcnamara/research-complexity/blob/6910cf8f0f4a908bd0282d2a1e5496a3cbc398e5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/reserve.md#draw-a-pool-independently-of-the-polynomial) and uniform sampling without replacement.

Use the exact background size, valid image, pool, minimal pivot set $K$, chosen witness condition and completion in the cited draw. Write $`\mathcal S`$ for their joint success event. We use HOST's estimate $`\Pr(\mathcal S)\ge2^{-o(L)}`$. On success $`B=Z\setminus C`$ in set notation and $`X=B\cup C'\cup K`$, with $`C'\subseteq C`$ and $`K\subseteq S`$. In particular
```math
X\supseteq Z\setminus C,\qquad X_{\overline U}=Z_{\overline U}. \qquad (4)
```
We bound necessary events in the **unconditioned** variables, then divide by $`\Pr(\mathcal S)`$. We never assume independence after conditioning, or a fresh independent choice of $K$. These deductions allow any of the fixed selection rules with the stated success probability.

## Lower example by blocked disjointness

Take
```math
s=\left\lfloor\frac{(A-1/\nu)L}{\alpha}\right\rfloor,\quad
d=\left\lfloor\log_2\frac{m-|H|}{s}\right\rfloor,\quad D=2^d,\quad
r=\lceil128\lambda\rceil,\quad w=rd .
```
Thus $`s=\Theta_A(L)\le c`$ eventually, $`d=\ell+O(\nu)`$, $`w=O(\lambda^2)`$ and $`sw=o(|H|)`$. Inside $H$ use $s$ disjoint words of $w$ positions. Word $i$ determines an address $`a_i`$ in $`\{0,\ldots,D-1\}`$ by
```math
a_i=\left(\sum_{j=0}^{d-1}2^j\sum_{h=1}^{r}x_{i,j,h}\right)\bmod D .
```
The integer sum is at most $`r(D-1)\lt m`$ eventually, because $`D\le m/s`$. Thus a single sum modulo $m$ followed by membership in a fixed set tests $`[a_i\ne z]`$ for any $z$. This matches the [source's scalar atom](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data). For a product word of bias $`\beta`$,
```math
\max_z\Pr[a_i(Z)=z]\le
2^{-d}(1+(1-2\beta)^r)^d\le 2/D . \qquad (5)
```
Reveal digit groups from low to high. Even conditioned on the complete lower groups, the prescribed next output digit fixes one parity after accounting for carry. The parity bias of the fresh group is $`(1-2\beta)^r`$ by independence, at most $`\exp(-r/32)`$. Multiply the conditional bounds.

Inject the $`sD`$ slots $`(i,z)`$ into distinct positions $`u_{i,z}`$ outside $H$. Use the term
```math
F(x)=\bigwedge_{i=1}^s\ \bigwedge_{z=0}^{D-1}
\left(\neg x_{u_{i,z}}\lor [a_i(x)\ne z]\right). \qquad (6)
```
It forbids an intersection of the raw ones with the set of selected slots. This is the [blocked lopsided set disjointness relation in Section 3](https://people.csail.mit.edu/mip/papers/structures/paper.pdf#page=9) with the selectors encoded within the regional budget. Even charging full coefficient and membership arrays at every occurrence, the description is $`O(m^2\log m)`$ bits, plus polynomial-size partition data. No gate sharing is needed for the price claim.

**Density.** Choose the injection uniformly for the proof. On any fixed input of weight $p$ its $s$ addressed positions are distinct uniform outside positions. With $`u=m-|H|`$, the probability of accepting is at least
```math
\prod_{j=0}^{s-1}\left(1-\frac p{u-j}\right)\ge
2^{-s(\alpha+O(|H|/m+s/m))}\ge n^{-A}
```
eventually, since $`|H|/m=O(\ell^{-5})`$. Average over $`\mu`$ and fix one injection attaining the lower bound. All subsequent estimates work for **every** fixed injection. No input-dependent choice of wiring is allowed.

**Every possible residual.** For any $G$ let $`I_i`$ consist of **all** indices $z$ whose negative literal in (6) is implied by $G$ on the slice. Then on $`E_G`$,
```math
a_i(X)\in I_i,\qquad
X_{u_{i,z}}=0\quad(z\in I_i). \qquad (7)
```
The first implication holds because the clause at the selected index has false regional part. The second uses $G(X)$ and weight $p$. This treats every strengthening of a canonical residual. Even granting an arbitrary set $`I_i`$ in each group causes no problem.

Fix $S,C$ in the unconditioned draw. Let $J$ be the indices of words touching $U$. Put $`t_i=|I_i|`$ and let $`e_i`$ count the positions of $C$ in the entire raw group $i$. For $`i\notin J`$ the address depends on its unchanged background word by (4). At least $`(t_i-e_i)_+`$ prescribed zeros require background zeros by (4). These necessary tests involve disjoint product bits, so their probability for that group is at most
```math
\frac{2}{D}t_i(1-\beta)^{(t_i-e_i)_+}\le\frac{2}{D}(e_i+64).
```
Indeed $`z(1-\beta)^z\le\sum_{j=1}^{z}(1-\beta)^j\le1/\beta`$. Drop all tests for $`i\in J`$. As $`\sum e_i\le k`$, the product of the other factors is bounded by
```math
(64+k/s)^s(2/D)^{s-|J|}.
```
For any $`J_0\subseteq[s]`$, choosing a touched position from each of its words and applying (3) gives $`\Pr[J_0\subseteq J]\le(2wk/m)^{|J_0|}`$. Sum over the possible exact touched sets using this upper bound. Consequently
```math
\mu(E_G)\le
\frac{(64+k/s)^s}{\Pr(\mathcal S)}
\left(\frac2D+\frac{2wk}{m}\right)^s
\le 2^{-s(\ell-O(\nu))+o(L)}. \qquad (8)
```
Here $`k/s=O(\ell^{3/2})`$ and $`wk/m=O(\sqrt\ell/L)`$. Divide by the accepting mass and union bound over any proposed list. This gives the lower half of (2).

## Matching upper bound for all single outside literals

Fix $`\epsilon\gt0`$. On a regional assignment, the indices with false $`p_i`$ prescribe a set of signed outside bits. If they contradict, the assignment cannot accept. Otherwise remove duplicates. We show that the mass of accepting inputs with at least
```math
t=\left\lceil (A+\epsilon)L/\alpha\right\rceil
```
distinct prescriptions is $`o(n^{-A})`$. One cannot directly condition on the regional assignment and assert that the outside bits are independent. The planting choices could convey outside information through $H$.

Set $`d_0=\lceil L/\sqrt{\nu}\rceil`$, $`g=\lceil L/\nu^{1/4}\rceil`$, both below $c$ eventually. By (3),
```math
\Pr[|U\cap H|\ge d_0]\le
\left(\frac{2\mathrm e b k}{m d_0}\right)^{d_0}
\le 2^{-\omega(L)} .
```
Indeed the base is $`O(\sqrt{\nu}/\ell^{7/2})`$. Expose just $`Z_H`$. Consider every tentative regional word within $`d_0`$ changes. For each with at least $t$ consistent prescriptions, mark its first $t$ outside positions in a fixed order. These lists are independent of $U$ given $`Z_H`$. By (3) the probability that **any** marked set has at least $g$ positions in $U$ is at most
```math
\left(\sum_{j=0}^{d_0}\binom bj\right)\binom tg (2k/m)^g
\le 2^{O(d_0\ell)+O(L)-(1+o(1))g\ell}=2^{-\omega(L)} .
```
This uses $`d_0=o(g)`$. The large enumeration has only been used to exclude collisions with the plant.

Now expose $S,C$ too. Outside the two exceptional events, the **actual** set $`U\cap H`$ leaves at most $`2^{d_0}`$ possible regional assignments. For each such assignment requiring at least $t$ bits, at least $`t-g`$ of the marked prescriptions have to hold on independent background bits outside $`H\cup U`$. The requirement depends only on the tentative regional assignment. Thus the probability of a successful draw accepting with this many prescriptions is at most
```math
2^{-\omega(L)}+2^{d_0}(1-\beta)^{t-g}
\le 2^{-\omega(L)}+2^{-(A+\epsilon)L+o(L)} .
```
This remains $`o(n^{-A})`$ on division by the success probability. The enumeration explicitly allows the choice among these assignments to depend on the still-hidden background.

List the valid conjunctions of up to $t$ distinct consistent literal requirements appearing in the term. Every other accepting point has its own canonical residual in this list. The number of entries is at most
```math
\sum_{j=0}^t\binom mj 2^j
\le 2^{((A+\epsilon)/\alpha+o(1))L\ell}
```
since $`\log_2(m/t)=\ell+O(\nu)`$. As $`\epsilon`$ is arbitrary this proves (2), uniformly on the indicated weights. The upper argument needs one common small regional scope disjoint from the literal positions.

## What fails

For the example (6), the true regional requests select just one raw zero per group. A stronger raw requirement may serve many different selections but it also requires every additional zero. Equation (8) already optimizes against this tradeoff. A small restriction tree for each **fixed** residual cannot count how many residuals are needed before the input is known.

**The example really passes required losers.** On all but $`2^{-\omega(L)}`$ of the successful law, there is a pivot $`v\in K\setminus H`$, since $`|K|\gt k/16`$ and the estimate for $`d_0`$ above applies. Moreover the original mask of bias $`m^{-1/8}`$ includes $`\Omega(m^{7/8})`$ points outside $`H\cup C\cup Z`$ with the same high probability. Indeed given $C$, outside $`H\cup C`$ the simultaneous mask and background-zero events are independent with probability $`m^{-1/8}(1-\beta)`$. The binomial lower tail is $`\exp(-\Omega(m^{7/8}))`$ before conditioning. These points belong to the pool $P$ and are absent from $X$ since $`K\cap P=\varnothing`$.

In particular take such an accepting winner, which exists by the density lower bound. Delete $v$ and add any of those mask points avoiding the $s$ selected positions. The addresses stay fixed and all required zeros remain zeros. The result stays within $`P\cup K`$ and omits a pivot, so minimality of $K$ makes it false. It has weight $p$ and misses at most one point of the winner's witness. This proves failure of soundness even for a single exchange. The same calculation works for all but a vanishing fraction of the accepted mass. No claim about a sound cover follows.

## Checks

[Residual.lean](Residual.lean) checks the slice-relative implication giving (7) and the more general cross condition from (1). It also checks the two ways to choose an identifier by raw or regional assignment. [address.py](address.py) enumerates every raw subcollection and computes implications against the full toy slice. At weight four on ten positions, 35 of 210 words pass. All 64 subcollections give at most six covered points each and at most twelve for a pair of subcollections. Nineteen distinct nonempty covered sets come from choices other than the eight canonical conjunctions. The script also checks 100 carry distributions and 4500 local erased-slot bounds with exact rational arithmetic. These tests concern the component identities. The planting and asymptotic estimates are on paper.
