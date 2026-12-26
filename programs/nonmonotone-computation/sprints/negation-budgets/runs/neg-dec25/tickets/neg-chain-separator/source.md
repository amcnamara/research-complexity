# A source that forces new work after reading its internal gates

A single linear-size circuit on the fixed alternating guard can require substantial computation **above** a library of its own gates, even with input restrictions and duals. The construction below takes any positive circuit $H$ as a parameter. The [transfer](transfer.md) forces the additional computation to recover $H$ over its own inputs, up to small positive formulas substituted for library leaves. The statement concerns the presentation of the source. A different positive circuit of linear size computes the answer.

## Separator and allowed uses

Use a single increasing output on the entire Boolean cube. All source gates are binary AND or OR, except for one shared unary NOT on the positive guard $G$. Wires, input bits and constants are free. Depth and fan-out are unrestricted. Freezing the NOT to zero and one gives positive functions $`A\le B`$. Put

```math
f=A\lor(B\land\neg G),\qquad
\mathcal P=\{B=1,G=0\},\qquad
\mathcal N=\{A=0,G=1\}.
```

Require a positive output $S$ equal to one on $`\mathcal P`$ and zero on $`\mathcal N`$. This suffices since $`A\lor(B\land S)=f`$ in both guard cases. Conversely $f$ itself separates.

Allow a new unbounded fan-in positive DAG with **any** arrangement and unlimited sharing. Count its AND and OR gates and its distinct input signals. Each signal may be a raw bit, constant, or any gate of the supplied guard or either frozen circuit, including their outputs. For each use one may also choose the positive dual $`g^*(x)=1-g(\mathbf1-x)`$ and pin any subset of raw coordinates to constants throughout the chosen gate. Duality before or after pinning gives the same options by flipping pinned constants. Each distinct choice of gate, polarity and restriction may be reused for free. The bound even grants free evaluation of each such signal. Count how many are selected, since there are exponentially many possible restrictions. Selection, layout and constants can use the entire source description. Neither polarity supplies a NOT of a gate on the original input.

The additional depth starts above these signals. The family of unpinned original gates has only linear size, so granting all of them without counting inputs is harmless there. A restriction keeps every unpinned coordinate in its original place. It cannot move another input to that position or set a wire inside the circuit independently of its other uses.

## Guard and data

Use [the alternating family](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/balanced.md). Set $`C_0`$ to one input and $`C_{j+1}`$ to an AND of two ORs each over two disjoint copies of $`C_j`$, all inputs distinct. For each sufficiently large $j$ take

```math
G=C_j,\quad N=4^j,\quad k=\lfloor(j-5)/6\rfloor,\quad n=4^k,\quad W=C_k .
```

Thus $`N=\Theta(n^6)`$. Use a copy of $W$ in the first OR at the root, with $n$ ports $w$. In the second OR at the root, reserve one whole $`C_{j-1}`$ for padding and call the other $`C_{j-1}`$ the payload subtree. On the path from $W$ up to but excluding the root AND, let $J$ be the OR of **all raw bits** in the siblings at OR steps. Let $P$ be the AND of all bits in the siblings at AND steps and all padding bits. Consequently $`J=0,P=1`$ forces $`G=W`$ independent of the payload.

Take a nonconstant positive binary DAG $H$ on $n$ bits with $h$ gates, after removing constants by simplification. The payload contains the following inputs.

* A table of $n$ rows of $`q=n^2`$ data bits $`b_{ia}`$ each, with $`0\le a\lt q`$.
* A binary address string of length $`r=2n+n\log_2 q`$ represented by pairs of input bits, or rails, one for each possible value. The intended fields are two $n$-bit masks $`X,Y`$ and one column number $`s_i`$ per row. Also supply a rail pair for the XOR of every unordered pair of address bits. These are all independent inputs. Call a string with exactly the indicated rails on a valid encoding.
* Two selectors $`u,v`$. Any unused positions are extra inputs.

Use only $`2^{j-1}`$ available positions for data, address rails, check rails and selectors. Choose these positions by retaining one child at each AND and both children at each OR of the payload subtree. They suffice since $`nq+r(r+1)+2\le 2^{j-1}`$ eventually. This layout makes the lowest common ancestor of any two retained positions an OR. When the extras are constant, every internal gate of this subtree simplifies to a constant or an OR over some retained bits. Its dual has the corresponding AND property. This applies after any further pins.

## Positive implementation

For each of the $`R=r(r+1)/2`$ encoded bits including checks, test occupancy by an OR of the rails. Let $D$ require every pair occupied. Let $C$ detect a double occupancy or a present triple of address, address and check rails inconsistent with XOR. Use four three-way products per check. Thus $`D=1,C=0`$ is exactly validity. Write $`X_i^0,Y_i^0`$ for the zero rails of the two masks. Compute

