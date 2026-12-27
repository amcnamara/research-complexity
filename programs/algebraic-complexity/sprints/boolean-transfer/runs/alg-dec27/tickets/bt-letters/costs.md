# What the product buys and what the gates cost

Use the notation of [the unit comparison](unit.md). Put $`W=O(D+(N+B)\log_2(2b))`$ for its width. Here products are sums of nonnegative rank-one matrices on the entire ordered square of binary words. All real gates and ordinary Boolean gates below are deterministic.

## Corrections and other alphabet costs

If $0\lt\epsilon\le1$, mixing in $(1-\epsilon)H_N$ gives $H_N-\epsilon K$ at width at most $W+2N$. On the full accepting by rejecting cut of any nonconstant predicate, let $J$ be all ones. A given correction product of width $r$ for $K-\delta J$ gives

```math
 (H_N-\epsilon K)+\epsilon(K-\delta J)=H_N-\epsilon\delta J .
```

At $\epsilon=1$ this costs at most $W+r$ and preserves $\delta$ exactly. If the starting product is already supplied there is no need to pay for it again. This improves the $4ND$ forward allowance in [the earlier correction comparison, equation (1)](https://github.com/amcnamara/research-complexity/blob/419a3888fa77884fb79a5a0592cc85f4a5811c9e/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-gram/transport.md). If a tuple occurs on both sides, $K-\delta J$ has a negative entry for every $\delta\gt0$. The forward construction itself has no fiber requirement. It does not establish any strict norm gap or improve the reverse decoding shift by itself.

The same bound plus $D$ handles

```math
 H_N-\sum_i\alpha_i c_i(P_i x,P_i y),
 \qquad 0\le c_i(u,v)\le [u\ne v].
```

Just add the differences from the disagreement costs, using one product per row symbol of each table. This includes all local metrics of diameter at most one and disagreements of arbitrary functions of a single letter. If total weight is below one, normalize the positive part and mix with ordinary Hamming distance. No symmetry of the tables is necessary.

There is an obstruction to using the [weighted affine comparison](https://github.com/amcnamara/research-complexity/blob/21b8aa3b209a019f99d1113290f03e2ad2b6d46b/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/weighted.md#weighted-affine-comparison) directly. That result charges a sum of bit disagreements of mass at most one. Averaging all binary characters on each letter gives exactly $K/2$ within this budget, including the trivial characters. Suppose instead that a sum of bit disagreements of total mass $s$ dominated $K$ on every pair. For independent uniform inputs any bit has disagreement probability at most $1/2$, even a nonlinear one. Therefore

```math
 s\ge 2\sum_i \alpha_i(1-1/|\mathrm{im}\,P_i|).
```

For surjective four-symbol letters this is $3/2$. In general on the image alphabet the lower bound is attained by taking every nontrivial binary character with weight twice its uniform mass. This obstruction concerns using one mass-limited comparison and adding a nonnegative remainder. The parity branches in (2)–(4) of [the proof](unit.md#half-sized-increments-on-equal-parity) avoid that restriction.

## Thresholds using all the letters

[The weighted letter bound](unit.md) preserves the score gap of a threshold normalized by the sum of the ranges of its letter tables. In a DAG one must additionally account for downstream uses.

Consider $G$ real threshold gates with arbitrary reuse and scores

```math
 \ell_h(x)=\sum_i V_{hi}(P_i x)+\sum_{g\lt h}a_{hg} z_g(x),
```

where $z_g$ is the bit produced at gate $g$. The tables are arbitrary, with the same fixed letters available at all gates. There is no free access to other inputs. Ordinary input bits can be included as additional binary letters. Substitute constants and fix an output $o$ with nonconstant value $f$. At gate $h$ let $l_h$ be the largest score at zero, $u_h$ the smallest score at one, and $\gamma_h=u_h-l_h\gt0$. These exist on reachable inputs, including for either convention on ties. Set $r_h=[h=o]$. In reverse gate order define

```math
 \lambda_h=\frac{r_h+\sum_{g\gt h}\lambda_g |a_{gh}|}{\gamma_h},
 \quad
 B_i=\sum_h\lambda_h\,\mathrm{osc}(V_{hi}),\quad
 T=\sum_i B_i ,
```

where oscillation is the largest minus smallest table entry. Then

```math
 \mathrm{rank}_+(H_N-T^{-1}d_f)\le W+2D+4G . \qquad (6)
```

In particular this is the same bound on the cut at shift $1/T$. For one threshold it gives the ratio of the actual class gap to the sum of table oscillations.

To prove it put
$`F_h=\lambda_h\ell_h-\sum_{g\gt h}\lambda_g a_{gh} z_g`$.
The amount subtracted varies by at most $\lambda_h\gamma_h-r_h$. Thus $F_h$ has upper bound $c_h$ on zero and lower bound $c_h+r_h$ on one, taking $c_h$ to be $\lambda_h l_h$ minus the minimum subtracted amount. Call the respective nonnegative slacks $s_h$. The two trace differences satisfy

```math
 \sum_h \Delta z_h\Delta F_h
   =\sum_{i,h}\lambda_h \Delta z_h\,\Delta V_{hi},
 \qquad
 \Delta z_h\Delta F_h=r_h d_{z_h}+d_{z_h}(s_h(x)+s_h(y)).
```

The first identity cancels each forward gate use against its reverse use. Here $\Delta V_{hi}=V_{hi}(P_i x)-V_{hi}(P_i y)$. For each letter take

```math
 A_i(x,y)=\tfrac12 B_i d_{P_i}
          -\sum_h\lambda_h(z_h(x)-1/2)\,\Delta V_{hi}.
```

It is nonnegative by the definition of oscillation, and costs $q_i$ terms by fixing the column letter. Add its transpose. Summing these products and all the two-margin gate products gives exactly $\sum_i B_i d_{P_i}-d_f$ in at most $2D+4G$ terms. A cube edge changing $f$ shows $T\ge1$. Now apply (1) with masses $B_i/T$ and add the residual divided by $T$.

This uses [SYNTH's reverse prices](https://github.com/amcnamara/research-complexity/blob/c02bde197bd325017b1338379dfc80d38e179f1c/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/gates.md#budgets-along-the-circuit) and [the centered one-hot calculation](https://github.com/amcnamara/research-complexity/blob/71b757648e634c9f00911385f871d300d56ea915/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-threshold/decoder.md#using-the-one-hot-constraint). The same letter may feed all gates. Its contribution to width is charged once, and the price includes all later uses. Description size of the real tables, gate arity, precision and the cost of producing the letters are separate resources.

## A scalar output can cost many ordinary gates

For this comparison take $L=N$ and $q_i=4$ with equal weights. Choose all $N^2$ column symbols independently and uniformly from the three **nonzero** symbols. Every input edge attains the full price. With high probability the following occur together.

1. Ordinary rank of $H_N-K$ is $4N+1$. Its nonnegative rank is between that and $O(N\log N)$.
2. Computing the **integer** $S(x)=NK(x,0)$ in binary requires $\Theta(N^2/\log N)$ fan-in-two Boolean gates with arbitrary reuse. This also lower-bounds computation of the list of raw letters up to an additive $O(N\log N)$.
3. For every fixed $c$, a joint Boolean evaluator for one side of any width $O(N\log^c N)$ product with logarithmic-bit rational entries requires $\Omega(N^2/\log N)$ gates. A version for approximate normalized entries is proved below.

For the first assertion expand on Walsh characters $\chi_s(x)=(-1)^{s\cdot x}$. With $J$ now the full square of ones,

```math
 H_N-K=(N/2-3/4)J-\tfrac12\sum_j\chi_{e_j}\chi_{e_j}^\top
       +\frac1{4N}\sum_i\sum_{u\ne0}\chi_{P_i^\top u}\chi_{P_i^\top u}^\top.
```

Each nontrivial two-bit character gives a mask with independent coordinates of bias $\Pr[1]=2/3$. Its largest atom is at most $(2/3)^N$. Equality of two different masks within one letter implies a third is zero. Across letters the masks are independent. A union bound shows the $3N$ masks are distinct, nonzero and avoid all singletons with high probability. Then orthogonality gives the asserted rank.

For the second assertion we must account for collisions between lists giving the same scalar function. Every nonzero mask occurring in a letter appears with strictly negative Fourier coefficient in $S$, since

```math
 S(x)=3N/4-\tfrac14\sum_i\sum_{u\ne0}\chi_{P_i^\top u}(x).
```

In particular each of the $2N$ binary coordinate rows of the letters belongs to a set of size at most $3N+1$ determined by $S$, allowing zero. At most $(3N+1)^{2N}$ of the $3^{N^2}$ descriptions therefore yield any one $S$. For $r$ gates, by padding, the number of functions is at most
$`16^r(N+r+2)^{2r+\lceil\log_2(N+1)\rceil}`$.
Name the truth table and two predecessors at each gate and all output wires. Taking $r=\lfloor N^2/(16\log_2 N)\rfloor$ gives probability $`2^{-\Omega(N^2)}`$ of such a small circuit. Conversely split inputs into blocks of $\lfloor\log_2 N\rfloor$ bits, compute all subset parities within each block with at most $N$ gates, and assemble each of the $2N$ raw rows by one XOR per block. Testing each symbol for nonzero and adding the indicators costs another $O(N\log N)$. Compare [the classical matrix counts before Fact 1 in Find et al.](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920253#page=5). Here the scalar count alone retains almost all the information needed for counting.

For the third assertion write $H_N-K=\sum_{j=1}^r U_j V_j^\top$. Remove zero terms and rescale each row factor to maximum one. Then $0\le V_j(0)\le N$ by nonnegativity at a maximizing row. Set $k=\lceil\log_2(4Nr(N+1))\rceil$. A joint evaluator returning the row factors rounded down to $k$ fractional bits suffices. Hardwire the similarly truncated values of $V_j(0)$. Each product loses at most $(N+1)2^{-k}$, so subtracting the resulting sum from $H_N(x,0)$ and multiplying by $N$ gives $S(x)$ to error at most $1/4$. Rounding recovers the integer. Ordinary binary arithmetic takes $O(r\log^2 N+N\log N)$ additional gates using schoolbook multiplication and addition. This is $o(N^2/\log N)$ in the stated width regime. For an exact evaluator of unnormalized rational row entries of logarithmic bit length, hardwire each row maximum, itself one of the entries. Division and truncation take only $O(\log^2 N)$ gates per term by binary long division. The column assertion follows by symmetry. This reasoning charges simultaneous output of all factors on a word. It makes no lower bound claim for evaluating one requested entry or for gates with arbitrary real constants.

## A direct evaluation upper bound

For equal weights the constructed product itself admits nonuniform Boolean evaluation on either side with

```math
 O\big(((N+B)b+D)\log^3(2D)\big)
```

two-input gates. Fix the lists, signs and rounded integer matrices as constants. A block needs $O(nM+n^2)$ small integer operations to evaluate all its signed scores, projected bits, margins and rounded rows. Add $O((n+M)\log(2b))$ operations for folds and local products. The block parity and prefix states use linear extra work. The merges cost $O(pM)$ operations, where $p$ is the number of blocks. Evaluate the raw letters with at most $N\sum_i d_i$ XOR gates, within $O((N+B)b)$. For the final excess each column-side entry with specified row symbol depends on the XOR difference of the two original symbols and on the parity difference. Prestore the two tables indexed by this difference. All translations by the actual symbol are obtained simultaneously using $d_i$ stages of controlled swaps, toggling one address bit at a time, on $q_i$ words per table. The row indicators also fit in $O(q_i(1+d_i))$ elementary operations. All these operations use $O(\log(2D))$ bits, since the products use bounded denominators as in (1). This gives the displayed loose upper bound. It does not charge a search for the good lists or signs.

## Verification

[Exact tests](application.py) check all 16 bit cuts of a four-symbol alphabet. They also check the boundary of the projection argument. The three projections retaining two of three bits have detection fraction $2/3$ on the three basis vectors. Using one of the projections twice in place of another can make the equal-parity excess negative. The same tests apply (6) to four gates with signed and repeated uses of three letters on five inputs. The reachable gaps are $1,2,1,1$ and $T=222$. The 40 terminal terms and the composed product pass on all 1,024 pairs, including the 247 accepting by rejecting pairs. A 708-term product gives exact count recovery on 16 inputs after truncation to 16 fractional bits. On all 19,683 three-letter descriptions with three inputs and no zero columns, the nonconstant Walsh coefficients match the formula. There are 35 different scalar functions and the largest class contains 1,296 lists. [Lean](Costs.lean) checks the oriented letter inequality, the two orientations, wire cancellation, truncation error and the shift identity. Circuit counting, width, composition and probability estimates are by hand.
