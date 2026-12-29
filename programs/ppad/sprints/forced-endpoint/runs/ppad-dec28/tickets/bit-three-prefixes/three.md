# A pair of physical coordinates suffices for three answers

**Sharing, candidate.** At each fixed locality, price the four red prefixes of length three jointly on just the constant-red slice with exactly three answers. At width $m$, **$`m-2`$ copies** suffice for colour on the whole two-sided promise. This is the exact worst-case number of adaptive pair supports needed to specify one word for verification. Polynomially many verifications still require $m-O(\log m)$ supports. Even with that allowance, *all* length-two prefixes can fail together.

There is also a one-output comparison. **Just $101$** on the red slice suffices at linear copy cost, optimal in order in this observation model. In particular an unrestricted superpolynomial colour bound would force superpolynomial minimum deletion losses inside this one subtree of constant-colour rows. The comparison is one-way.

## Prices

Use [the control](../../../../../../CONTROL.md) at `0abbcd11cb21b2f4a1857ad91eb0026c68686950`. A row prints $S,P$ on $m$-bit vertices. Require $P(s)=s$, $S(s)\ne s$, $P(S(s))=s$ at $s=0^m$. Use exactly the mutual edges $u\to v$ with $S(u)=v$ and $P(v)=u$. An answer is any vertex except $s$ with exactly one incident direction. There is no restriction on path lengths, loops or cycles. Let $U$ contain all promised rows with **three distinct answers** of the same first bit. Write $R\subseteq U$ for first bit one. Take $m\ge3$ and $n=m-1$ payload positions. Below width three there are too few vertices of either colour available. Neither the graph nor the number of answers will be changed.

