# Paying for shared anchor predicates

A circuit can generate signed signals once and feed them into a factored positive circuit. No list of global witnesses or explicit anchor sites is required. Which signals can suffice? For the [large allocation](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/scale.md) there is an exponential lower bound with the following interface, subject to the stated seed hardness. There is also a consequence for **every** cheap score, without the interface.

## Model and conclusion

Keep [the source and deletion](levels.md) unchanged. Fix $`c\ge1`$ and use $`L=\lfloor\log_2 N\rfloor`$, $`d=\lfloor\log_2 L\rfloor`$, $p=L-d-c$, $`Q=2^p-1`$. All gates, including the shared preprocessing and at most $p$ NOTs, count towards the size $s$. Write the target as a positive DAG on the raw inputs and the outputs of an arbitrary shared DAG, called the bank. It can share gates with the positive part. Every path carrying the effect of a NOT into the positive computation must go through a declared signal. The only signed signals supplied to that computation are of two types.

* **Unconditional upper anchors.** For any fixed edge set $D$, supply $`[x\cap D=\varnothing]`$. The set may have **any** size, including one. This is membership below the upper anchor $`\bar D`$. Each supplied bit must really be computed on every input. Lower-anchor membership and $`[x\nsubseteq b]`$ are positive and may be used directly.
* **Local signals.** Allow any functions of at most $w$ raw inputs each, even using different sets of inputs. Also allow $`G(x)\land[x\cap D=\varnothing]`$ where $`|D|\le w`$ and $G$ is an arbitrary positive guard. Charge positive implementations of the guards in $s$, with sharing. A more general condition and the exact cost needed are given below.

Here the bank can use more complicated internal wires. No assumption is made on how it produces the signals with the common NOT budget. The final positive DAG can implement arbitrary shared sums, products and compositions. In particular it can make implicit choices among exponentially many conjunctions. An indexed positive evaluation used at a fixed query, or with the query copied from $x$, is covered if its **actual** signed inputs after substitution satisfy these conditions.

**Claim.** There is a constant $`\delta_c\gt0`$ such that, even mixing the two types, $`w\le\delta_c L`$ forces $`s\ge 2^{\Omega_c(N^{1/3})}`$ for all large $N$. For bounded $w$ a polynomial implementation through this interface requires $`2^p=\Omega(N)`$ if $p$ is varied. The original quadratic source uses only the first type at $L-c$ NOTs, as its positive evaluator consumes the complemented literals of the first $`2^{L-c}-1`$ inputs.

