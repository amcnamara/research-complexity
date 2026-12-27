# Extending a promise by positive maps

Let $`E(x)=(x,P(x))`$ have $`r\ge1`$ outputs and let $`A\le B`$ be positive on those ports. Write $`C(z)=[2|z|\ge r]`$. A word is **low** when $`C=0`$ and **high** otherwise. The prescribed answer $J$ uses $B$ below the threshold and $A$ above, including ties in the high part. Suppose it is increasing on the image of $E$. Both the encoder and branches are given and charged. We first keep this prescription, then allow **arbitrary new branches on the old ports**.

## Two kinds of positive constraint

A repair is a positive map $R$ from the port cube to itself satisfying

```math
R(E(x))=E(x),\qquad C(R(z))=C(z),\qquad
J\circ R\ \text{is increasing everywhere}.
\qquad (13)
```

Here is an equivalent test up to polynomial cost. Give two lists $H,K$ of $r$ positive functions on the ports. Check that the following domain contains every codeword and that $J$ is increasing on it.

```math
\mathcal D=\{z:C(z)=0,\ z\le H(z)\}
\quad\cup\quad
\{z:C(z)=1,\ K(z)\le z\}.
\qquad (14)
```

Only comparisons of a low word to a high word require a check. The low constraint can require that a present bit be supported by an arbitrary positive expression. The high one can force a bit whenever a positive expression holds. Cycles are allowed.

Given $R$, set $`H=K=R`$. On any admitted low word $z$, $`J(z)\le J(R(z))`$ by positivity of $B$ and preservation of the side. On an admitted high word $w$, $`J(R(w))\le J(w)`$. This proves (14) by (13), even when $R$ moves admitted words.

Conversely start $`l_0=u_0=z`$ at an arbitrary word and iterate

```math
l_{i+1}=l_i\land H(l_i),\qquad
u_{i+1}=u_i\lor K(u_i),\qquad
R(z)=l_r\lor(C(z)\land u_r).
\qquad (15)
```

Use coordinatewise operations. Every strict step of the first chain removes a bit and every strict step of the second adds a bit. Equality at any step persists. Thus $`l_r\le H(l_r)`$ and $`K(u_r)\le u_r`$. Every subset of $z$ meeting the first inequality stays below the first chain by induction. Dually every superset meeting the second stays above the second chain. The resulting limits are extremal, and a word meeting its own inequality is unchanged on its side. Since $`l_r\le z\le u_r`$, the final map is positive, stays on its side and enters $`\mathcal D`$. This proves (13). If the two lists cost $`c_H,c_K`$ separately, charge $`r(c_H+c_K+2r)+2r`$ binary gates beyond one positive majority. The completed majority source simply uses $`A\circ R,B\circ R`$ and the same majority on independent ports.

**More than pairwise implications.** Take $`E(a,b,c,d)=(a,b,c,d,p,0)`$ with $`p=a\lor b\lor(c\land d)`$, $`A=a\lor b`$ and $`B=A\lor p`$. On codewords $`J=a\lor b`$. The singleton consisting of $p$ is the intersection of the two low images for $a$ alone and $b$ alone. It obeys every implication between individual coordinates obeyed by the low images, even allowing constants, since such constraints are closed under intersection. Yet it is accepted below the high rejecting image for $`c=d=1,a=b=0`$. On the low side require $`p\Rightarrow a\lor b`$ by taking $`H_p=a\lor b`$ and all other components one. Take $`K=0`$. All codewords remain and $`J=a\lor b`$ on the entire admitted domain.

## The exact test without a price bound

Take all unions of codewords that are low **after** union, and all intersections of codewords that are high **after** intersection. Include the empty union and empty intersection. Then

```math
\text{a repair exists}\quad\Longleftrightarrow\quad
J\text{ is increasing on the union of these two families}.
\qquad (16)
```

Indeed a positive map fixing the code sends every such union to a superset and every such intersection to a subset. Apply the same two inequalities used for (14). Conversely use

```math
H(z)=\bigvee_{E(x)\le z}E(x),\qquad
K(z)=\bigwedge_{z\le E(x)}E(x).
```

These are positive maps, the first below $z$ and the second above. For the first use an OR of the tests for containing a codeword having the specified bit set. For the second use an AND over codewords lacking that bit, requiring some position outside each such word. These maps give exactly the two families in (14). Their direct costs can be exponential.

Checking the image alone is weaker. With $`E(a,b)=(a,b,a\land b,0,0)`$, $`A=0`$ and $`B=a\land b`$, the prescribed answer on codewords is zero. The union of the images for $a$ alone and $b$ alone is the accepted low word $11000$ below the rejected high word $11100$. No repair fixes the code and preserves the side for these branches. An arbitrary new pair of branches can plainly solve this instance.

## Allowing any new branches on the original cube

