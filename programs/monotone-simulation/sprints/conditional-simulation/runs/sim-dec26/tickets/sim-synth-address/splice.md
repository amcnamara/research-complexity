# Adding a unary rank in one pass through the graph circuit

**Candidate for reuse.** A positive test of the sum can use every binary gate of the native circuit just once. It needs access to the inputs of the removed NOT gates. Those very wires determine what to put in their places. The operation works on every complemented binary address and adds linear size in the unary and binary widths.

## Inputs and conclusion

Use exact nonuniform DAGs with binary AND and OR, unary NOT including on inputs, and free constants, wires and fan-out. Count a shared gate once. A positive circuit has no NOTs. All logarithms are binary.

* The native graph circuit has total size $S$, with $q$ NOTs. Write $h$ for their input word in topological order, most significant first, interpreted as an integer with gaps retained. Set $`R=2^q`$. Let $f$ be the graph answer.
* The tree data supplies $`r\in\{0,\ldots,K-1\}`$ through positive wires $`U_i=[r\ge i]`$ for $`0\le i\lt K`$, with $`U_0=1`$. It also supplies positive pairs $`P_i,Q_i`$, required to give the two branch answers only when $r=i$. Call the simultaneous cost of these wires $T$.
* Put $`F=\mathrm{Maj}_3(P_r,Q_r,f)`$, $`M=K+R-1`$, $`d=\lceil\log M\rceil`$. The only additional inputs to the positive test are $d$ bits encoding $`W=2^d-1-\ell`$ and one bit $e$.

The following single test, on the whole address cube, costs at most $`S+40(K+d)`$ beyond $T$.

```math
[2(r+h)+F\ge 2\ell+1-e].
\qquad (1)
```

Consequently an exact circuit for $F$ with the $d$ NOT inputs spelling $r+h$ has total size at most

```math
T+(d+1)\big(S+40(K+d)\big)+d .
\qquad (2)
```

