# Forcing many cumulative sets from actual proof requests

The [previous menu argument](../sim-root-margin/barrier.md#what-the-menu-must-cover) tested deletions for every prescribed list of missing positions, or a specified fraction of the lists inside every large set. A signed circuit can have a proof needing only some of its negative literals. We allow a different proof on every input, at every call and on every history. The bound below uses just **one actual request per step** of a chosen path. It matches the earlier order without the all-literal guard.

## The representation tested

Use the [fixed seed, lengths and constants](requests.md#setup-and-exact-scope). Write $`L=\log n`$, $`\lambda=\log m`$, $`\tau=\log\lambda`$. Fix a weight $`2am\le p\le3am`$ and a depth $`1\le d\le c`$. The desired positive separator may be required to accept just the seed yes inputs at $p$ and reject just the seed no inputs at $p+d$. No other output is prescribed. For the **method** require the following low-side explanation for every accepted yes input $X$ at weight $p$.

1. A call has a cumulative deletion set $W$ from a common menu $`\mathcal W`$, starting with the empty set. Its remaining domain is $`B=[m]\setminus W`$ and its data are $`z=X\setminus W`$. The menu counts all distinct intermediate and terminal sets. Other state, including weight targets, can vary even for the same $W$.
2. Before depth $d$, use any paid signed implementation $P$ at that state and any proof $T$ satisfying [equation (1)](requests.md#setup-and-exact-scope). This is a proof on **true signs**. Only positions in $`T\cap B`$ need a response. Grounded positions are free. We even permit up to $`\lfloor\zeta c\rfloor`$ of these distinct live requests to be excused. For every unexcused $i$ provide a continuation with deletion set $`W'\supseteq W\cup\{i\}`$. The same child can serve many requests. It may erase present bits and may use a new proof and a new witness.
3. At depth $d$, or if there are no unexcused requests before then, justify termination. It suffices that $h(z)=1$. We allow the weaker test that for **some** $`|z|\le v\le\min(|B|,|z|+d)`$ every extension of $z$ to weight $v$ inside $B$ is true. In particular a positive terminal signal on $B$ accepting $z$ and rejecting the seed no inputs just at $v$ supplies this by monotonicity. A signed proof of the actual residual seed supplies the first test immediately. A node ending early must still satisfy step 2.
4. For internal signed implementations use [condition (3)](requests.md#setup-and-exact-scope) on complementary literals. Every signed circuit for the residual seed qualifies, regardless of its behavior on inconsistent signs. This condition concerns the underlying implementation. We do **not** require global rejection from its compiled positive replacement.

Let $`P_*`$ bound the price, enlarged to at least $n$. Charge the actual binary gates with fan-out free, including the signed sources, all choices, guards and replacements. Require at most $`P_*`$ cumulative sets and at most $`P_*`$ available signed implementations per set of size at most $`P_*`$ each. One may count the sources within the common gate list. For the lower bound even separate allowances suffice. We can give away the routing of justified proofs for the count. A realization as a circuit must wire all routing at the charged price. We do not count syntactic proofs, unfold the DAG for size, or charge one gate per history.

These hypotheses describe a necessary feature of a class of constructions. Having an explanation alone would not prove that an output separator is sound. A proof using a negative signal at a position where the actual bit is one does not supply (1). A response scheme representing many different $W$ implicitly without a bound on their number can also lie outside the class.

## Claim

With $`H=\log P_*`$ there is a fixed $`\epsilon\gt0`$ such that, eventually,

```math
H\,2^{H/d}\gt\epsilon c .
\qquad (1)
```

This is unconditional for the method. In particular $`P_*\le n^C`$ for a fixed $`C\ge1`$ forces

```math
d\le(2C+o(1))L/\tau .
\qquad (2)
```

Indeed $`c=\Theta(L\sqrt\lambda)`$, so $`2^{H/d}=\Omega_C(\sqrt\lambda)`$. If $`d\ge b_0L`$ for any fixed $`b_0\gt0`$, even $`H\le b_0 L\tau/4`$ fails (1), since $`\tau\lambda^{1/4}=o(\sqrt\lambda)`$. Such a depth therefore requires $`2^{\Omega(L\tau)}`$ price.

## Proof

Suppose $`H2^{H/d}\le\epsilon c`$. Take $a$ sufficiently small in the [request estimate](requests.md), reducing $`\delta`$ there to be at most $1/128$. Use

```math
b=\lceil P_*^{1/d}\rceil,\qquad
s=\lceil b/\delta\rceil .
```

We will invoke an explanation of depth $d$ at most $s$ times on **different words of weight $p$**. Then $`sH=O_\delta(\epsilon c)`$ and $`s=O_\delta(c/L)=O_\delta(\sqrt\lambda)`$. Thus $`sc=o(k)`$. All choices of small constants below precede $`\epsilon`$.

### The one request to follow

Fix a union $U$ of sets taken at previous invocations. It need not be a paid deletion set. Suppose $`|[m]\setminus U|\gt m/32`$. Call a menu member $W$ small for this invocation if

```math
|W\setminus U|\le \delta m/b .
```

For any small current $W$, let $`\mathcal F(W)`$ be **all** small menu members containing $W$. It contains $W$ itself. Define the frequent positions to be those outside $U$ lying in at least $`|\mathcal F(W)|/b`$ of these members. Double counting incidences bounds their number by $`\delta m`$. Their definition uses only $U,W$ and the menu. It does not filter by whether a continuation will actually work on this input.

Suppose every available proof at every visited small $W$ needs more than $`\zeta c`$ live negative positions outside $U$ and outside this frequent pool. There is an unexcused request $i$ among them. Follow its response $W'$. If that is small then

```math
|\mathcal F(W')|\le
 |\{Z\in\mathcal F(W):i\in Z\}|\lt|\mathcal F(W)|/b .
\qquad (3)
```

The node cannot stop early while small. Staying small through $d$ steps would leave fewer than $`P_*/b^d\le1`$ candidates, impossible. Once large, continue the chosen explanation to any permitted end. Deletions only accumulate. The result is a terminal $W$ adding more than $`\delta m/b`$ positions to $U$. No step needs a child at a position unused by the chosen proof.

### A common random choice for all invocations

Sample $Y$ as in the request estimate and independently permute the $m$ positions uniformly. Let $`R_*`$ be the first $`\lfloor4am\rfloor`$ positions of the permutation. For a set $J$ of indices in this prefix, write $`R_J`$ for the positions with those indices. A fixed $J$ gives a uniform set of its cardinality, independent of $Y$.

We specify in advance the choices over which to take union bounds.

* For each ordered sequence of at most $s$ menu members keep its union $U$ and a set $E$ of extra filler positions, both initially empty. On appending a member $W$, take the first $4c$ coordinates of $`[m]\setminus(W\cup E)`$ in **fixed coordinate order**, or all if fewer. Denote this set by $`C_W`$, with dependence on the sequence understood. Update $`E'=E\cup C_W`$ and $`U'=U\cup W`$. Thus $`|E|\le4cs=o(k)`$.
* For $J$ start with any prefix. Each update may add an initial segment of the missing indices in increasing order, or remove a consecutive block in the ordered list of current indices. Empty changes are allowed. Retain sizes from $`\lceil am\rceil`$ through $`\lfloor4am\rfloor`$. These rules give at most $`(m+1)^{O(s+1)}`$ possible index sets. A subsequent decision to use one of them can depend on the entire sample.

The number of combinations, even with one extra pair of a current $W$ and a signed implementation, has log at most

```math
(s+O(1))H+O((s+1)\log m)=O_\delta(\epsilon c)
\qquad (4)
```

since $`\log m=o(L)`$. With sufficiently small $`\epsilon`$ the following events hold simultaneously with positive probability.

**Image and filler bounds.** The image $Y$ qualifies. Every union $U$ above whose complement has size at most $m/32$ satisfies $`|Y\setminus U|\lt k/4`$. Indeed the failure for one complement is at most $`4^{-c}`$ by counting $c$-subsets of evaluations as in [the earlier estimate (5)](../sim-root-margin/barrier.md#proof). Also $`R_*`$ meets every valid witness in fewer than $k/8$ points, since the failure probability is at most $`m^c 2^k(4a)^{k/8}=o(1)`$ for small $a$. For every $`C_W`$ of size $4c$ we have

```math
|Y\cap C_W|\lt c,\qquad |R_*\cap C_W|\lt2c .
```

The two failure probabilities for each fixed set are at most $`\binom{4c}c(k/m)^c`$ by interpolation and $`\binom{4c}{2c}(4a)^{2c}`$ by sampling without replacement. These are exponentially small in $c$. No assertion about independence of these events is needed.

**Request bound.** For each sequence before the next invocation, consider all its possible $J$ and all small current $W$ while $`|[m]\setminus U|\gt m/32`$. Use the [request estimate (2)–(4)](requests.md#setup-and-exact-scope) with

```math
B=[m]\setminus W,\quad
D=[m]\setminus(U\cup W\cup E),\quad
E_{\rm fixed}=E\setminus W,\quad R=R_J .
```

Let $A$ be the frequent positions intersected with $D$. Then $`|D|\ge m/128`$ eventually, since $`|W\setminus U|\le\delta m`$ and $`|E|=o(k)`$. The residual data are exactly

```math
X\setminus W=(Y\cap D)\cup(R_J\cap B)\cup E_{\rm fixed},
\qquad X=(Y\setminus U)\cup R_J\cup E .
\qquad (5)
```

Positions of $U$ may reappear as fillers. They no longer disclose any active image bits in (5). The bound applies to every prescribed signed implementation since $`H\le\epsilon c`$. After (4) the union of exceptional probabilities is still $o(1)$ by reducing $`\epsilon`$ relative to the constants of the estimate. Thus every actual proof has more than $`\zeta c`$ requests in $`D\setminus A`$. These are live, absent, fresh and infrequent, exactly what (3) needs.

### Keeping weight and acceptance while changing proofs

Fix a sample with these properties. Initially take a prefix $J$ making $`X=Y\cup R_J`$ have weight exactly $p$. It exists by unit increments and the margins in the choice of $p$. The image ensures acceptance.

Given a true word $X$ as in (5) of weight $p$, follow (3) until the terminal set $W$ is large. We show that

```math
X_*=(Y\setminus U')\cup R_J\cup E'
\quad\text{is true and}\quad |X_*|\le p+4c .
\qquad (6)
```

It contains $`z=X\setminus W`$. If that word is true this suffices. Otherwise use the terminal test. If $`|C_W|=4c`$, the two intersection bounds and $`C_W\cap E=\varnothing`$ leave at least $c$ fresh positions of $`C_W`$ outside $X$. They supply the required extension inside $B$ because $`v-|z|\le d\le c`$. If fewer positions were available, $`B\subseteq E'`$, so the extension still fits inside $`X_*`$. This proves truth. For size, removing more of $Y$ can only decrease weight and we added at most $4c$ positions. For genuine true terminal remainders the whole extra set construction may be omitted.

If $`|X_*|\le p`$, extend $J$ by the first missing indices until reaching $p$. The full reservoir has more than $p$ positions. If $`|X_*|=p+t`$ with $`1\le t\le4c`$, choose any witness $S$ inside $`X_*`$. In the ordered list $J$ there are $`3k+1`$ disjoint blocks of length $t$ eventually, since $`(3k+1)4c=o(m)`$ and $`|J|\ge am`$. Some block avoids $`S\cup Y\cup E'`$, which has at most $3k$ points. Here avoidance means that the **positions** at those indices miss the indicated sets. Removing the block decreases the weight by exactly $t$ and preserves $S$. In either case the resulting $`J'`$ has size at least $`p-k-|E'|\ge am`$ and is among the index sets already counted. This completes the update. No fixed witness was required.

After at most $s$ invocations, adding more than $`\delta m/b`$ fresh positions each time, we have $`|[m]\setminus U|\le m/32`$. But then $`|Y\setminus U|\lt k/4`$ and each witness meets $`R_*`$ in fewer than $k/8$ points. A true word in (5) would have a witness of size at most $`k/4+k/8+o(k)\lt k/2`$, a contradiction. This proves (1).

### If the signed source itself has just an endpoint promise

The proof also gives a necessary alternative with **no** condition (3) of the request estimate imposed on signed implementations. Keep the same proof and terminal rules. If (1) fails, there must be some prescribed history, small current set, filler size and signed implementation leaking on the high test (9) of [the request proof](requests.md#turning-a-short-proof-into-a-positive-test). More precisely, for some enlargement of its frequent pool by $`\lfloor\delta m\rfloor`$ active positions and independent fillers of density $`|J|/m`$, its positive restriction $G$ has

```math
\Pr[\mathcal G,\ G(N)=1]\gt2^{-u}
```

for the even cutoff $`u=\Theta(c)`$ there. Otherwise (11) there still gives an exponential bound, including after reducing $`\zeta`$, conditioning on the specified filler count and taking the union in (4). By (10) there, all but $`2^{-\Omega(k)}`$ of this joint acceptance probability is on actual seed negatives. This alternative gives a concrete way to evade the count. It does not contradict correctness confined to a narrow band. The overacceptance is for a restriction of a signed source at heavier words, with no conclusion about the compiled circuit at its required endpoint.

## Verification

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-requests
python3 -B "$p/paths.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$p/Menu.lean")
```

[Menu.lean](Menu.lean) verifies the double count for the frequent pool and the strict path count in (3), using integer bound $`\lfloor\delta m\rfloor`$ on $b$ times each small set's fresh load. The six Lean 4.19.0 axiom reports use at most `propext` and `Quot.sound`. They assume the response property and positive candidate counts in a hypothetical all-small tree.

[The replay](paths.py) enumerates 18,353 small menus and 157,495 transitions on rare requests, including 110,300 adding more than one position. A separate fixed-seed test of the weight update exercises 264 increases, 437 decreases, 69 exact weights, 526 extended terminals and 88 cases where the first candidate block could not be removed. These checks isolate the deterministic operations. The probabilistic, circuit and asymptotic steps are hand proofs.
