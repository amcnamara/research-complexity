# Exchanging one essential position for many optional ones

**HOST · family · candidate.** For the actual K3 seed, take any polynomial collection of positive cuts for **shorter weight intervals** after deleting fixed sets of coordinates. Give a positive decoder all of them at once. Include the raw weight thresholds, even those at the boundaries of the intervals to be constructed. We test whether the decoder can assemble the two consecutive odd cuts and their common even cut for the slower rank

```math
r(X)=\lfloor |X|/z\rfloor,\qquad z=\lceil\log_2 n\rceil.
```

In the model below it cannot even separate two weights in each of many individual intervals. The same construction will also test arbitrary redesigned ranks. There is no hypothesis about cofactor recursion, proof requests at earlier calls, a query policy or gates shared between addresses.

## Parameters and access

Let $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the **least** prime at least $`L^2\ell^3`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log_2 m)`$ using the fixed [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) choices, with $`c\log_2 m\le (1/2-\gamma)k`$ for a fixed $`\gamma\gt0`$. On $m$ positions indexed by the prime field, $`h(X)`$ tests containment of an image of $`1,\ldots,k`$ under a polynomial of degree below $c$ having at least $`\lceil k/2\rceil`$ distinct values there. Call these the valid images. We have $`c=\Theta(L\sqrt\ell)`$ and $`k=\Theta(L\ell^{3/2})`$.

Fix positive constants $`A,C,\lambda`$. Use at most $`n^A`$ specified deletion sets $W$ and at most $`n^A`$ specified pools $B$ of at most $`m/128`$ positions each. Individual sets may overlap arbitrarily. We allow $`W=\varnothing`$. Put $`d\le CL`$ for an integer maximum number of weights per input interval.

* A **clipped test** has data $`Z=X\setminus W`$. For an interval of $`d'\le d`$ consecutive weights starting at $a$, it is zero for $`|Z|\lt a`$, equals $`h(Z)`$ inside, and is one at $`|Z|\ge a+d'`$. A pure count threshold has $`d'=0`$. We can even allow a test that sometimes rejects inside the interval when $`h(Z)=1`$. It may only accept there when $`h(Z)=1`$. All arguments allow every interval simultaneously. In particular a table may use both neighboring windows, all even thresholds, or a different partition on every mask.
* Initially suppose $`|W|\le m/\ell^\lambda`$ for every deletion. We give the exact relaxation for larger deletions below. Raw input positions and signals computed separately from specified sets of raw positions can also feed the decoder.
* A proof of acceptance in the positive decoder retains one true predecessor at each OR and both at each AND, stopping at true supplied signals, bits or constants. Its **direct support** contains all raw positions required outside the clipped tests. For a separately computed signal include its whole declared dependency set, or any set of ones sufficient to keep it true on all extensions. In a positive subcircuit one can instead expand the proof through that subcircuit. Shared gates may be reused. A proof stays valid on another word if all its retained signals stay true.

For the method bound on the slow rank, allow the direct support of **one** accepting proof per required positive example to lie in any one of the specified pools together with at most $`k/16`$ other positions. The pool, the extra positions, the proof and all its terms may depend on the word. The number of possible proofs or small extra sets is unlimited. The unconditional statement will identify required direct positions without imposing this allowance.

## Simultaneous exchange lemma

There are constants $`\alpha,B_0\gt0`$ depending only on the fixed parameters. Set

```math
b=\left\lceil B_0 L/\log_2\ell\right\rceil,\qquad D=d+b.
```

There exist a set $K$ of at least $`k/4`$ positions, a base true word $`X_0`$ of size at most $k$ containing $K$, and a set $P$ disjoint from $K$ with $`X_0\subseteq P\cup K`$. No union of two listed pools and $`k/8`$ further positions covers $K$. For every $`X_0\subseteq X\subseteq P\cup K`$ with $`|X|\le\alpha m`$, there is a single $D$-set $`Z\subseteq P\setminus X`$ such that **simultaneously for every** $`v\in K`$,

```math
Y_v=(X\setminus\{v\})\cup Z,\qquad
h(X)=h(X\cup Z)=1,\qquad h(Y_v)=0. \qquad (1)
```

Every listed clipped test true at $X$ remains true at **all** $`Y_v`$. This includes all starts and all permitted lengths. The extension $Z$ can be chosen at each step anew, even after previous choices. For **any** two listed pools and at most $`k/8`$ extra positions, we can require that $Z$ avoid all of them. A uniform choice from a specified remaining linear-size set works with probability $`1-o(1)`$.

### A set of necessary positions

Let $`H=\lceil(A+1)L\rceil`$, $`s=\lfloor c/(8H)\rfloor=\Theta_A(\sqrt\ell)`$. Add the empty set to each list. Consider all complements of unions of at most $s$ deletion sets. There are at most $`2^{sH}`$ such complements, allowing repetitions and padding by the empty set.

