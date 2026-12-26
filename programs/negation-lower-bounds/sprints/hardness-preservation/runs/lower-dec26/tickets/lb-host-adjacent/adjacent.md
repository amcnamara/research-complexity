# Consecutive odd cuts and the intervening even cut

**HOST · family · deterministic candidate.** Use the [fixed seed, lists and exchange lemma](exchange.md) at sufficiently large lengths. All bounds are for the exact seed at that length. The first conclusion applies to every nondecreasing integer map $r$ of span $u$, normalized to minimum zero. The width bound below requires a condition on two accepting proofs. Its hypotheses allow the designer to replace the entire map, the table and the positive DAG.

## What the common rank forces

Write $`E_i=[r\ge i]`$, $`G_i=[2r+h\ge2i+1]`$, including $`G_{-1}=E_0=1`$. A level test $`H_i`$ need only equal $h$ where $`r=i`$. Taking $`H_i=G_i`$ always works. Allow $`H_i`$ both signs of **all** the other comparison answers on the original data, including $`E_i`$ and $`G_{i-1}`$, for free. The comparison being tested is excluded at address $`2i+1`$. The assertion is semantic and grants even promises that could be expensive to implement. On the level, every supplied answer is constant. The proof for $`E_i`$ or $`G_{i-1}`$ gets no such exemption.

Take $`X_0,K,P`$ from the lemma, $`D=d+b`$ where $`b=\lceil B_0 L/\log_2\ell\rceil`$, and iterate $`X\mapsto X^+=X\cup Z`$ for

```math
T=\left\lfloor\frac{\alpha m-k}{D}\right\rfloor
```

steps starting at $`X_0`$. Every current word contains $K$ and is true. At most $u$ steps can increase rank since the differences are nonnegative integers and telescope. For any stationary step put $`i=r(X)=r(X^+)`$. Throughout the face $`X\setminus K\subseteq V\subseteq X^+`$ we have

```math
h(V)=G_i(V)=[K\subseteq V],\qquad G_{i-1}(V)=E_i(V). \qquad (1)
```

Indeed $h$ vanishes on every subset of $`P\cup K`$ missing a point of $K$. All remaining words of this face contain $X$, so are true and have rank $i$. On a false word the two consecutive thresholds $`2i-1,2i`$ agree and $`2i+1`$ cannot be met, since $`r(V)\le i`$. The boundary $`i=0`$ causes no exception.

Fix the fillers high, put $`F=X^+\setminus K`$, and take **any** inclusion-minimal $`M\subseteq K`$ with $`E_i(F\cup M)=1`$. It exists since $K$ works. On the subcube $`F\cup U`$ for $`U\subseteq M`$, the lower odd and even cuts are both the AND on $M$. On the subcube $`F\cup M\cup U`$ for $`U\subseteq K\setminus M`$, the rank is identically $i$, and both the level test and the upper odd cut are the AND on $`K\setminus M`$. Empty ANDs are true. At least one part has size at least $`k/8`$. There is no claim that these subcubes are disjoint across steps or that different steps have different addresses.

### What individual proofs must retain

At this step let $`Y_v=X^+\setminus\{v\}`$ for $`v\in K`$ and put

```math
J=\{v\in K:r(Y_v)\lt i\}.
```

For $`v\in J`$ **both** $`E_i`$ and $`G_{i-1}`$ switch from true to false between $X$ and $`Y_v`$. For $`v\in K\setminus J`$ the rank stays $i$. The full comparison table changes only at the odd address $`2i+1`$, and $`H_i`$ must switch from true to false. One has $`J\subseteq M`$ for every minimal $M$ above. The set $J$ need not itself suffice to activate the middle cut. For instance, if either of two required bits activates it, neither single loss turns it off.