In the unrestricted model, any proposed polynomial circuit for the positive cuts of $2R+F$ at these parameters must give a rank $R$ with exponentially many maximal zeros of one rank cut on a single seed. It must also have long intervals of constant rank near certain upper endpoints, quantified [below](bank.md#consequences-for-every-global-score). Those conditions alone permit cheap circuits for the rank cuts.

## Two finite tools

Write $`\Sigma_n(b)=\sum_{j=0}^{\min(n,b)}\binom nj`$. For comparable inputs a decrease of **any** wire forces a strict increase of the shared transcript rank $`R\in[0,Q]`$. Indeed the first changed NOT input has all previous inputs unchanged and can only increase. If no NOT input changes, the frozen computation is positive. This is the simultaneous chain bound of [Markov](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/Inversion/Markov.lean#L16-L76), with the explicit rank of [Fathi, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). Restricting the cube preserves both properties. The two tools use this same rank in different ways.

### A family of arbitrary upper anchors

Suppose a face has $n$ free positions, with rank range of length $b$ measured by the difference of endpoint ranks. Consider any family $`\mathcal D`$ of unconditional supports on that face. Remove constant signals. Let $`\mathcal U`$ contain all unions of members of $`\mathcal D`$, including the empty union. Then

```math
|\mathcal U|\le\Sigma_n(b).
\qquad (1)
```

If $W$ is shattered by $`\mathcal U`$, each singleton trace on $W$ is already realized by one of the generators. From the bottom of the face add $W$ one element at a time. At each step the corresponding generator's signal drops. This costs at least $`|W|`$ units of rank. Apply [Sauer's trace bound](https://doi.org/10.1016/0097-3165%2872%2990019-2) to the union family. In particular the charge is independent of the number of occurrences of the same signal.

At input $x$, clearing the union of **all** currently true supports leaves $x$ unchanged. On all inputs whose high positions avoid that union those signals remain true. This explains why unions suffice in (1).

### Removing a few positions at the top

For a family of signals $h$, use the following hypothesis on each interval $[x,t]$. If $h(x)=1$ and $h(y)=0$ somewhere with $`x\subseteq y\subseteq t`$, there are $`x\subseteq u\subseteq v\subseteq t`$ with

```math
|t\setminus u|\le w,\qquad h(u)=1,\qquad h(v)=0.
\qquad (2)
```

For a function of $w$ bits keep its bits as in $x$ and raise all other bits to $t$ to obtain $u$. Then raise its bits to the values in $y$ to obtain $v$. For a guarded absence test remove $D$ from $t$ to obtain $u$, then add the positions of $y$. The positive guard stays true. More generally, it suffices that a certificate at $x$ and an opposite certificate at $y$ require at most $w$ **distinct zeros** between them. Remove those zeros from $t$, then adjoin $y$.

There is an upper point $`T\in[x,t]`$ with

```math
|t\setminus T|\le w(R(t)-R(x))
\quad\text{and}\quad
h(x)=1\ \Longrightarrow\ h(y)=1
\quad (x\subseteq y\subseteq T)
\qquad (3)
```

for every such signal simultaneously. While the conclusion fails, replace the current top by $u$ from (2). This removes at most $w$ positions and strictly decreases its rank, since $`R(u)\lt R(v)\le R(t)`$ for the current top. The bottom never changes. There is no charge per signal.

On a face of free positions, with the other inputs already fixed, define the **positive test** for a fixed top $T$ by

```math
h_T(z)=[\,h(y)=1\text{ for every } z\cap T\subseteq y\subseteq T\,].
\qquad (4)
```

It is increasing in $z$, is bounded above by $`h(z\cap T)`$ and equals one whenever $h(z)=1$ and (3) holds for $x=z$. Further removal of positions outside $x$ preserves this guarantee. For unconditional anchors (4) is a constant. For a guarded absence test it is zero if the top violates the absence condition, and otherwise just $`G(z\cap T)`$ on that face. For a $w$-bit function it can be tabulated by a positive DNF of at most $`2^w`$ terms, each using at most $w$ inputs.

The general version needs (2) and a bound on the positive cost of (4). A monotone function has no decreases and can have very high positive cost, so (2) by itself would be inadequate. Let $S$ bound the cost of one copy of the final positive DAG with the signal replacements (4) and masked inputs, including constants. For the two stated types we may use

```math
S=4(s+N+2)(w+1)2^w.
\qquad (5)
```

There are at most $s+N+2$ distinct signal wires. The fixed input values and masks need two constants and wiring. The positive guards are evaluated at one common masked input per copy. This counts the simulation as well as requiring the original bank to fit $s$.

## Two sweeps through the same blocks

Fix everything outside the $`a=\lfloor(2^{L-c}-1)/(2A)\rfloor`$ additional seeds high. Their disjoint blocks $`V_1,\ldots,V_a`$ have $A$ edges each. The resulting function is the AND of $a$ copies of one increasing predicate $g$, with $`g(V_i)=1`$. Put $`\mu`$ equal to the minimum number of positive binary gates for $g$, allowing the two constants free in this lower-bound parameter only. Let $m=aA$. The following finite inequality is independent of the hardness premise.

```math
(\mu+1)^a
\le (S+1)^a\,\Sigma_m(Q)\,\Sigma_m(wQ).
\qquad (6)
```

**First sweep, accounting for unconditional supports across blocks.** In the slice for $i$ put earlier blocks low, later blocks high. Let $`b_i`$ be the rank range in this slice. These ranges sum to at most $Q$ by filling the blocks in reverse order from the bottom. For the supports with no position in a later block, take their traces on $`V_i`$ and form the family $`\mathcal U_i`$ of all their unions. We have already removed supports forced false by the initial high restriction. All these trace signals are available on the slice, so (1) gives

```math
\prod_i|\mathcal U_i|\le\prod_i\Sigma_A(b_i)\le\Sigma_m(Q).
```

The last inequality counts choices of subsets of the disjoint blocks by their union. The same $`\mathcal U_i`$ works when the earlier blocks are fixed arbitrarily. Some supports may become constantly false, but no new trace is needed. This is why a mask may cross any number of blocks.

**Second sweep, charging the local signals.** Start with every block high. At step $i$, retain the earlier choices and keep later blocks high. On $`V_i`$ choose an accepting input minimizing the rank of the whole string. Fix it and continue. Write $`r_i`$ for the decrease from the preceding string. These decreases telescope to at most $Q$. In this slice **every** accepting input $x$ on $`V_i`$ has rank at most $`r_i`$ below the slice top. It follows that

```math
\prod_i\Sigma_A(wr_i)\le\Sigma_m(wQ).
```

This uses the descending choice of an accepting context, as in the [earlier finite AND argument](https://github.com/amcnamara/research-complexity/blob/0c76b2a426fec926ef03a2df8925f0825a223ff8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-forbidden/finite.md#spending-negative-votes-from-above). Here it budgets the cost of retaining active signals over **all** accepting points of each successive slice.

**One positive circuit on an entire slice.** In that second sweep the correct output on slice $i$ is exactly $g$. Take all possible tops

```math
T=V_i\setminus(U\cup W),\qquad
U\in\mathcal U_i,\quad W\subseteq V_i,\quad |W|\le wr_i .
```

For each, apply the final positive DAG at $`z\cap T`$ with its signed inputs replaced by (4). OR these outputs. A term accepting $z$ implies actual acceptance at $`z\cap T`$, by positivity in the signals. Monotonicity of $g$ now gives acceptance at $z$. Conversely, for any accepting $x$, take $U$ to be the union of the traces of all active unconditional supports. Take $W$ from (3) applied to the other signals. Neither removes an element of $x$. Throughout $[x,T]$ every signal true at $x$ remains true. Formula (4) thus loses no true signal at $x$. That term accepts. Counting the final OR gives

```math
\mu+1\le(S+1)|\mathcal U_i|\Sigma_A(wr_i).
```

Multiply over $i$ to obtain (6). The circuit charged by this proof may copy the entire positive computation in each term. The lower bound allows the original to share it completely. Both sweeps act on **one** globally fixed bank.

### Substitution for the large host

Only now assume the [explicit seed premise](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/host.md) using the [upstream graph theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Explicit.lean#L38-L69) and the conversions recorded there. For a fixed $`\lambda\gt0`$ and all large $A$, we have $`\log_2(\mu+1)\ge\lambda A`$, reducing $`\lambda`$ if necessary for the two constants. This is the sole external hardness input.

Here $`A=\Theta(N^{1/3})`$, $`m=\Theta_c(N)`$ and $`Q=O_c(m/L)`$. For $`0\le u\le 1/2`$, $`\Sigma_m(\lfloor um\rfloor)\le 2^{mH_2(u)}`$, by weighting the sum with the binomial probabilities at parameter $u$ (the endpoint zero is immediate). Here $`H_2`$ is binary entropy. Thus $`\log_2\Sigma_m(Q)=o(m)`$. Choose $`\delta_c`$ small enough that $`w\le\delta_c L`$ ensures $`\log_2\Sigma_m(wQ)\le\lambda m/4`$. Taking logs in (6) gives $`\log_2(S+1)\ge\lambda A/2`$ eventually. In (5) the cost beyond $`\log_2(s+N+2)`$ is $O(L)=o(A)$. This proves the claim. For fixed $w$ the two sums would both cost $o(m)$ bits on any subsequence with $`2^p=o(N)`$, giving the variable-budget conclusion as well.

## Consequences for every global score

Drop the bank assumptions. Suppose **one** increasing $`R\in[0,Q]`$ has all cuts of $2R+F$ at positive cost at most $C$ each. This includes a target of size $s$ via the [frozen cuts](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/progress.md#the-rule-and-its-scope) at $C=s+2$. Even if each cut is built separately the [decoder](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/mixed.md#what-changes-with-a-global-commitment) costs at most $2(Q+1)C+4Q+p+2(Q+1)+2$. If there is one positive DAG of size $C$ for all cuts, replace $2(Q+1)C$ here by $C$.

In any slice isolating $g$ with all other blocks accepting, abbreviate the restricted rank by $R$. Let $`\mathcal T`$ consist of the yes points $T$ at which **every** single additional edge raises $R$, including the full block by convention. Each yes $x$ extends to such a point of equal rank by maximality. The positive identity

```math
g(z)=\bigvee_{T\in\mathcal T}
[\,2R(z\cap T)+g(z\cap T)\ge 2R(T)+1\,]
\qquad (7)
```

uses one odd cut per top. Each term is sound since $`R(z\cap T)\le R(T)`$, and an equal-rank extension gives completeness. Hence $`|\mathcal T|\ge(\mu+1)/(C+3)`$, allowing two constants for each restriction. The same argument works for **any** list of tops providing equal-rank extensions to all yes points.

If $C$ is polynomial, for some $`j\lt Q`$ the single even cut $`[R\ge j+1]`$ has $`2^{\Omega(A)}`$ distinct maximal zeros on this slice, themselves yes points. Indeed at most one top has rank $Q$, and each other top of rank $j$ is such a maximal zero. A positive CNF written in raw coordinates for that cut needs at least that many clauses. At a maximal zero the support of any falsified clause must be its entire complement, since adding any missing bit must satisfy it. This lower bound also applies to an explicit list of principal downsets covering exactly the zero set. A factored computation, such as one computing a weight threshold, can have exponentially many maximal zeros.

There is a further necessary condition using the retained budget. Take a second-sweep slice with $`r_i\le Q/a=O_c(A/L)`$. For a small fixed $`\eta\gt0`$, there are at most $`\Sigma_A(\lfloor\eta A\rfloor)`$ tops missing at most $`\eta A`$ bits. Choose $`H_2(\eta)\lt\lambda/2`$. Exponentially many members $x$ of $`\mathcal T`$ therefore miss more than $`\eta A`$ bits. For **each** such $x$ start at the full block and, whenever possible, lower the current top to a strictly smaller rank above or at $x$, removing at most $`w_0=\lfloor\delta'_c L\rfloor`$ positions. Choose the fixed positive $`\delta'_c`$ so that $`w_0r_i\le\eta A/2`$. The procedure stops at a top $t$ strictly above $x$. Thus $`R(t)\gt R(x)`$, yet

```math
R(y)=R(t)\quad\text{for every }x\subseteq y\subseteq t
\text{ with }|t\setminus y|\le w_0 .
\qquad (8)
```

In particular a rank that always admits a nearby decrease on each nonconstant yes interval fails. On this interval a zero certificate at $x$ of the even cut $`[R\ge R(t)]`$ must require more than $`w_0`$ zeros. Otherwise set all remaining bits to their values at $t$. For an actual transcript, some NOT output drops between $x$ and $t$, and no wire drops along comparable pairs in the top layers in (8). Different $x$ may lead to the same $t$. These conclusions use no restriction on the positive gate DAG.

### Exact boundary

The original [upper-anchor comparison](https://github.com/amcnamara/research-complexity/blob/2f5d4b1f1599d7f6e02602ea31b8f6bed7ba940a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-overlap/progress.md#forcing-a-safe-reply) uses $`[x\nsubseteq b]`$, which is positive. It need never materialize the negative membership signal. The [fixed projection obstruction](mask.md) directly addresses those clipped comparisons. The present bank theorem addresses supplying negative information to a positive computation, including explicit upper memberships. It does not say every way to combine positive tests uses this information.

In fact allowing **arbitrary antitone signals** at the boundary would cover the whole question. Given cheap positive score cuts, use their even cuts and $p$ NOTs to recover exact rank flags. OR the flags below $j$ to supply $`h_j=[R\lt j]`$ for $`1\le j\le Q+1`$. All these antitone wires together take at most $Q+1$ extra binary gates by a shared prefix. The final positive output is

```math
\bigvee_{j=0}^Q \big([2R+F\ge 2j+1]\land h_{j+1}\big).
```

This has the same polynomial charge as the decoder up to the prefix. Conversely any retained circuit supplies cheap cuts. Even $`[|x|\lt n]`$ on $n$ bits costs one NOT after an AND, although its expression as an OR of $n$ separate complemented literals would require $n$ units of shared rank if all those literals were supplied as wires. Replacing a factored signal by a list of its ideals without paying to expose them is unjustified.

## Checks and comparison

The role of [Sauer's lemma](https://doi.org/10.1016/0097-3165%2872%2990019-2) here is to count **unions of supports** of simultaneous upper-anchor wires. The earlier [shift-mask use](https://github.com/amcnamara/research-complexity/blob/d53853bac8e7e9c704802e7f8b29ae3104d067b0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-nonabelian/masks.md) bounds availability by disjoint resources. Here realizable singleton traces charge rank on an increasing chain. The certificate version of (2) uses the usual notion of a [forcing partial assignment](https://cs.mcgill.ca/~hatami/Boolean_function_analysis.pdf#page=45). Trimming uses actual rank changes across a whole family, with no assumption about the number of sensitive blocks of a single function at a fixed input.

[Bank.lean](Bank.lean) checks the singleton-trace argument, the Sauer bound, expansion for unconditional supports, the trimming lemma, the general positive expansion and (7). For (1) subtract the bottom rank before using `bank_count`. The check uses mathlib at `3b556f815b813d7d43e156c4ffc2c07abb413ce0` in the [pinned scratch build](https://github.com/amcnamara/research-complexity/blob/bf6b132256758aaf731d17ec3d3ff73bc102461d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/build.md), Lean 4.38.0-rc2. All six axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The application of the two sweeps, interface, gate prices, seed dependence and asymptotics are hand arguments.

From this directory with `scratch` the absolute path to that build and elan on PATH run

```sh
python3 -B bank.py
file="$PWD/Bank.lean"
export ELAN_HOME="$scratch/elan"
export LAKE_CACHE_DIR="$scratch/lakecache"
export LEAN_NUM_THREADS=3
export MATHLIB_CACHE_DIR="$scratch/mathcache"
cd "$scratch/frontier"
lake build Mathlib.Combinatorics.SetFamily.Shatter Mathlib.Algebra.Order.BigOperators.Group.Finset
lake env lean "$file"
```

[bank.py](bank.py) checked all 128 families of nonempty supports on three bits, then the 32,896 unordered pairs with repetition of all Boolean tables on three bits across 888,192 faces. It checked both sweeps with crossing masks and a guarded test over all 32,768 four-bit families and with a guard and parity over all 1,953 pairs of distinct nonempty six-bit masks. Of the slice covers, 4,408 and 470 respectively used proper subfamilies of possible tops. Finally it checked 3,200 comparisons in (7) for all monotone one-bit ranks and outputs on three bits. These are finite controls.
