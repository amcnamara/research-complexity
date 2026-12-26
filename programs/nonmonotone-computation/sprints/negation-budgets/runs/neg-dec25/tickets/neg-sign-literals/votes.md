# Sharing an increasing vote across live branch disagreements

**SIGN · middle · candidate.** One positive copy of a residual guard can cover arbitrarily many mutually exclusive branch disagreements. Charge the remaining complements to individual cuts of the total vote count. In the example the exact mean bill falls from linear to less than one with a linear number of essential inputs per guard. The entire acceptance profile is preserved.

Use the [supervisor's literal model](../../reports/2026-12-26-092058-literals.md) at `7fec979b68a6567eeaf8709ab3add8646a9ea0b2`. A finite external law on $n$ bits is independent of the input. The source uses at most one NOT per draw, with all gates paid. On a total increasing target $F$ the signed margin at each word is

```math
(2F(x)-1)(2\Pr[f(x)=1]-1)\ge \delta,\qquad \delta=c\log_2(n)/n,\quad c\gt0.
```

A draw need not be increasing. The desired law uses binary positive DAGs on raw inputs and direct input complements, with arbitrary fan-out and depth. Constants and wires are free. One charged NOT per distinct complemented position suffices in a draw. Size is polynomial **in mean**, and the mean number of those positions must be bounded by a constant. All choices below, including any extra choices conditional on a source description, precede the input.

## A sufficient condition

Decompose the law nonuniformly as a mixture of uniform lists. Splitting masses and repeating entries are allowed. The number of lists is unrestricted. Use a common polynomial cap on list length. The following test works on each list, with its costs and errors averaged using the original list weights.

* There are $k$ switch draws and $h$ helper votes, $`L=k+h\ge1`$. The helpers equal one positive function $H$. Zero helpers are allowed. A leftover positive draw may always be put alone in a list. For switch $i$ use the [shared freeze](../neg-sign/proof.md) at `afe0a2195debf4deb4561b6d858189b0908a9134`, with positive $`A_i\le B_i`$ and positive guard $`G_i`$. The output is $`f_i=A_i\lor(B_i\land\neg G_i)`$. Freeze **all** uses together.
* Supply two tests $`P_i\ge Q_i`$ built positively from raw inputs, selected input complements and any positive internal gates. Only where $`A_i=0,B_i=1`$ require that $`\neg G_i`$ equal $`P_i`$ if $`H=0`$, and $`Q_i`$ if $`H=1`$. For example if on this region $`G_i`$ is a positive circuit of $H$ and some marked bits, dualize its two cofactors with the marked bits complemented. The identity can also use implications from internal gates that hold only on that region.
* Form the following two counts. The ordering of tests and the identities above give $`a\le b`$ and the displayed total score $S$ of the original votes.

```math
\begin{aligned}
b&=\sum_{i=1}^k \left(A_i\lor(B_i\land P_i)\right),
& a&=\sum_{i=1}^k \left(A_i\lor(B_i\land Q_i)\right),\\[0pt]
S&=\begin{cases}b&H=0,\\[0pt]a+h&H=1.\end{cases}
\end{aligned}
\qquad (1)
```

In particular $`b-a`$ counts only live switches still depending on $H$. Compute the $L$ positive cuts below, with out-of-range thresholds interpreted literally.

```math
C_j=[b\ge j]\lor(H\land[a+h\ge j]),\qquad 1\le j\le L.
\qquad (2)
```

Choose $j$ uniformly. At low words exactly $b$ cuts pass. At high words the two prefixes have union length $`\max(b,a+h)`$. Thus the exact excess of the list acceptance probability is

```math
e(x)=\frac{H(x)}L\,(b(x)-a(x)-h)_+.
\qquad (3)
```

**Exact case.** It suffices that $`b-a\le h`$ wherever $`H=1`$. With the same frozen tests this is necessary for (2) to preserve every probability. For a dual choice use $`[a+h\ge j]\land(H\lor[b\ge j])`$. This loses exactly $`(1-H)(b-a-h)_+/L`$ in probability. The condition now concerns only low words. These tests permit arbitrary overlap on the other side.

**Approximate case.** With (2), require $`\mathbb E e(x)\le\delta/4`$ only at words where $`F(x)=0`$. Then signed advantage is at least $`\delta/2`$ everywhere. With the dual cuts bound the loss only on true words. One may mix both kinds of lists, charging their adverse parts separately, or use the net signed error. These bounds are pointwise in $x$. A bound averaged over a distribution of inputs would not suffice.

**Charges.** Compute all thresholds by a prefix counting table, extending each threshold by one new vote using one AND and one OR. With $s$ the sum of supplied circuit sizes per list, including all auxiliary gates and the computation of $H$, all the unsimplified cuts together cost $`O(s+L^2+n)`$. Each selected cut can use the whole table. Require polynomial mean $s$, which follows for source copies alone from polynomial mean draw size and the length cap. The proof never raises the random source size to a higher power. Branch gates can be shared within a cut. Allow positive simplifications of individual cuts, charging their actual mean size if larger. If $`J_j`$ contains the positions actually complemented in the implementation of cut $j$, the remaining condition is

```math
\mathbb E_{\rm list}\left[\frac{1}{L}\sum_{j=1}^L |J_j|\right]=O(1).
\qquad (4)
```

A bounded mean union per list suffices. A larger union can work as shown below. This is a sufficient structural test with a supplied decomposition. No procedure for finding a best grouping or simplifying arbitrary cuts is assumed.

## A sharp example with different guards

Take $m$ data bits, $`k=2^\ell`$ with $`\ell=\lfloor\log_2(m/\log_2 m)\rfloor`$ for large $m$, an extra $k$ bits $`y_i`$, and $`\ell`$ selector pairs. Thus $`n=m+k+2\ell`$. Let $H$ be majority on the data with ties accepted. Write $D$ for some selector pair being double and $`E_i`$ for all the prescribed selector bits of address $i$ being present. When $`D=0`$ at most one address holds. Set

```math
A_i=D,\quad B_i=D\lor E_i,\quad G_i=H\lor y_i,\quad
F=D\lor\bigvee_i E_i.
\qquad (5)
```

Use one list of the $k$ switches with **one** helper $H$. Give each entry one vote. Add $k$ constant ones and two votes for $F$, for $`N=2k+3`$ equal votes overall. The increasing target $F$ is defined also on all invalid selectors. At a false word the first list contributes at most one. At a true word the two votes for $F$ suffice. Both bounds are attained, so the worst signed advantage is $`1/N=\Theta(\log n/n)`$. All source sizes are polynomial. Each switch genuinely falls along every data direction and along its own $`y_i`$, by choosing the unique address and setting the other guard inputs at the boundary.

Take $`P_i=\neg y_i`$, $`Q_i=0`$. The residual disagreement count is at most one. On $`D=1`$ the original list score is $`k+H`$. On $`D=0`$ it is $`H\lor\bigvee_i(E_i\land\neg y_i)`$. Hence the first cut is

```math
D\lor H\lor\bigvee_i(E_i\land\neg y_i).
```

Cuts two through $k$ are simply $D$ and the last is $`D\land H`$. Only one cut contains complements. Including the extra votes, the mean is $`k/N\lt1/2`$.

This value is **optimal for the entire acceptance profile**, even allowing arbitrary literal-only redesign and unlimited size. At the unique address $i$ with $`H=0`$, turning on $`y_i`$ decreases acceptance probability by $`1/N`$. A literal-only draw cannot fall there unless it uses that complement. Sum the necessary inclusion probabilities over all $i$. In contrast, preserving only the target advantage here costs zero literals by using $F$ itself.

Reproducing each source draw exactly would cost at least $`k(m+1)/N`$ literals in mean. Even requiring only signed advantage $`1/N`$ for each draw separately would cost at least $`k(m+1)/N^2=\Omega(\log n)`$. At any falling edge of that draw the conditional acceptance probabilities must differ by at least $`1/N`$, forcing at least this much conditional probability on the corresponding complement. This contrast does not require a gate lower bound. The elementary edge test is the one in [Koroth and Sarma, Propositions 8–9](https://arxiv.org/pdf/1404.7443v1#page=6). The pooling and the cut-specific charge use the external law.

## No bound on conditional support

A second sufficient condition applies without a short exact list. Suppose a mixture component has a common $H$ and marked set $J$ for all its switches. For each draw let $Z$ be the difference of its two contributions to $b$ and $a$, setting $`Z=-1`$ on helper draws. Suppose at every high word of target value zero,

```math
\mathbb E[Z(x)\mid\text{component}]\le 0.
```

Assume polynomial mean charge for the supplied circuits, counting $H$ once per component and switch tests at their draw weights. It suffices that the component mean of $`|J|`$ be bounded. Sample the component once, then sample $`L=\lceil16/\delta^2\rceil`$ independent entries from it and use (2) on this list. Every gate in the resulting cut is charged. The uncorrected sample mean has exactly the original conditional expectation. By (3) the added error on a high false word is at most the expected absolute deviation of the sample mean of $Z$ from its conditional expectation. This is at most $`1/\sqrt L\le\delta/4`$ by variance since $`|Z|\le1`$. Low words incur zero excess. All true words can only gain. Thus the same order of pointwise advantage survives with polynomial mean size and at most $`|J|`$ literals in each conditional draw. No union bound, random access to the actual input, or second moment of the **size** is needed.

[Votes.lean](Votes.lean) checks the local live identity, its sum over the switch rows and the exact excess in the count of passing cuts. The circuit implementation, law and example are hand arguments.
