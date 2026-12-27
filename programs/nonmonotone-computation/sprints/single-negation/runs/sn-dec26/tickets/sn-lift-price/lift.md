# The single-pair lift with linear cost in the gate count

**Claim.** Let a circuit of $B$ binary gates with one paid NOT compute a total increasing Boolean function $f$. Assume the [sprint's prime table condition](../../../../SPRINT.md#opening-independent-review) with width $w$ and at most one missed prime. Put $`b=B+1`$ and $`D=b(w+1)^3`$. There are absolute constants $`C,c\gt0`$ such that either $`S_0(f)\le CD`$, or there is a source in the same class, with one designated pair read once per member, of parameter

```math
N_*=B_*+w_*+1\le CD
```

such that **every** exact circuit with at most one NOT after identifying that pair satisfies

```math
S_0(f)\le CD+B_{\rm new}\qquad\text{or}\qquad r\ge 2^{cN_*}. \qquad (5)
```

Here $`B_{\rm new}`$ is its binary size and $r$ bounds the rectangle cover number of the ones of each individual default matrix of this new circuit. Only the input to identification must meet the prime condition. Raw inputs, constants, wires, depth and fan-out are free. The binary count includes all guard computation. The one unary NOT is extra. The construction is nonuniform and the output must be exact on all words.

The earlier [marked lift, (11)](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/cost.md) pays $`O((B+w+1)^4)`$. Its separate guard copies for prime contexts can cost $`O(b^2w)`$. We replace them with one [shared verifier](verifier.md) and a tree whose proofs are words for that verifier. The cost also includes the work enforcing uniqueness. The [independent review](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) covers the earlier reduction. The new price requires separate review.

## Preparing a seed with one exposed product

We first produce a one-NOT increasing seed $h$ with $`O(D)`$ binary gates, $`O(b)`$ distinguished raw inputs and a positive recovery

```math
f(x)=C_0(x)\lor h_T(\phi(x)). \qquad (6)
```

Here $T$ is the set of distinguished inputs, $`h_T`$ fixes the others to zero, $`\phi`$ uses only wires and constants and $`C_0`$ costs $`O(D)`$. The guard of $h$ is positive. The seed has prime width $`O(D)`$ and at most one miss. Every representative of a possible missed column has **only OR gates from its hole to the output**. Drop unused labels, leaving at most $b$ old inputs.

**Small width.** If $`2^w\le b`$, take $`h=f`$, all original inputs distinguished, $`C_0=0`$. Every gate has at most $`2^w`$ distinct rows by [finite generation](contexts.md). Choose rows throughout at this enlarged width. There are no product tests. This pays for the width without any additional gates. From now on $`w\gt\log_2 b`$.

**The earlier exterior calculation.** Write $`f(x)=H(x,\neg G(x))`$ with positive cofactors $`A=H(x,0)`$ and $`H_1=H(x,1)`$. Preserve the syntax of $`H_1`$. An absent NOT or an identically zero guard gives a positive answer directly. With no miss use the [mixed table algorithm](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once), at cost $`O(D)`$. Otherwise use the [exterior construction through (8)](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#moving-the-exterior-to-its-own-inputs). We recall precisely what it supplies and why the estimates fit.

Let $`V=L\land R`$ be the physical gate of the sole missed query $K$. Fix a representative with exterior support $`T_0`$. A pair of child proofs of joint support $a$ belongs to $K$ just when $`G(T_0\cup a)=0`$. Let $`m(x)`$ mean some such pair is enabled. In the mixed table calculation of accepted high proofs use a formal bit in place of this query only. Let $`C_0`$ be the OR of $A$ and the table answer with this bit off. Let $E$ retain the table proofs using the bit at least once, with it replaced by one. At products propagate the mark from either child with the other unrestricted. The table costs at most $`B(w^2+w^3)`$ binary gates, and the mark adds a constant factor. Then

```math
f=C_0\lor Em,\qquad C_0\le f.
```

Indeed a passing proof forces truth on its support and hence on any extension, and below the guard every enabled proof passes. The formal bit at its correct value gives exactly the table replies.

Take a second list $y$ of old inputs, set $`d=x\cup y`$, and put

```math
I=L(x)R(x)E(y),\qquad
g_0=G(d)\lor \big(G(T_0\cup x)C_0(d)\big).
```

For any proof of $E$ of support $e$, $`g_0(a,e)=0`$ exactly on $K$. On the full cube $`I(C_0(d)\lor\neg g_0)=I f(d)`$. The first identity uses the [two proof invariants](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#two-facts-about-the-compiled-proofs). A marked proof yields an actual high proof with holes and the same remaining support. Fill all holes with the given pair, keeping exact support. Good pairs pass. For a bad pair with low union guard, replace **every** occurrence of $V$ in that proof by the bad pair. It still passes, but avoids the missed query everywhere, hence forces the disabled answer. This makes the second term of $`g_0`$ true. The full-cube identity uses $`I\Rightarrow H_1(d)`$ and the fact that above the guard $`C_0(d)=A(d)=f(d)`$. If $E$ has no proofs then $`C_0=f`$ already.

## Two kinds of probe

Keep **one shared copy of the union** of the two old positive cones below $V$, including every old sharing of gates. In particular if $`L=R`$ the two inputs read one physical gate. The two occurrences are still independent in the unfolding. On the left attach $`E(y)`$, a new raw flag $\ell$ and the NOT output $`z=\neg g`$ by successive ANDs. On the right attach a second raw flag $\rho$. Write

```math
U=((L(x)E(y))\ell)z,\qquad W=R(x)\rho,\qquad V_*=UW .
```

Make the following probes. Each has a separate fresh raw bit $`p_i`$. Let $P$ be the OR of all these bits. Let $`P_B`$ use only the second kind. Empty ORs mean zero.

* **Top probes.** For every prime at $L$ and at $R$ choose a representative of exterior support $`T_i`$. Attach $`p_i Z_i`$ with $`Z_i=U`$ or $W$ respectively. Budget one copy of $`G(T_i\cup x)`$ for each of these at most $`2w`$ probes.
* **Bypass probes.** For each internal column node in the union of the cones and every old prime with a representative whose path avoids $V$, attach $`(p_i Z_i)J`$ with $`Z_i`$ that node. Use [the verifier](verifier.md) on this list of $`O(bw)`$ requests. Its $n$-bit certificate is supplied by the proofs of one shared tree on fresh raw labels

```math
J=\bigwedge_{j=1}^n (q_{j,0}\lor q_{j,1}).
```

For an empty bypass list omit $J$ and its guard term. On a proof of $J$, the two labels for a position are complementary. Similarly on a bypass proof the bypass bits are one-hot. Thus by dual rails we can compute a **positive** invalidity bit $F$ and positive exterior support bits $S$ giving the verifier outputs on such proofs. Replace each Boolean wire by true and false rails, exchanging them at negation, and use De Morgan's rules at binary gates. Supply the complement of a request bit by the OR of the other request bits. Prefix and suffix ORs cost linear total size. No assumption on these rails is needed on arbitrary inputs.

Define the only guard and the continuation by

```math
\begin{aligned}
g&=\ell\rho\,g_0
 \lor\bigvee_{i\ {\rm top}} p_i G(T_i\cup x)
 \lor P_B\big(F\lor G(S\cup x)\big),\\[0pt]
h&=V_*\lor\bigvee_{i\ {\rm top}} p_i Z_i
       \lor\bigvee_{i\ {\rm bypass}}(p_i Z_i)J
       \lor P\lor g\ell\rho I C_0(d).
\end{aligned}\qquad (7)
```

Use private copies of all positive work for the last branch and the guard as necessary. The probe tree and tapped data nodes have no internal wires feeding that work. Keep the redundant probe terms in the syntax. Use OR trees above the branch roots.

With any probe on, the answer is one. With all probes off, every rail-dependent term is disabled and the two flags are necessary. When both are present the full-cube identity gives

```math
h=P\lor \ell\rho I f(d).
```

Thus this is increasing, including on invalid codes. Take as $T$ just the two old data lists and the flags, so $`|T|\le 2b+2`$. On the diagonal, flags high, (6) follows from $`m\le LR`$ and $`f=C_0\lor Em`$. This substitution is made only in an extracted positive answer.

## Why every needed column is present

Freeze $z$ high. Every proof of the last branch forces $g$ by its private computation, hence fails. The other complete tests in (7) are simple.

1. A main proof supplies both flags, no probe bit, and tests $K$. Its acceptance is independent of the attached exterior proof.
2. A top probe supplies at most one flag and tests exactly its designated prime on the old data proof. The guard ignores the attachments in this case.
3. A bypass probe has no flags. It passes only with the **unique** valid certificate for its request. On that certificate it tests precisely the designated prime, since $S$ is the actual support of its representative. Any invalid code gives the empty column.

At each old internal data node the nonempty new columns are therefore actual old columns. Extend the old representative at a probe or at $V$ along the path with the other actual data proofs. This works occurrence by occurrence even for equal or nested children. Empty extra columns have no effect.

Conversely take an old prime there. A bypass representative is handled directly. Otherwise take a representative through $V$. On the way to the hole it first enters a particular child of $V$ with an actual child column. Write that column as a union of its old primes. Fix the whole remaining path to the hole, including all sibling proofs. Extending columns down that path takes inverse images under the same proof substitution, hence preserves unions. Each summand is realized by a top probe on the corresponding child. Because the data cones are shared, it reaches this **same physical node**. The desired old prime is thus a union of new columns that are old columns. By primeness some summand equals it.

It follows that column nodes have exactly the old primes. The row nodes have their rows pulled back along the context mapping, with zero entries appended for empty tests. The images of old row primes still generate them. Use the old types. Every previously passing product in those cones still passes, since the column families contain the same primes. Neither cone contains $V$.

On the chain to $U$ or $W$ give the added nodes columns. Forgetting the attachments pulls their columns back from old ones, and the top probes realize all prime pulls. Every attachment has a proof. The forgetting map is onto, so the prime count is unchanged. Added chain products have a row child. Use rows at the private exterior nodes since changing their proofs cannot affect any reply to a fixed context, and at the entirely rejected private computation. Constants and raw leaves may use rows.

For $J$ use rows at **every node**. In the entire tree each request allows at most one complete certificate word, hence at most one subproof there with a nonempty row for that request. There are at most $`O(bw)`$ nonempty rows per node even though the unfiltered tree has exponentially many proofs. The subproduct $`p_i Z_i`$ of a bypass probe has just one possible nonempty column and a row child. The remaining probe products also have a row child. Collecting ORs and branch roots have a single context each. Use columns there and rows in the OR for $P$. Only $`V_*`$ can fail a product query. Its only path to the output uses ORs alone.

The verifier costs $`O(D)`$ including its dual rails. Top tests cost $`O(bw)`$, as do new inputs, probes and the certificate tree. Constantly many copies of $`C_0,E`$ and all other work fit $`O(D)`$. Thus the large-width construction has prime width $`O(bw)`$ and binary cost $`O(D)`$. The same bounds hold in the small-width case.

## One identification and the exponential price

Write $`h(X)=H_*(X,\neg g(X))`$, with $`n_*`$ raw inputs, renamed $X$. If $`g(\mathbf1)=0`$ the positive high cofactor in (6) already gives the first alternative. Otherwise take $`m=\Theta(D)`$ with $`m\ge 200D`$, above a fixed absolute threshold. Use a degree-four graph on $m$ vertices with at least $`m/20`$ crossing edges on every cut with both sides at least $`m/3`$. The [two-path count](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/cost.md#proof-of-the-cost-alternative) gives this nonuniformly. For a fixed balanced cut the probability of at most $`m/20`$ transitions along a random order is at most $`2(m+1)2^{-m(H_2(1/3)-H_2(1/20))}`$. The entropy gap exceeds one half, so two independent orders work by the union bound. Keep the simple union.

Give each vertex one raw port per bit word on its incident edges. Let $`P_o`$ require occupancy at all vertices and $Q$ detect any two inconsistent reports on a common edge, **including at one vertex**. Use a bank $a$ of $`n_*`$ raw inputs with conjunction $`M_a`$ and two fresh inputs $u,v$. Define

```math
s=P_o M_a u,\quad t=Qv,\quad Z=s\lor t,\quad Y=X\lor ta.
```

Use one NOT on a separate guard copy $`g(Y)`$. In the continuation replace every input $`X_i`$ by $`sX_i\lor t(X_i\lor a_i)`$, every one by $Z$, zero by zero and the NOT output by $`Z\land\neg g(Y)`$. This includes the positive occurrences of the guard in the continuation. The result is $`Z h(Y)`$, since if $Z$ is low all supplied leaves vanish. It is total and increasing. Each of $u,v$ has one outgoing wire. The two guard uses, producer, port tests, routing and bank cost $`O(D+m+n_*)`$ binary gates. Keep the occupancy tree, so the parameter is also $`\Omega(m)`$.

The [reviewed selector argument](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) applies to this actual seed, including all certificate rails. A pure proof projects to the old support, through $X$ alone or through $`X\lor a`$. A mixed proof forces $t$ and the full bank, so is rejected. Each pure lift exists. A context with a sibling has separate lifts of each mode, including when the sibling's sole leaf was a one. An OR-only context permits both modes and is a maximum column. A prime contained in a column with a sibling itself has a sibling representative, since otherwise it would equal that maximum and hence the containing column. Thus each column prime gives at most two generators, or a single combined one if exclusively bare. Rows lift by either mode with mismatched exterior entries removed. Each passing product lifts by using one common mode on both children, taking the union of the two products for a bare exterior. Both factors have sibling representatives by fixing a proof in the opposite nonempty factor. Thus they have the needed separate lifts. Supply and selector nodes have at most two row behaviors. The sole possible miss has only a combined lift. This proves the required source promise and $`m\le N_*\le C_1 m`$ for an absolute $`C_1`$.

After identifying $`u=v=\tau`$, the target is

```math
\tau(P_o M_a\lor Q)h(X\lor Qa).
```

Take any exact redesign with positive guard and frozen cofactors $`A',D'`$. A positive implementation may use a zero dummy guard. The following is the [marked restriction in (23)–(25)](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/reports.md#the-bank-and-the-marked-exterior), with the costs retained.

* If $`A'`$ is correct as a function of $X$ on some consistent full orientation with $`\tau=M_a=1`$, it computes $h$ there.
* At any isolated pair of conflicting ports, set $`\tau=1,X=0`$ and restrict the bank to $T$. If $`D'`$ is correct there, it computes $`h_T`$.

Either case gives (5) by (6), paying the frozen circuit once. Otherwise **every** conflict pair forces high guard with all $T$ markers present. Indeed $`D'`$ dominates the answer so its error on that face is a false positive, and the guard is increasing. Also on **every** orientation $`A'`$ misses a true point. Choose a high proof enabled there. Its support has low guard, forces truth and has no conflict. Consequently it includes every prescribed port and the full bank.

Weight occurrences by distinct vertices supplied. Descend by the chosen OR child or heavier AND child to a first subtree with weight at most $`2m/3`$. Its weight exceeds $`m/3`$, so its root is binary. Group by this physical gate, a covering rectangle of the accepting entry and the subset of $T$ inside. Splicing a reference interior to any exterior in its group preserves acceptance and every marker in $T$. The support forces truth, hence contains $\tau$. Thus it is conflict-free, by the high guard test above, and must be occupied. At every edge leaving the reference inside vertices the opposite endpoint comes from the other exterior and agrees with the reference bit. Each group therefore fixes at least $`m/20`$ edge bits. Independent uniform edge bits imply

```math
B_{\rm new}\,r\ge 2^{m/20-|T|}. \qquad (8)
```

This step uses all conflicts. The [sparse bank counterexample](https://github.com/amcnamara/research-complexity/blob/633b866a9e12577db1509874933d3230ea94a65c/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-bank-errors/counterexample.md#the-missing-vertices-occur-in-actual-accepted-splices) loses an entire layer when two reports at one vertex escape the guard. In the present application an exact high answer on **one** such pair on the $T$-face finishes the extraction. Otherwise those splices are rejected. No occupancy assumption on arbitrary true splices or preservation of the supplied cofactors is used.

Finally, for $`B_{\rm new}\ge2^{b+1}`$ use recursive positive cofactoring of $f$ on its at most $b$ inputs. Otherwise (8) gives

```math
r\gt 2^{m/20-(2b+2)-(b+1)}\ge 2^{m/40}\ge 2^{N_*/(40C_1)} .
```

This proves (5) after enlarging the absolute constant $C$. The only nonuniform choices fix a finite circuit for each original instance **before** quantifying over redesigned circuits.

## Checks and adverse cases

[Lift.lean](Lift.lean) checks realization through a top probe using a private point of a prime, projection of unique words to subtrees, the full-cube guard calculation, invalidity rejection on a probe and the numerical slack in (8). The first two declarations and `bypassTest` print no axioms, `total` uses `propext` and `exponent` uses `propext` and `Quot.sound`. The proofs of the verified word circuit, global matrix coverage and exponential alternative remain hand arguments. The earlier proof components have their own verification boundaries at the links above.

[lift.py](lift.py) recomputes all physical support matrices on the rebuilt high syntax and on its two-mode projection. The two product inputs now use the same data DAG. It checks the exact old prime sets at copied column nodes, the common table choices at all gates and one failure at the exposed product both before and after lifting. A two-bit certificate tree with one chosen word per bypass request substitutes for the interface proved in [the verifier](verifier.md). Different requests may use the same word. The code models the guard on complete supports, omits the always-rejected private branch and projects the selectors to their mode choices. It checks neither the full gate count nor a lower bound by experiment.

| Family | Before and after | Primes restored in data cones | Via top probes alone | Bypass probes | Top probes |
|---|---:|---:|---:|---:|---:|
| Exterior controls | 3 | 48 | 16 | 32 | 22 |
| Separate | 84 | 875 | 873 | 2 | 539 |
| Same gate twice | 160 | 1,497 | 1,492 | 5 | 1,346 |
| Nested | 167 | 2,339 | 2,334 | 5 | 1,466 |

**Why isolation matters.** With a single request and all words consisting of two identical halves of length $d$ valid, cut the carrier at one half. This gives an identity matrix of order $`2^d`$. Both prime counts are exponential. The test checks this through $`d=8`$. Validity of every accepted codeword alone would not justify the carrier's row price.