First choose a set $P$ with the following properties.

1. Every valid image has at least $`k/4`$ positions outside $P$.
2. For every listed union complement of size greater than $`m/32`$, after removing any two listed pools at least $`\rho m/128`$ points in $P$ remain, for a fixed small $`\rho\gt0`$.

Indeed take independent positions of density $`\rho`$. The first failure probability is at most $`m^c2^k\rho^{k/4}=o(1)`$ for sufficiently small fixed $`\rho`$. For the second, more than $`m/64`$ positions remain before intersecting with $P$. The lower-tail Chernoff bound and union bound give at most $`2^{(s+2)H}\exp(-\Omega(\rho m))=o(1)`$. Choose $`\alpha=\rho/1024`$.

Next choose a valid image $S$ with **fewer than $`k/8`$** positions in every union complement of size at most $`m/32`$ and every union of two listed pools. To see this, sample the $c$ coefficients independently and uniformly. At any $c$ distinct evaluation positions the values are independent uniform by interpolation. For a specified set $U$ of size at most $`m/32`$, count the $c$-sets of evaluations falling in it. Then

```math
\Pr[|S\cap U|\ge k/8]\le
\frac{\binom{k}{c}}{\binom{\lceil k/8\rceil}{c}}\,32^{-c}
\le 2^{-c}
```

eventually, since $`c=o(k)`$. There are at most $`2^{sH}+2^{2H}`$ sets to test. The mean number of equal pairs of evaluations is $`\binom k2/m=O(1)`$, so invalidity costs another $`o(1)`$. Fix a successful draw. These estimates precede all input-dependent choices.

Take $`K\subseteq S\setminus P`$ inclusion-minimal with $`h(P\cup K)=1`$. Each witness requires at least $`k/4`$ points outside $P$, so $`|K|\ge k/4`$. The pool assertion follows from the strict $`k/8`$ bound. Choose as $`X_0`$ any valid image inside $`P\cup K`$. By minimality it includes all of $K$, and **every** true subset of $`P\cup K`$ must include all of $K$. Therefore (1) holds for any admissible $Z$. In particular no union of at most $s$ masks avoiding $K$ can leave a complement of size at most $`m/32`$, as that complement would contain $`K\subseteq S`$.

### One extension for every critical deletion

Among masks disjoint from $K$ choose one at a time for $s$ steps, maximizing the number of newly covered positions of $P$. Write $U$ for their union. By the preceding properties $`P\setminus U`$ still has at least $`8\alpha m`$ elements after removing the specified two pools. Every mask avoiding $K$ covers at most $`m/s`$ remaining positions of $P$, since the successive maxima cannot increase and their sum is at most $m$. For a current word $X$, draw $Z$ uniformly without replacement from $`P\setminus(U\cup X)`$ excluding the two pools and extra positions. At least $`3\alpha m`$ positions are available since $`k=o(m)`$.

For any fixed mask avoiding $K$, the probability that at least $b$ chosen positions belong to it is at most

```math
\binom D b (1/(3\alpha s))^b
\le\left(\frac{\mathrm e D}{3\alpha bs}\right)^b
\le \ell^{-b/4}.
```

The last step uses $`D/b=O(\log\ell)`$ and $`s=\Theta_A(\sqrt\ell)`$. For any listed small deletion, even one meeting $K$, the probability of $`Z\subseteq W`$ is at most

```math
(1/(3\alpha\ell^\lambda))^D\le\ell^{-\lambda D/2}.
```

For example take $`B_0=16(A+1)(1+1/\lambda)`$. Union bounds give a simultaneous choice with

```math
|Z\setminus W|\ge d+1\quad(W\cap K=\varnothing),
\qquad |Z\setminus W|\ge1\quad(|W|\le m/\ell^\lambda). \qquad (2)
```

Now a true clipped test at $X$ is either already above the interval or uses $`h(X\setminus W)=1`$ inside it. In the first case it retains at least its old weight by (2), even after losing $v$. In the second case $W$ avoids $K$ by minimality. Its weight increases by at least $d$, putting it above the interval. The same $Z$ works for every choice of $v$ and every such test. This proves the lemma.

## First test on two slow weight intervals

Use $X$ of any weight $p$ with $`k\le p\le\alpha m`$, padding $`X_0`$ inside $`P\cup K`$. Suppose a decoder accepts $X$ and rejects all seed no words at weight $`p+D-1`$. If all direct signals have positive certificates, every accepting proof at $X$ must expose **each** $`v\in K`$ in its direct support. Otherwise every direct certificate stays true at the corresponding $`Y_v`$ and all clipped inputs survive by the lemma. For arbitrary Boolean signals the same implication holds for a proof whose dependency sets are covered by the stated pool and extras. Choose $Z$ **after** the proof, avoiding that support. Then on losing a point outside it all those inputs stay identical. Both cases exclude a proof within the allowance since the support misses some $v$. The conclusion holds even for a test required to be correct on only the two weights.