Add two ports carrying both branch values and replicate each of the old ports three times. Write $`t=\lceil r/2\rceil`$ and put $`c=2`$ if $r$ is even and $`c=0`$ otherwise. Define

```math
\pi(z)=(z,z,z,A(z),B(z),1^c),\qquad
E'=\pi\circ E,\qquad
J'(y)=
\begin{cases}
a\lor b&\text{low},\\[0pt]
a&\text{high}.
\end{cases}
\qquad (17)
```

Here $a,b$ are the independent branch ports. The new length is $`r'=3r+2+c`$ and its majority $C'$ starts at $`3t+c`$. Thus with the copies and constants correct the side is unchanged **for all four settings of the branch ports**. The encoder remains systematic.

The test (16) for $`E',J'`$ now **always passes**. Every accepted low union contains a true low codeword, since at least one of $a,b$ was contributed by a member. Every rejected high intersection lies below a false high codeword, since some member lacks $a$. If the union lay below the intersection we would get comparable codewords with a fall. Neither empty operation can witness a fall. On the image $`J'\circ E'=J\circ E`$, and comparability implies comparability of the original words.

More importantly the following three costs are polynomially equivalent when the given gates and ports are included.

1. Any total increasing majority switch on the **original independent ports**, with positive ordered branches and prescribed answer only on $E$.
2. A repair (13) for $`E',J'`$.
3. Positive constraints (14) for $`E',J'`$.

We have proved the comparison of 2 and 3. From 2, use $`J'\circ R\circ\pi`$ on all original words. This is increasing, and both composed branches are positive. The switch is the original majority because $`C'\circ R\circ\pi=C`$. On the code it agrees. Include the gates for $`\pi`$, the repair, one OR and the majority switch.

For 1 to 2, take any completion with ordered branches $`L\le U`$. Intersect its output with $B$ and OR with $A$. This remains increasing and is unchanged on codewords since their prescribed answers lie in that interval. Its new high and low branches are

```math
l=A\lor(B\land L),\qquad u=A\lor(B\land U).
```

Thus $`A\le l\le u\le B`$ on the full cube. On the **low images** $`u=B`$ and on the **high images** $`l=A`$. No previous agreement of the unused branches was assumed.

On an arbitrary enlarged word $y$, decode $`z=D(y)`$ by requiring all three copies and all designated ones for each low coordinate, or permitting any one of the three copies on the high side. Explicitly, OR the first test with the AND of $`C'(y)`$ and the second test. This positive decoder satisfies $`D(\pi(z))=z`$ and $`C(D(y))=C'(y)`$. For a low word, $t$ full triples with all designated ones would already reach $`3t+c`$. For a high word fewer than $t$ nonempty triples give at most $`3(t-1)+2+c`$ ones. This covers arbitrary values of the branch ports and constants.

Define $R(y)$ by three copies of $z$, the prescribed constant ones and the following two new branch ports in their original positions.

```math
a'=A(z)\lor(C'(y)\land l(z)),\qquad
b'=u(z)\lor(C'(y)\land B(z)).
\qquad (18)
```

On the low side the pair is $`(A,u)`$ and on the high side it is $`(l,B)`$. Hence $R$ fixes $E'$ on both sides. Its side is preserved regardless of the updated ports. Finally $`J'(R(y))`$ equals the clamped total completion at $`D(y)`$, hence is increasing everywhere. Beyond copies of the given and completed branches this construction costs one ordinary majority on $r'$ ports, $`O(r)`$ binary gates for decoding and eight binary gates for clamping and updating. For example $`2(r')^2`$ gates suffice for the majority by a prefix table. All constructions allow sharing.

## What the semantic test cannot buy

Apply (17) to [the promised repeated-guard code (11)](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md) from a one-NOT source of size $s$. We always pass (16). Yet a positive repair of cost $v$ gives an old completion by composition. In fact the low and high branches obtained in this direction cost at most $`v+2s+1`$ together apart from the old majority, since $`\pi`$ uses the two frozen branches. By [the extraction (12)](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#every-total-completion-on-that-code-already-pays-for-a-positive-rewrite), or simply evaluating the low branch with all repeated guard ports zero and ORing the high branch on the code,

```math
S_0(f)\le s+2(v+2s+1)+1 .
```

Conversely a positive solution ignoring the guard is an old completion, giving a repair by (18). Thus this semantic test can hold at negligible presentation cost even when the price of a repair already controls the price of eliminating the NOT. Under the [earlier near-square price](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#statement), with $`s^{o(1)}`$ input length the enlarged description still costs $`O(s)`$ while **every** such repair costs $`s^{2-o(1)}`$ or more along the specified sequence. The comparison of 1–3 is unconditional. Only this numerical example uses the external price. It concerns a specified code. The [intersecting supports criterion](criterion.md) permits choosing another one.