Use the [fixed-width layout](../bit-prefix-loss/blocks.md#exact-layout) for fixed $K\ge1$. Include the header $1^m0$, arity width $a=\lceil\log_2(K+1)\rceil$, $K$ ordered names each of $w=\lceil\log_2(m+1)\rceil$ bits and $2^K$ table bits per output, with zero padding. Thus

```math
N=m+1+2m(a+Kw+2^K)=\Theta_K(mw).
```

A node $u$ is the bit that some answer begins with the literal prefix $u$. Write $C_D(T)$ for minimum binary AND, binary OR and unary NOT count in one DAG giving all nodes in $T$ on rows $D$. Inputs, constants, wires and fan-out are free. Every printed bit is available. Every minimum gets a fresh design and arbitrary completion off $D$. Use $C_D(u)$ for a singleton. Define

```math
F=C_U(1),\qquad A=C_R(\{100,101,110,111\}),\qquad A_{ab}=C_R(1ab).
```

A **pair support** on a red row is the subset of $00,01,10,11$ attained on two designated distinct payload coordinates among the three answers. Its four indicator bits cost one copy of $A$ on a renamed input. We count a joint copy once including all its internal sharing. Separate optima can be used at price $\sum_{a,b} A_{ab}$ per support. Nothing requires a common completion even then.

Here are three upper bounds, where $B=O_K(mw^3)$ suffices for one verification.

```math
\begin{aligned}
F&\le (n-1)A+O_K(nN)+B,\\[0pt]
F&\le (n-1)(A_{01}+A_{10}+A_{00}+A_{11})+O_K(nN)+B,\\[0pt]
F&\le 14(n-1)A_{01}+O_K(nN)+256B.
\end{aligned}
```

In particular $F=O_K(m A_{01})$ asymptotically. Reversing the two tested positions gives the same assertion with $A_{10}$.

## An adaptive star

Consider three binary words on $n$ coordinates. They can coincide when restricted to some of the coordinates. A nonconstant column $p$ splits the three indices as one against two. For $`b\in\{0,1\}`$ and every $i$, ask which bits occur at $i$ **among words with bit $b$ at $p$**. This is one row of the pair support, with the answer at $p$ given by $b$ itself. At least one side has a single bit at **every** $i$. Pick any such nonempty side. Those bits form an actual word, since one index witnesses the side and its bits are all forced. No counts are supplied. Merely taking the union bit in each column would fail on the [three-answer loop example](../bit-sole-terminal/terminal.md#two-inequalities-using-all-the-printed-bits).

Start with the first two coordinates, reading both marginals from their support. If either varies, retain a varying one as pivot. If neither varies, retain the first as a placeholder. Each subsequent step takes the support of the retained coordinate against the next coordinate. Until a pivot is found all earlier coordinates have been constant, so their values apply on both sides. On finding a varying coordinate retain it permanently. All later supports are incident to it. This obtains the required conditional bits in $n-1$ steps. On a restriction where no pivot appears, the common projection itself works.

A scalar alternative for **one** verification is to use the four separate outputs exactly as above, at most $n-1$ copies of each. If two verifications are allowed, after finding the pivot it suffices to ask whether bit one occurs on the zero side and whether bit zero occurs on the one side, then fill the zero side by the first bit and the one side by the negation of the second. A singleton side is correct. We use a different construction below to dispense with homogeneous queries altogether.

## Gates and completions

For each call permute vertex positions fixing the colour, taking the ordered pair to slots two and three. Move the output rows of both proposals accordingly and apply the same permutation to **each name value** within those rows. Preserve ordered arguments, tables, padding, arities and header. This conjugates both proposals, so all answers and all edges are carried along, $s$ stays fixed and red rows stay in $R$. All queries refer back to the original three words. Prefix existence uses the full physical tree. There is no separate tree for a re-encoded witness.

Unroll the steps into one acyclic circuit. Use a binary index and a flag for the retained pivot. For each step in increasing order, swap the retained coordinate into slot two and the new coordinate into slot three. The new coordinate has not moved under the first swap. For a variable swap, one-hot equality tests on the slot index, selection of one row for the fixed slot and masking the old fixed row into the chosen slot cost $O_K(mw)$ for both maps. Test each name against both indices, replacing either by the other in $O(w)$ gates per field. This includes inputs that never affect an edge. Zero is unchanged. Apply each permutation to the original printout. Each variable permutation thus costs $O_K(N)$. Flag updates, the constant-sized conditional sets at each coordinate, choice of side and assembly of a word fit within the same total budget. Before the first variation store a constant bit on both sides. At the first variation store the pivot and its two possible values, handling a varying first slot directly from the initial pair. Tie rules can be fixed, and on inconsistent replies the retained index is always some earlier position.

For every proposed payload construct the full vertex $v$ by prepending one. Test on the **original** row

```math
[P(S(v))=v]\ \mathbin{\mathrm{XOR}}\ [S(P(v))=v].
```

Take the OR over all tests. On red rows exactness of each call on its own permuted red row gives a hit. On blue rows no red vertex passes, regardless of what any copy does, even if a later input depends on its arbitrary output. In particular a loop or an isolate cannot cause a false positive.

For the bound $B$, evaluate two rounds of both proposals, allowing different arguments for the two compositions. Use [the shared lookup count](../bit-sole-terminal/terminal.md#shared-gates-for-positions-and-lookups) at `df86d0ee8ccbebb952b44d18f4c146625829163c`. In one evaluation, sort the $m+1$ data records (including zero) together with all $O_K(m)$ requests, data first at equal name, carry the last data bit and undo the switches on the answers. [Batcher's merge network](https://doi.org/10.1145/1468075.1468121) uses $O_K(mw^2)$ comparators of $O(w)$ gates each. Evaluation of a fixed-locality table, the whole-word comparisons and the final OR are included. All tests can have separate gates. This proves the joint and separate comparisons.

## One mixed column

On red rows write the three answers in any order, solely for the proof. Each payload coordinate is now a column of three bits. A copy for $101$ on the ordered pair $(i,j)$ detects whether some row has a zero at $i$ and a one at $j$. Two orientations detect **inequality of columns**. Thus there are at most eight classes and equality with any earlier representative costs two copies of the same optimum.

Store the first representative of each class as it is encountered. At each new position compare against at most seven representatives. If all seven exist and none matches, give the position label eight. It is unnecessary to store an eighth representative. When fewer than seven exist and none matches, insert the position. This proves inductively that equal labels specify equal columns on $R$. Reserve seven comparisons in both orientations per step in a fixed DAG, with absent representatives replaced by the first position and their comparisons ignored. Charge the same $O_K(N)$ per call for selection and conjugation. Now use **all 256 assignments** of bits to labels, copying the assigned bit into every position with that label. The resulting list includes all three words, since each row is constant on a class. The label logic and assembly cost $O(nw)$ with absolute constants. This proves the last estimate including verification.

### Why the name cost fits

Each scalar optimum is $\Omega_K(N)$ even after arbitrary completion. Fix desired payload bits $a,b$. For $i\ge5$ and $2\le t\le\lfloor\log_2(m-1)\rfloor$ compare names $\ell=1$ and $\ell=1+2^t$ in one unary table. All unspecified outputs below are zero.

```math
\begin{aligned}
(S_1,S_2,S_3,S_4,S_i)(v)&=(1,0,1-b,v_1,v_\ell),\\[0pt]
(P_1,P_2,P_3)(v)&=(v_4,v_i,bv_4).
\end{aligned}
```

The fixed points of $P\circ S$ have coordinates $(v_1,v_\ell,bv_1,0,\ldots,0)$. Thus the only tails are $s$ and $(1,[\ell=1],b,0,\ldots,0)$. The two heads are red with third bit $1-b$ and distinct fourth bits. All four vertices are distinct and $P(s)=s$. Among the three red answers only the nonsource tail can witness $1ab$, and it does exactly when $[\ell=1]=a$. The prints differ only in bit $t$ of the name in $S_i$. Every such pair $(i,t)$ forces a different essential input in the **same** scalar circuit. The ancestor cone of a single output depending on $r$ distinct inputs requires at least $r-1$ gates by connectedness and fan-in two. Here $r=\Omega(mw)$, proving the claim for each scalar and hence also for $A$. This absorbs $O_K(nN)+256B$ at linear copy scale, without assigning any lower cost to the full colour from this argument.

## A consequence for shared deletion costs

Inside just $101$ on $R$, take $Z_k$ to be the maximum, over groups of $k+1$ incomparable nodes at one or two consecutive depths, of the **least** single deletion loss $`C_R(T)-C_R(T\setminus\{u\})`$ in the group. Equally one can use groups of size $k+1$ through $2k$ at one depth. Take $k\ge1$ and empty maximum zero. The [descent](../bit-prefix-loss/loss.md#the-price-being-tested) at `cd3362dfd8f3aa0e51d9c825aef004f4fd431cce` gives

```math
A_{01}\le kB+k(m-3)(1+Z_k).
```

Indeed split the current at most $k$ demands to the next level. A split can be reversed with one OR, and each excess demand discarded at cost at most $Z_k$ by choosing a cheapest deletion. Split one by one, deleting immediately if needed, or split all before deleting in the one-depth case. At most $k$ splits and $k$ deletions occur per level. A deleted unprocessed parent needs no further split. Pay for the final fixed vertices by direct tests. These are comparisons of fresh optima on the same rows, even if every deletion replaces all shared gates.

Thus for any polynomially bounded positive $k=k(N)$, failure of polynomial-size colour on $U$ forces groups here with **every** loss above any given polynomial at arbitrarily large widths. It gives no efficient way to name those groups. The converse from the [unique terminal argument](../bit-sole-terminal/terminal.md#from-one-price-to-many-losses) has a missing step. Moving a varying payload bit into the colour slot can violate agreement. It does not supply a bit of one common terminal. No hardness premise or unrestricted colour lower bound has been proved.