**Correction to the first checkpoint.** Paying for the dependencies of a signed signal alone did not justify survival in the original proof at `9a71e6464`. For example a negative literal on a newly added bit turns off. The added avoidance condition and the smaller constant in the strip above supply the missing step. Unrestricted exposure without avoidance here concerns certificates of ones.

For $`z=\lceil L\rceil`$, define $`E_i=[r\ge i]`$ and $`G_i=[2r+h\ge2i+1]`$. On this rank $`E_{i+1}`$ is the threshold at $`(i+1)z`$ and $`G_i,G_{i+1}`$ are exactly the two clipped tests on successive intervals of $z$ weights. If $`z\ge D`$ take $`p=iz`$ in the strip with the next interval also inside. Both $X$ and $`Y_v`$ have rank $i$. They agree on the entire even table and **all odd answers except the one being tested**. The implication holds at the next interval as well by shifting $p$ by $z$. Thus even if the other comparisons of this proposed rank are given for free on the original data, they cannot fill the missing odd answer by this rule. This includes any acyclic sharing of earlier **answers**. If an internal wire gives a different observation it must be covered in its own right.

For any fixed $`\epsilon\gt0`$, $`d\le(1-\epsilon)z`$ implies $`z\ge D`$ eventually. More precisely the maximum length a decoder satisfying the proof condition can fill in the strip is at most $`d+O_{A,C,\lambda}(L/\log\ell)`$ weights. This is an obstruction to gaining even a fixed fraction at the target scale by positive combination of shorter tests in this model. It does not follow from the number of addresses alone. Buying polynomially many independently feasible cuts at one price would also buy the table.

## What can be weakened

The first conclusion in (2) holds for **all** listed deletion sizes. For larger masks allow above-interval activations in a proof as follows. Either retain a direct certificate such as $`a+d'`$ surviving ones outside the mask when that number is positive, or count all positions on which the activation depends in the direct support. An activation inside the interval needs no such payment regardless of mask size. For above-interval activations of arbitrary masks the extra requirement is genuine. A count of one outside the complement of a singleton reads a raw bit. The second conclusion of (2) gives a free alternative precisely for the small deletions in the theorem.

The direct support rule places no limit on decoder depth, fan-out, sharing or total proof count. It permits an arbitrary Boolean signal reading one listed pool if the entire pool is paid for in the support. All statements hold even if the listed clipped predicates are free inputs. If they have positive implementations, their gates and all other actual gates must be included once in the total price. An arbitrary circuit can always read raw data without using these helpers. Such a design need not have a proof with small direct support.

## Prior inputs and verification

The [ROOT deletion argument](https://github.com/amcnamara/research-complexity/blob/75b964a823541d0be507a819ed1f57e1bfd49f4c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-margin/barrier.md#proof) supplies the short-union counting idea. [ROOT's proof-request refinement](https://github.com/amcnamara/research-complexity/blob/349be22e5fe0ae5c40e9662e107239d1991d1d1a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests/menu.md) permits changing signed proofs under cumulative deletions. Here the decoder may combine all final clipped predicates in parallel with arbitrary positive gates. We use a minimal set outside one optional pool and a common extension forcing the automatic answers. There is no obligation to continue any negative request. Compare [RANK's exchange argument for native HALF-CLIQUE](https://github.com/amcnamara/research-complexity/blob/b598232b6d226cc8ed61195ed92d4e7cf39baa25/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/slices.md). The present seed does not start with a prescribed hidden clique or optional edges.

[Mask.lean](Mask.lean) proves the greedy residual count `Adjacent.Mask.remaining` and the two-case exchange `keep`, with `propext` and `Quot.sound`, and the positive proof induction `transport` with `propext`. For the last statement take the common premise to be survival of the retained leaves. The greedy choice and its translation to the list bound, the simultaneous estimates, and the application to circuits are hand proofs.

Run `python3 -B exchange.py` here. [The control](exchange.py) checks 1428480 greedy bounds and uses actual affine images for three primes, with interval lengths through two and extension size four. An initial choice of all even positions for the optional pool already contained a valid image. The test now takes a losing pool of the specified size before minimizing the required positions. Across 61 distinct required sets it accepts 1429 of 3264 candidate extensions by the finite sufficient conditions. All 246764 loss and mask pairs preserve every tested cut. All 5284 exchanges fail for an extra threshold reading just the lost position, illustrating the large-deletion exception. The small samples do not check the asymptotic existence probabilities.

The signed control finds a negative literal that changes in each of the 5284 exchanges before imposing avoidance. Across 796248 choices of an exchange and two declared inputs disjoint from its changed positions, all declared values are preserved.