For the readout use the [GLOBAL inverse](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md#a-comparison-with-no-address-promise). At each step set $e=1$ and ask for the cut whose rank address appends one to the recovered prefix and fills the suffix with zeros. This returns the next bit. Its one NOT gives the complement needed in later addresses. The last call uses the recovered rank and $e=0$. It returns $F$. Every call has its own gates. They all read the same tree wires. This also handles $d=0$.

## Why the carry does not require a negative wire

A literal shift of the [native comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) would set its complemented address to $`R-1-\ell+r`$ in range. With $q=2$ and $`\ell=2`$, increasing $r$ from zero to one changes this word from $01$ to $10$. Unary threshold wires alone cannot do that positively. This issue persists when equality is promised and the hidden answer can be either bit.

Instead retain the binary gates once in topological order. Replace the NOT at weight $`2^j`$ everywhere by $`z_j`$, calling its incoming wire after earlier substitutions $`p_j`$. Process positions from $q-1$ down to zero. Define

```math
H_{\gt j}=\sum_{k\gt j}2^kp_k,\qquad
z_j=[r+H_{\gt j}+2^j\gt\ell]
=[r+W+H_{\gt j}+2^j\ge 2^d].
\qquad (3)
```

The higher positions are already available. While all previous replacements are truthful, $`H_{\gt j}`$ is the true high part of $h$ and $`p_j`$ is its next bit. At a first incorrect replacement there are two cases.

* For $`p_j=z_j=1`$ the total rank is at least $`r+H_{\gt j}+2^j\gt\ell`$.
* For $`p_j=z_j=0`$ the total rank is at most $`r+H_{\gt j}+2^j-1\lt\ell`$.

Write $`H=\sum_j2^jp_j`$ and $g$ for the frozen graph output. Build the following gates, for all $`0\le i\lt K`$ together.

```math
\begin{aligned}
G_i &= U_i\land[W+H+i+1\ge 2^d],\\[0pt]
B &= \bigvee_i G_i,\qquad C=\bigvee_i\big(U_i\land[W+H+i\ge 2^d]\big),\\[0pt]
P &= \bigvee_i(G_i\land P_i),\qquad Q=\bigvee_i(G_i\land Q_i),\\[0pt]
y &= C\lor\big(B\land(e\lor\mathrm{Maj}_3(P,Q,g))\big).
\end{aligned}
\qquad (4)
```

By taking the largest enabled $i$, $B$ tests $`r+H\ge\ell`$ and $C$ tests $`r+H\gt\ell`$. At equality only $`G_r`$ is true. Thus if all replacements were truthful, $H=h$ and $g=f$, and (4) gives (1), including addresses outside the attained range. To handle errors, starting at $j=0$ and going up to $q-1$, replace $y$ by

```math
(p_j\land z_j)\lor\big((p_j\lor z_j)\land y\big).
\qquad (5)
```

The earliest error in forward order overrides every later wire by the correct strict comparison. Earlier truthful positions pass it unchanged. At an exactly selected total rank, (3) therefore supplies every true complement. No gate tests whether a replacement was truthful.

## Linear cost of all shifted tests together

Use two arrays of positive threshold wires. Their two directions are compatible because the first array has no graph inputs. Extend the $p$ bits above the graph by zeros. Write $`W_j`$ for bit $j$ of $W$ with bit zero least significant. Let $`L_j=\lceil(K-1)/2^j\rceil`$.

**Low positions first.** For $`0\le k\le L_j`$ store the unary bits $`C_j(k)=[c_j\ge k]`$ of

```math
c_j=\left\lfloor\frac{r+(W\bmod 2^j)}{2^j}\right\rfloor,\qquad
c_0=r,\qquad c_{j+1}=\lfloor(c_j+W_j)/2\rfloor .
```

Thus $`C_0=U`$. Index zero is one and an index above $`L_j`$ is zero. For $`k\ge1`$ use $`C_{j+1}(k)=C_j(2k)\lor(W_j\land C_j(2k-1))`$. This is unary carry propagation, as in [Beimel and Weinreb, Section 2, p. 4](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=4).

**High positions first.** Maintain a second array for $`0\le k\le L_j+1`$,

```math
D_j(k)=\left[\lfloor W/2^j\rfloor+
\sum_{a=j}^{d-1}p_a2^{a-j}+k\ge 2^{d-j}\right].
```

Start with $`D_d(k)=[k\ge1]`$. To descend a step let $`b=\lfloor k/2\rfloor`$ and define

```math
\begin{aligned}
E_j(p,k)&=
\begin{cases}
W_j\land p & k\text{ even},\\[0pt]
W_j\lor p & k\text{ odd},
\end{cases}\\[0pt]
D_j^{p}(k)&=D_{j+1}(b)\lor(E_j(p,k)\land D_{j+1}(b+1)).
\end{aligned}
\qquad (6)
```

Indeed $`\lfloor(k+W_j+p)/2\rfloor=b+E_j(p,k)`$. Since $`L_{j+1}=\lceil L_j/2\rceil`$, both requested entries exist. For a graph position first take

```math
z_j=\bigvee_{k=0}^{L_j}\big(C_j(k)\land D_j^{1}(k)\big).
\qquad (7)
```

The largest enabled $k$ is $`c_j`$. Dividing (3) by $`2^j`$ and rounding down on the left gives exactly (7). Then store $`D_j(k)=D_j^{p_j}(k)`$. For positions above the graph just store $`D_j^0`$. There is no feedback to an earlier gate. Finally the two bracketed tests in (4) are $`D_0(i+1)`$ and $`D_0(i)`$. The extra entry at every layer pays for the weak boundary, even when $d=0$.

**Gate count.** With one OR per term even for the first term of each union, the implementation spends

```math
S-q
+2\sum_{j=1}^d L_j
+3\sum_{j=0}^{d-1}(L_j+2)
+5\sum_{j=0}^{q-1}(L_j+1)
+4q+8K+7 .
\qquad (8)
```

The sums pay for the low array, high array and every use of (7), including recomputing (6) with one substituted. The last terms pay for (5) and (4). Since $`\sum_{j=0}^{d-1}(L_j+2)\le2(K-1)+3d`$ and $`q\le d`$, this is at most $`S+40(K+d)`$. High fan-out of a removed NOT requires just the one replacement wire.

## Evidence and attribution

[GLOBAL's later sum construction, (5)–(7)](https://github.com/amcnamara/research-complexity/blob/a198d84b73b830537497bfac770d9605355f4ada/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#combining-the-ballots) already opposes two tests and uses the majority fold. It permits an arbitrary supplied graph comparison on a promise of both address signs and buys a comparison per graph bit. Here the actual native DAG gives that next bit internally, conditional on truthful earlier replacements. Equations (3) and (6)–(7) give the total test with only the complemented address and one graph pass. The fixed comparisons and qualitative summation precede both arguments. See [Nunley, Section 11, p. 18](https://hexagonmath.org/pdf/2612.04373v1#page=18) and [Fathi v1, Lemma 7, Proposition 11 and Section 23](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). Priority is open.

From the repository root run

```sh
p=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-address
python3 -B "$p/splice.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$p/Splice.lean")
```

[Gate replay](splice.py) constructs 60 DAG pairs over $`0\le q\le4`$ and $`K\in\{1,2,3,4,5,9\}`$. One source exposes all rank and answer pairs. The other has dependent NOTs, fan-out and gaps. It checks (8), every address including both parity bits, and the complete signed readout against the direct score. There are 1,478,480 addressed checks and 42,600 signed rows, with all off-rank branch answers independent through $K=3$. For the cascade at $K=9$ and $q=4$, $d=5$ and the source, positive and signed costs are 20, 302 and 1,817 excluding the branch inputs.

[Splice.lean](Splice.lean) checks (3)–(5) on arbitrary conditional traces with the true leaf answer, the two arithmetic steps, unary selection and uniqueness for arbitrary off-rank data. The five axiom reports on Lean 4.19.0 use at most `propext`, `Classical.choice` and `Quot.sound`. The correspondence to a shared DAG, the array bounds, the price and the applications are hand arguments. No independent review is claimed.