```math
L=D\land\bigwedge_i(X_i^0\lor w_i),\qquad
U=C\lor\bigvee_i(Y_i^0\land w_i),\qquad
z_i=\bigvee_{a=0}^{q-1}\big([s_i=a]\land b_{ia}\big).
```

Here each address test is a conjunction of the indicated rails. On valid encodings $L$ tests $`X\subseteq w`$ and $U$ tests $`w\not\subseteq Y`$, identifying words with their sets of ones. Validity makes no promise about $`X,Y`$ or their guard values. Use separate binary reduction trees for the displayed ANDs and ORs, so that intermediate products and sums have the same bounded number of alternating layers as the full tests after merging like gates.

The only two copies of $H$ in the source take these modified inputs,

```math
a_i=U\lor\big(L\land(W\land z_i)\big),\qquad
b'_i=U\lor\big(L\land(W\lor z_i)\big).
```

In either copy, **every** gate representing a subfunction $K$ of the original DAG, including a modified input itself, evaluates to

```math
K(a)=U\lor\big(L\land W\land K(z)\big),\qquad
K(b')=U\lor\big(L\land(W\lor K(z))\big). \qquad (1)
```

Indeed every constant-free positive subfunction maps the uniform zero and one inputs to their common bit. This proves both identities by cases.

Let $`R_0`$ be the OR of all ports of $W$ and all payload inputs except $`u,v`$. Set

```math
\Phi(t)=J\lor\big(P\land((u\land t)\lor(v\land R_0))\big),
\qquad A=\Phi(H(a)),\qquad B=\Phi(H(b')) .
```

The two functions are ordered on all words. When the outer expression depends on its argument, $`G=W`$. Using (1) on the low and high cases separately gives

```math
f=\Phi\big(U\lor(L\land H(z))\big). \qquad (2)
```

This proves total monotonicity with no promise. For the actual source split $`p=\neg G`$ between two consumers by using $`(p\land e^0)\lor(p\land e^1)`$ instead of $p$ in $`A\lor(B\land p)`$, with the rails $`e^0,e^1`$ of one column-address bit. A difference between the branches requires $`L=1,U=0`$, hence the pair is occupied. This keeps both cofactors. The extra positive gates after freezing are included in the library.

Every port matters to $G$ by the disjoint tree. For $f$, with $`P=1,J=0,u=0,v=1`$ expose each bit in $`R_0`$ in turn, and expose $v$ with $`R_0=1`$. With both selectors off expose each bit in $J$. With $`J=u=0,v=R_0=1`$ expose each bit in $P$. With $`J=v=0,P=1`$ and $`C=1`$ expose $u$.

## Ordered tests

Fix $`X\subseteq Y`$ with $`W(X)=0,W(Y)=1`$, and any columns $`s_i`$. For each $`x\in\{0,1\}^n`$ make two words $`l(x)\le h_+(x)`$. Use $`J=0,P=1,u=1,v=0`$, all extras zero, the same valid encoding, $`b_{i,s_i}=x_i`$ and all other data zero. Use $`w=X`$ below and $`w=Y`$ above. Then both words have $`L=1,U=0`$ and $`z=x`$. Thus

```math
\begin{array}{c|cccc}
 &G&A&B&f\\[0pt]
l(x)&0&0&H(x)&H(x)\\[0pt]
h_+(x)&1&H(x)&1&H(x)
\end{array}
```

The lower word is in $`\mathcal P`$ when $`H(x)=1`$ and the upper in $`\mathcal N`$ when $`H(x)=0`$. Both pins of the NOT fail and either consumer can be decisive by the choice of column. A positive separator in fact has to agree with $H$ throughout each of these intervals.

## Binary costs

Let $`M=\binom r2`$. Allow $`N-1`$ gates for $G$ including $W$, at most $N$ for $`P,J,R_0`$ together, $2R$ for occupancy and $`2R+12M`$ for all error tests and their union. Budget $4n$ for $`L,U`$, $`nq(\log_2 q+1)`$ for the lookups without prefix sharing, $6n$ for modified inputs, $2h$ for the copies, ten gates for the two outer expressions and six for the NOT, its two consumers, their OR and the final AND and OR. This is $`O(N+h)`$. Formula (2) gives the same order of positive cost with a single new copy of $H$.

If an assembly has $t$ distinct library inputs, $b$ added gates and $e$ incidences into these gates, computing each requested signal by a fresh copy costs at most $t$ times the source gate count. A binary implementation of the assembly costs at most $`e\le b(t+b)`$ after removing repeated inputs. Add the cost of both positive branches and two binary gates to produce the final answer. These upper bounds permit sharing and account even for separately pinned copies. The lower bounds apply already to $`t+b`$ with all library computation granted.