Allow the [clipped leaves](exchange.md#parameters-and-access), including the stated rule for large deletions, and expand other positive subcircuits through their inputs to direct certificates of ones. On every stationary step, **every** accepting proof at $X$ of each of the first two cuts must retain every position in $J$ directly. Every accepting proof of the level test must retain every position of $`K\setminus J`$ directly. For if it omitted the corresponding $v$, its certificates would survive, all retained clipped inputs would stay true by the exchange lemma, and any exempted answers would still have the same values. The induction on a positive proof would give acceptance at $`Y_v`$. In particular,

```math
K\subseteq \mathop{\mathrm{supp}}\nolimits(\pi)
  \cup\mathop{\mathrm{supp}}\nolimits(\eta) \qquad (2)
```

for *any* proof $`\pi`$ of the even **or** the lower odd cut and *any* proof $`\eta`$ of the level test, chosen independently. A proof of $`G_i`$ itself without the address exemption must retain all of $K$ directly. These assertions already apply to ordinary unfolded positive proofs with no helper leaves. They require no estimates on size, connectivity, probes, cofactor calls or rank regularity. For arbitrary signed dependencies, (2) applies to the selected proofs when the extension avoids their declared inputs, as arranged below.

For a **fixed** rank there is no additional superpolynomial price from simultaneous purchase of its polynomially many cuts. The force of (1) and (2) is that the very same rank must serve every address in the design. An AND on a large set is cheap. A large union of retained inputs by itself gives no useful lower bound on the number of gates of the original DAG.

## Permitting whole-input comparisons

In addition to the clipped tests, use at most $`n^A`$ listed orders of all positions and at most $`n^A`$ listed dependency sets of size at most $`m/L^{3/4}`$. Retain the same deletion and pool lists. An **ordered test** is increasing and stays true if any one is moved to an earlier vacant position in its order. A threshold with arbitrary nonnegative real weights qualifies in order of decreasing weight, with fixed tie breaking. No bound on numerical precision is used in the obstruction. All thresholds in one order, even with different weights, count as one order. This observation also covers nested mask counts. Each arbitrary mask count can always be included by listing its own order, starting with the unmasked positions.

Set

```math
R=\left\lfloor\frac{k\ell}{8192(A+1)L}\right\rfloor,\qquad
D_* = d+b+2R,\qquad
T_*=\left\lfloor\frac{\alpha m-k}{D_*}\right\rfloor .
```

An allowed proof may use all of the following at once, counting distinct sets or orders within that proof.

* Unlimited listed small-deletion clipped tests. For arbitrary listed deletions, an activation inside the interval also costs nothing here. For an activation above the interval on a larger deletion, retain its threshold as an ordered test or supply a direct certificate. All actual gates still count at implementation.
* Any ordered tests using at most $R$ listed orders.
* Any Boolean signals on at most $R$ listed small dependency sets, plus direct support in one listed pool of size at most $`m/128`$ and up to $`k/32`$ further positions. Count every dependency of a signed signal in this allowance. For a positive proof one may charge just sufficient ones.

Allow all gates to be shared, unlimited depth and an arbitrary number of alternative proofs. Lists are fixed before the input is chosen. Selections may depend on the entire input and differ between the two proofs.

**Width theorem.** Fix $`A,C,\lambda\gt0`$ and $`0\le d\le CL`$ as in the exchange lemma. There is a constant $`\alpha\gt0`$ for which the following holds at all sufficiently large lengths. Suppose that for each true $X$ with $`k\le |X|\le\alpha m`$, at $`i=r(X)`$ there exists one allowed proof for $`E_i`$ or $`G_{i-1}`$, **and** one allowed proof for $`H_i`$ with the exemption above. Then

```math
u\ge T_*=\Omega_{A,C,\lambda}\left(
\frac{m}{d+L/\log_2\ell}\right). \qquad (3)
```

The constants can also depend on the fixed seed. There is no need to assume the proof condition at the possibly smaller starting word $`X_0`$. Pad it to size $k$ as described below. Equivalently, on a chain chosen with the rule below, at least $`T_*-u`$ steps must lack such a pair of proofs.

For $`z=\lceil L\rceil`$ and $`d\le(1-\epsilon)z`$ with fixed $`\epsilon\gt0`$, the rank $`\lfloor|X|/z\rfloor`$ fails the proof condition already on each complete interval starting at a multiple of $z$ in the strip. In fact the level test alone fails there. Here the leading constant comes from $`D_*\le z`$, independently of the small $`\alpha`$ in (3).

### Choosing positions simultaneously

We give the additional details beyond [the first draw](exchange.md#a-set-of-necessary-positions). For every listed order and every pair of pools (including empty pools), erase those pools from the order and take its first

```math
U=\lfloor m/\sqrt L\rfloor
```

remaining positions. There are at most $`2^{3H}`$ such prefixes where $`H=\lceil(A+1)L\rceil`$. We may add the trivial order, so that there is always a prefix after any pair is erased.

Choose the optional set $P$ as before, coloring its positions independently into equal-probability parts $`P_1,P_2`$. Thus each part has marginal density $`\rho/2`$. Keep the bound on all images outside the **union** $P$. In the second condition on the draw, demand $`\rho m/256`$ points in $`P_1`$ after the two pools are removed from each large complement. Also require at least $`\rho U/4`$ points of $`P_2`$ in every prefix above. The two extra failure bounds are at most

```math
2^{(s+2)H}\exp(-\Omega(\rho m))
+2^{3H}\exp(-\Omega(\rho U))=o(1),
```

since $`U/L\to\infty`$. Use $`\alpha=\rho/2048`$ in this version. Every set just tested was fixed before the draw.

Require the original polynomial image $S$ to meet each listed prefix and small dependency set in **fewer** than $`k/(64R)`$ points. For a fixed one of these sets $V$ use $`a=\lfloor k/(128R)\rfloor`$. Eventually $`1\le a\le c`$ since $`a=\Theta_A(L/\ell)`$, and $`|V|\le U`$. By counting $a$ distinct evaluation indices with values in $V$,

```math
\begin{aligned}
\Pr[|S\cap V|\ge k/(64R)]
&\le \frac{\binom{k}{a}}{\binom{\lceil k/(64R)\rceil}{a}}
   \left(\frac{|V|}{m}\right)^a \\[0pt]
&\le (128 R/\sqrt L)^a
\le 2^{-a\ell/3}.
\end{aligned}
```

Here $`R=\Theta_A(\ell^{5/2})`$ and eventually $`a\ge 32(A+1)L/\ell`$. The last bound beats $`2^{3H}+2^H`$ in the union bound. Keep all previous requirements on $S$. Minimize $K$ outside $P$ and take $`X_0`$ exactly as before. Pad to $k$ using $`P_1`$. This preserves the face property and leaves at most $k$ points of $`P_2`$ occupied.

### One step after seeing the proofs

At a current word $X$ choose a witnessing pair if available. Empty lists of requests suffice to continue the chain if the pair is missing. Exclude the two paid pools, up to $`k/16`$ extra positions and at most $2R$ selected small dependency sets from use as additions. For the at most $2R$ selected orders take the prefixes defined with **these two pools** erased. All these sets together, including the prefixes, meet $`K\subseteq S`$ in strictly fewer than

```math
k/8+k/16+4R\cdot k/(64R)=k/4
```

positions by the two draw estimates. Hence some $`v\in K`$ avoids them all.

Take $`D=d+b`$ fresh positions of $`P_1`$ by [the greedy mask choice](exchange.md#one-extension-for-every-critical-deletion) using $`P_1`$ in place of $P$ for the greedy steps. At least $`8\alpha m`$ points remain after deleting the greedy union and the two pools. Removing $X$, the extras and the selected small dependency sets leaves at least $`3\alpha m`$, as $`2Rm/L^{3/4}=o(m)`$. Thus both mask estimates (2) of that lemma hold.

Add exactly $2R$ fresh, nonexcluded positions of $`P_2`$, including one in each selected prefix, with a common point allowed to serve several orders. To justify availability, throughout the chain at most $`k+2RT_*`$ points of $`P_2`$ have been used. Pools are already erased from the prefixes. Within any prefix, even paying for the current selection in advance, at most

```math
k+2RT_*+k/16+2Rm/L^{3/4}+2R=o(U)
```

positions are unavailable. Indeed $`k/U=o(1)`$, $`RT_*/U=O(R\log_2\ell/\sqrt L)=o(1)`$ and $`R/L^{1/4}=o(1)`$. This leaves fresh points among the $`\rho U/4`$ supplied in every prefix. Use any one of the prefixes after the same erasures for padding.

Let $Z$ be the union of the additions. For $`Y_v=(X\setminus\{v\})\cup Z`$ all signed observations on the paid inputs stay identical. In every selected order some fresh point precedes $v$ **in the original order**, since both are outside the erased pools. Move the one at $v$ there and add the remaining ones. This preserves every selected ordered test, independently for each order. Extra additions cannot spoil the count requirements for the clips. Every clip active inside its interval has a deletion avoiding $K$, and is forced above its interval. In particular a relaxation allowing extra rejections inside an interval need not be monotone there.

When a pair was chosen, the middle or lower odd proof thus gives $`r(Y_v)\ge i`$, since $`h(Y_v)=0`$. Equality preserves all exempted answers for the level proof, which would now give $`H_i(Y_v)=1`$ incorrectly. Hence $`r(X\cup Z)\ge r(Y_v)\ge i+1`$. In all cases the next word $`X\cup Z`$ is true and we can iterate. Counting strict increases gives (3).

For the slow weight test, pad the initial word using only $`P_1`$ to the desired weight $`p=iz`$. Apply the same choice with just the level proof. Since $`R=o(L/\log_2\ell)`$, the hypothesis on $d$ gives $`D_*\le z`$ eventually. The no word has weight $`p+D_*-1`$ in the same level. All other answers agree, a contradiction. This also handles the case $`D_*=z`$ when $`X\cup Z`$ itself has just crossed a level boundary.

## Limits and checks

The number of orders in (3) has a sharp scale for the following **local** phenomenon. Put $`a_0=\lfloor L/\ell\rfloor`$. The list of all conjunctions on at most $`a_0`$ positions has size at most $`(m+1)^{a_0}=n^{2+o(1)}`$. Each is a single ordered threshold. Any seed witness can be split into $`\lceil k/a_0\rceil=O(k\ell/L)`$ or fewer such chunks. The OR over valid images of the corresponding ANDs computes $h$ with rank zero. On any positive word an accepting proof uses only this many orders. Thus the order allowance cannot be raised by arbitrary factors using only these premises and polynomial list size. This example permits the explicitly enumerated outer OR, whose straightforward implementation using one alternative per polynomial has superpolynomial size. It gives no small implementation of the outer circuit. Even without ordered tests one can always allow $k$ raw ones and use the same enumeration. A further price lower bound would have to exploit how a *small* common DAG generates or shares its proofs.

The [RANK argument on native HALF-CLIQUE](https://github.com/amcnamara/research-complexity/blob/b598232b6d226cc8ed61195ed92d4e7cf39baa25/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md#advance-by-a-fixed-number-of-edges) uses two weights and rank progress with a selected comparison certificate. [RESIDUAL's ordered tests](https://github.com/amcnamara/research-complexity/blob/3a5819ec5ba55358877e8f194408dd6cd264f786/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-unions/orders.md) use a move to an earlier vacancy in a physical edge test and handle switches among alternatives. Here the hidden set comes from a minimal completion in the fixed polynomial image predicate, and a second set of optional positions survives the entire chain. Only the retained tests need survive. No graph projection, alternative switch or bound on the occurrence of a raw coordinate is needed.

[Adjacent.lean](Adjacent.lean) checks the scalar comparisons, the forced alternative, rank progress and telescoping. [Order.lean](Order.lean) proves list escape from occupancy bounds and simultaneous preservation under earlier moves. The largest axiom set is `propext`, `Classical.choice` and `Quot.sound`. The preservation lemma has none. Construction of the faces, simultaneous draws, translations of costs and asymptotics are hand arguments.

Run `python3 -B adjacent.py` here. [The test](adjacent.py) enumerates all 7581 monotone maps from the four-cube to three levels with each nonempty proper set of required positions. The 36202 stationary faces give 579232 word checks, 18156 middle losses, 76380 same-level losses and 60080 minimal activations. For 44472 of these activations the set of individually necessary positions is insufficient. Separate tests cover 92016 moves preserving all prefix counts on six positions with a signed bit fixed, and 54540 paired-order weighted inequalities on five positions, with both shared and separate gains. These finite controls test the deductions after drawing the sets. They give no asymptotic probability or price guarantee.
