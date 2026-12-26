# Both tight corrections can cost superpolynomial size

**Adverse test for the [fibre construction](fibres.md).** There are polynomial-size one-NOT draws $f$ with a majority guard on **all** $n$ bits such that for **every** choice of $J$, computing either $`U_J f`$ or $`L_J f`$ exactly by a literal-only circuit costs a linear number of distinct complemented inputs or superpolynomial size. This holds even if $J$ itself is free and the actual complement set $T$ may differ from $J$. Nevertheless a law containing this draw with constant probability admits exact preservation of all its acceptance probabilities by polynomial-size **positive** draws.

## A one-NOT verifier on the central layers

Start with any increasing predicate $R$ on $p$ bits expressed as $`R(z)=\bigvee_w V(z,w)`$ with $q$ witness bits and an ordinary polynomial-size verifier in $`r=p+q\ge2`$. Use $`m=2r`$ ordered blocks of six bits plus a single bit $b$, so $`n=6m+1`$. Denote the block bits together by $u$. The three valid symbols in one block are the following supports.

```math
S=\{1,2,3\},\qquad Z=\{1,4,5\},\qquad O=\{2,4,6\}.
\qquad (11)
```

Read $S$ as a skip, $Z$ as zero and $O$ as one. The symbols have weight three, any two share just one position, and their common intersection is empty. Consequently adding one bit to a symbol allows no other symbol beneath it. Also the union of two symbols contains no third.

Build a positive predicate $B$ as follows. Demand the presence of some symbol in every block. On words of weight $`3m`$ this requires exactly one symbol per block. On such words also require the following test.

* Accept if there are zero or one non-skip symbols.
* Otherwise require exactly $r$ non-skips. In order, these are the $p$ input and $q$ witness bits. Apply $V$ to that string and accept its answer.

For the gate bound, test presence of each triple with two ANDs. On the layer, the complement of any symbol test is the OR of the other two. Count preceding non-skips by a polynomial-size prefix table, and route each data bit by testing its index against these counts. Evaluate the ordinary test with both signs of every intermediate wire by dual gates and swaps. These are positive operations from the supplied symbol indicators. Their behavior off the layer can be arbitrary subject to positivity and the compulsory block tests. In particular $B$ vanishes below weight $`3m`$. The resulting DAG has polynomial size.

Let $`B^*(u)=\neg B(\bar u)`$ be the positive dual. Set

```math
G(b,u)=[b+|u|\ge 3m+1],\qquad
f(b,u)=(b\land B^*(u))\lor((b\lor B(u))\land\neg G(b,u)).
\qquad (12)
```

The two frozen branches are ordered, and one charged shared NOT suffices. On $`b=0`$, this accepts exactly the legal accepted words of weight $`3m`$. On $`b=1`$ it returns $`\neg f(0,\bar u)`$. Thus $`f^*=f`$. In particular dualizing any literal-only circuit for $`L_J f`$ gives one for $`U_J f`$ at the same gate cost and with exactly the same complemented positions, since $`(L_J f)^*=U_J f^*`$. It suffices to lower-bound the latter.

## Why even the choice of the marked set is harmless

Suppose a circuit with complement set $T$ computes $`U_J f`$. **Every block position in $J$ belongs to $T$.** Pick one such position $i$. Choose in its block any symbol missing $i$, using skips in all other blocks and $`b=0`$. This is an accepted word by the zero-or-one rule. Turn on $i$. The unique accepted subword is still the original word by (11), and it disagrees on $J$. Thus $`U_J f`$ falls and the circuit must complement $i$. This step also covers a compiler that tries to designate a very large set $J$ without using the corresponding complements.

If $`|T|\le r`$, at least $r$ whole blocks are untouched by $T$ and hence by $J$. Select $r$ in their natural order. Fix $`b=0`$ and the other blocks to the exact skip word. Make a positive projection from the raw $z$ into the selected blocks.

* For input position $i$ supply $Z$ if $`z_i=0`$ and $`Z\cup O`$ if $`z_i=1`$. Each wire is a constant or a copy of $`z_i`$.
* For each witness position supply $`Z\cup O`$.

Below this projected word, any accepting subword must take exactly $r$ non-skips. The zero-or-one exception is inaccessible since neither selected pattern contains $S$. Every such choice respects the marked positions. The possible decoded strings are exactly $`(z',w)`$ with $`z'\subseteq z`$ and arbitrary $w$. Therefore

```math
U_J f(\pi(z))=\bigvee_{z'\subseteq z,\,w}V(z',w)
=\bigvee_{z'\subseteq z}R(z')=R(z).
\qquad (13)
```

The last equality uses monotonicity of $R$. Every actual complemented input becomes a constant. This is a projection of a **single supplied circuit**, with no assumption on how it was generated. It proves a positive size lower bound equal to that of $R$, whenever the literal bill is at most $`r=(n-1)/12`$.

Take $R$ to be clique on $v$ vertices with $`k=v^{1/4}`$ for fourth powers $v$. Use $`p=\binom v2`$ edge bits and a $`q=v`$ bit witness specifying a subset, checking cardinality and all required edges. [Cavalar, Kumar and Rossman, v2, Theorem 3.23, p. 20](https://arxiv.org/pdf/2012.03883v2#page=20) with their parameter $`1/12`$ gives monotone size $`v^{\Omega(k)}`$ for this choice. Thus the bound is $`n^{\Omega(n^{1/8})}`$ along the indicated infinite sequence. This use of a published monotone lower bound does not require a sparse host premise.

## The law escapes exactly

Use increasing target $G$. Give weight $`(1-\delta)/2`$ to (12), the same weight to $G$, and weight $`\delta=c\log_2(n)/n`$ to one more $G$. The worst signed margin is exactly $`\delta`$ since $f$ and $G$ disagree on the all-skip accepted word. The two equal masses form a list in [the pooling rule](votes.md#a-sufficient-condition), with $`H=G`$, $`P=1`$, $`Q=0`$ and one helper. Its score is preserved identically by the two positive votes

```math
(b\lor B)\lor G,\qquad (b\land B^*)\land G.
```

In contrast, if each time (12) is selected one must return **either exact tight correction**, any conditional random choice of side and $J$ with bounded mean actual literals has probability $`1-O(1/r)`$ of using at most $r$. On all those draws the superpolynomial bound applies. The same follows from a bounded unconditional mean because (12) has constant mass. The unbounded-size obstruction survives arbitrary rewiring of each required correction. It leaves open a different relaxation of the individual draw. It gives **no** lower bound for preserving only the aggregate advantage or profile.

## Verification scope

[Packing.lean](Packing.lean) checks the local uniqueness under adding a bit, the marked drop given an accepted word missing the bit, and (13) for any chosen clean layout and any verifier whose existential predicate is increasing. Its hypothesis on admissible symbol strings is agreement with the verifier on the packed layout. The construction of $B$, its restriction to this layer, the count of clean slots, duality and the application of the external lower bound are hand arguments. [Replay](replay.py) checks a small verifier and all its layout choices, as well as [the gate table](fibres.md) and [pooled counts](votes.md).
