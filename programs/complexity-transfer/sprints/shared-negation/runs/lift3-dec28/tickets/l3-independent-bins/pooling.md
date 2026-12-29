# A sharp change in the cost of pooling vetoes

**GUARD · reuse · candidate.** This resolves the [pooling test](../../reports/2026-12-29-023129-hour-three.md) at `ca1eda4005d919725d2c0ace29347b03d748963d` on the independent-count laws of [two sequences](crossings.md#statement). With two minimal cells per veto the overlap requirement is prohibitive, even for candidates with unrestricted access to signed computations inside their selected cells. **Three suffice for the endpoint margin.** There is also a sharp bound as all pool parameters grow.

Use the [same fixed comparison](dimensions.md#fixed-experiment), all three lower inputs, the two full closures and physical pricing. Use equal sequence lengths $`m=n=h=\Theta_a(P/\ell)`$ by keeping equal numbers of pieces. Use the independent control variant or its fixed-witness version. The law is fixed before **any** of the candidates is chosen. In this placement the negative law is the exact half mixture, so there is no correction cost per candidate.

## The tradeoff

Consider at most $`N\le P^2`$ positive pairs $`B_t\le A_t`$, of price at most $`P^a`$ each for fixed $`a\ge8`$. Write $`D_t=A_t-B_t`$. The positive event of interest is

```math
   \exists t\ D_t=1,\qquad G=\sum_t B_t\lt r. \qquad (10)
```

Let $\alpha$ be its probability with $`r\ge1`$ integral. Assume $`\sum_t \nu D_t\le \alpha/8`$, as in [pooling while paying actual vetoes](../l3-weak-guards/computed.md#pool-placements-while-paying-the-actual-vetoes) at `316488dc01033a6cb3dc5b011f2754de21bc34ff`. Thus signed continuations can make mistakes. A bound just on the errors of the final OR would be a different assumption.

On every realized positive interior grid $`[h]^2`$ the zero set of each veto is increasing in the two indices. Suppose it has at most $s$ minimal elements in the product order, $`1\le s\le h`$. Equivalently this whole zero set is a union of at most $s$ products of sets of indices. The upper-right quadrants of the minimal zeros give one direction. Two minimal zeros cannot share a product contained in that zero set, by taking the earlier cross-cell. The products can depend arbitrarily on the actual grid. **Covering hits alone would be insufficient for this hypothesis.** For example any candidate hitting just one cell would then count as one, even if its veto permitted both sides of that cell.

The largest possible $\alpha$ under these conditions, up to constants independent of $N,s,r$ and the saving, is

```math
 \begin{aligned}
 \alpha_{\max}&=\Theta\big(H/h^2\big),\\[0pt]
 H&=\begin{cases} \min\{h^2,N,r\} & s=1,2,\\[0pt]
      \min\{h^2,Ns,rh,h\sqrt{rs}\} & 3\le s\le h . \end{cases} \qquad (11)
 \end{aligned}
```

Take $`N\ge1`$. The constructive side has zero error on every negative and the **entire list** uses $`O_a(P^5)`$ positive gates, including gates to combine any sublist by OR. There are no free bits reporting the cell. The [earlier pooling argument](../l3-weak-guards/computed.md#pool-placements-while-paying-the-actual-vetoes) samples each candidate with probability $`1/(2r)`$. A designated hit in (10) survives with probability at least $`1/(4r)`$ and negative error is at most $`\alpha/(16r)`$. Fix a list with $`\Phi\ge\alpha/(8r)`$. This use needs a joint price bound, supplied by our examples. The obstruction itself allows more expensive individual tests and does not need an efficient aggregation hypothesis.

At $`s\le2`$, $`r/\alpha=\Omega_a(h^2)`$ for nonzero coverage. This excludes even the starting scale of this pooling guarantee. At $`s=3`$, $`N=h`$, $`r=1`$, one obtains $`r/\alpha=h`$ and can directly OR all candidates. Both margins sought in the assignment are attained on these laws. For growing parameters, (11) compares the best guaranteed ratio $`\alpha/r`$ with $`g/P`$ by requiring $`H=\Omega_a(rgh^2/P)`$, including every $`1\le g\le\ell`$. The difference between two and three concerns a scalable change in **where** the candidate can suppress its veto.

## Upper bound

For each grid call a cell selected if $`G\lt r`$ there and some candidate hits with both preceding vetoes on for that candidate. Let $S$ be the set of such cells. The [two fresh substitutions](crossings.md#why-both-drops-are-necessary) applied before discarding negative errors give

```math
  \frac34\alpha
    \le \frac{\mathbb E |S|}{h^2}+2N P^{-8}. \qquad (12)
```

Indeed every hit outside the simultaneous changes of its own veto has mass at most $`2\nu D_t+2P^{-8}`$ for that candidate. Sum over candidates. This is where the hypothesis on individual negative errors enters. Even at the smallest positive parameter values the additive error is $`o(1/h^2)`$.

Give each selected cell one witnessing owner. Its cell is a minimal zero of the owner's veto. There are at most $`Ns`$ cells. Every strictly earlier comparable cell vetoes that owner. In each row look at the first selected cell. The later selected cells there have distinct owners, each vetoed at the first cell. This gives at most $r$ selected cells per row.

If $`s=1`$, every chosen zero is the first zero in lexicographic order by row. With $`s=2`$ every chosen zero is either the first by row or the first by column. Indeed the only two minimal zeros, if present, are oppositely ordered. In either lexicographic list of chosen first zeros the owners are distinct and the earliest chosen point vetoes every later owner. Thus $`|S|\le sr`$ in these two cases.

For larger $s$ a second bound matters. For any $`x\in S`$ there are at most $`s(r-1)`$ strictly later comparable cells in $S$, since each such owner contributes to $G(x)$ and has at most $s$ cells. Tile the grid by squares of side $`d=\lceil\sqrt{rs}\rceil`$, shortening the final rows and columns. If $`d\ge h`$ the area bound suffices. Otherwise group the squares by the difference of their row and column indices. Along each such diagonal, take any selected cell in the first occupied square. Every cell of every subsequent square is later on **both** axes. Thus at most $`d^2+s(r-1)`$ selected cells occur on that diagonal of squares. There are $`O(h/d)`$ diagonals. This proves $`|S|=O(h\sqrt{rs})`$ and completes the upper bound.

The reasoning extends to nonuniform candidate complexity. For example, when all but a sublist have at most two minimal zeros, those simple owners account for at most $`2r`$ selected cells. Use the remaining candidates' own number and complexity for the rest. This prevents an arbitrary bank of separate upper thresholds from replacing the needed joint changes.

## Constructions and the third minimal cell

Use [the equalized score](crossings.md#diagonal-escape-on-exactly-these-laws) **separately** on each sequence with common step $`D_*\ge w`$. At target $`(x,y)`$ write $`L_1,L_2`$ for the two lower cuts at the two target scores, and $`O_1,O_2`$ for the respective overflows by at least $w$. On the grid these are $`i\le x,j\le y`$ and $`i\lt x,j\lt y`$. Put

```math
    B_{xy}=M_{xy}\land (O_1\lor O_2),\qquad
    A_{xy}=B_{xy}\lor(L_1\land L_2\land\widehat F_{xy}). \qquad (13)
```

Include any left-control ambiguity as an additional overflow. All the masks $`M_{xy}`$ below equal one whenever both lower cuts hold. Therefore every hit on the full cube is in **both** correct bins. Use both copies of the local clipping, taking the outside count within the corresponding sequence, and the pins and control test of the diagonal construction. This computes all needed predicates at this target for $`O_a(P^3)`$ gates. It accepts the target on every grid. Every hit on any word supplies a successful installation below it. Every candidate has just one hit cell on a grid.

1. With $`M_{xy}=1`$ the zero set is a single quadrant. Take any $`\min(h^2,N,r)`$ distinct targets. At each, fewer than $r$ vetoes fire. This suffices up to constants for both small values of $s$.
2. With $`M_{xy}=L_1`$ the veto is the strict initial segment in row order. With $`M_{xy}=L_2`$ it is the strict initial segment in column order. Each has at most two minimal zeros. For $`2r\le\min(h,N)`$ take all $`2r`$ cells with $`x+y=2r+1`$. Use row order on the first $r$ by row and column order on the rest. At each target only members of its own half can veto and fewer than $r$ do. This gives the full $`2r`$ in the zero-error counting argument.
3. With $`M_{xy}=L_1\land L_2`$ the veto fires precisely at

```math
          i\le x,\quad j\le y,\quad (i,j)\ne(x,y). \qquad (14)
```

The zero set consists of the target quadrant and the two strips $`i\gt x`$ or $`j\gt y`$. Its at most three minimal zeros suffice to keep every incomparable target free of veto. All $h$ cells of $`x+y=h+1`$ can now coexist without a single veto firing on any target. The ANDs in (13) are physical gates. This is the change from an unconditional OR of overflows.

### Growing numbers of levels and candidates

For $`s\ge3`$ let $`b=s-2`$, and set

```math
 T=\max\{1,\lfloor \min(h,r,\sqrt{rs})/8\rfloor\}.
```

Use the $T$ diagonals $`x+y=h+1,\ldots,h+T`$. On each diagonal group consecutive targets in increasing row order into runs of length $b$ with a possible shorter last run. Use **one candidate per run**, ORing both halves of (13) with mask $`L_1\land L_2`$ over that run. At a hit of any constituent pair all others in its run are free of veto by (14). A hit of the combined pair requires a constituent hit, even off the grid. Negative soundness is preserved. The permitted region on the grid has at most the run length plus two minimal zeros. For rows before the run the first allowed column is one beyond its highest target column. On each run row it is its target column, and after the run every column is allowed. Ignore boundaries that lie outside the grid.

At a target $`(i,j)`$, only a diagonal later in the displayed list can veto. At distance $d$ its vetoing targets lie in the interval $`i\le x\le i+d`$ by (14). These touch at most $`2+d/b`$ runs. If $`T=1`$ there is no veto. Otherwise the sum is at most $`2T+T^2/(2b)\lt r`$, since $`b\ge s/3`$. Each diagonal has $`\Theta(h)`$ targets. There are $`O(hT/s)`$ runs. Keep the largest $N$ or all if fewer. The surviving coverage is at least a constant times $`\min(Ns,hT)`$ cells by averaging. Deleting candidates only helps the veto count. This proves the lower side of (11). Creating all at most $`h^2`$ constituent pairs separately is within the joint gate price.

## Jointly pricing a general selection of cells

There is a positive use of the same clipping outside the two sequences. Take three increasing integer scores for the large systems, for example their raw counts or the three separate [pruned dimension sums](dimensions.md#a-score-computed-from-surviving-spaces), each of range $`O(P)`$. Add the fourth coordinate $`\lfloor |z|/w\rfloor`$ for the small permissions. For any antichain of these four-dimensional cells, **one pair** tests (1) of the [fixed experiment](dimensions.md#fixed-experiment) on their union. With the exact versions every successful placement word in those cells hits. With pruning, require success after the chosen pruning. Hits are sound against every negative. No cell labels enter the circuit.

For each selected vector $c$ compute a lower guard $`L_c`$ requiring all four scores to be at least their prescribed values. The veto is the OR over $c$ of $`L_c`$ AND at least one coordinate strictly higher. A lower guard with no veto identifies the exact cell. Conversely, at a selected cell all other lower guards are false. This is the antichain property. Use the lower guards to form unary equality flags for each coordinate value, by OR over the matching cells. The flags need only be exact on the selected union.

To price this sharing, dropping the fourth coordinate is injective on an antichain, so $`O(P^3)`$ cells suffice and construction of all guards and flags costs $`O(P^3)`$. Compute all unary cuts and omitted-count tables for each large system, charging $`O(P^3)`$ gates in total. For a raw count $k$, the negative literal of a counted bit is the cut at $k$ omitting that bit. For a rank sum use (3) of the [dimension argument](dimensions.md#a-score-computed-from-surviving-spaces) with unit width and the corresponding separate score. OR the answers gated by the flags over the possible coordinate values. This costs at most $`O(P^2)`$ additional gates for the large-system signs. Use **one** signed elimination per system on the supplied rails. Make the small-system cuts for every bin by direct repetition at cost $`O(P^4)`$, select by the fourth flag, require the fixed pins and evaluate the formula. Put this success AND some lower guard into the OR with the veto. This is below $`P^6`$ per test, including all selection and clipping gates. The same argument permits an arbitrary shared signed classifier of cubic price on the decoded signs. With errors count the net excess on the selected cells.

In particular, if a set of cells of total positive success mass $\tau$ has no chain longer than $b$, color each by longest chain length ending there. Each color is an antichain, so one pair has margin at least $`\tau/b`$. This permits a law-selected nonlinear boundary, with no fixed weighting rule. For independent broad raw counts this particular premise can fail. With one large coordinate independent of the other three and of maximum atom $`O(1/P)`$, every single antichain has mass $`O(1/P)`$ by fixing the other three. This holds in the equal-length experiment at least for the independent right count. The diagonal calculation instead uses different coordinates.

## A separate obstruction for short ranges on the independent permissions

On the same law condition on all active positive data and leave the three independent uniform internal prefixes free. Their lengths range over a box with side lengths $`\Theta(P)`$. Say a hit is fragile at distance $d$ if its **own** veto fires at some point obtained by adding at most $d$ positions to each of the three prefixes. The witness, changed axes and candidate can vary from hit to hit. For a bank of any size the mass of points covered by such a hit with $`G\lt r`$ is at most

```math
                          O_a(rd/P). \qquad (15)
```

Partition the box into lines of direction $`(1,1,1)`$. At most $`O(P^2)`$ lines begin at a lower face. On each line take the last covered point. Every covered point at least $d$ steps earlier has a witnessing candidate vetoing there at that last point by monotonicity. There are fewer than $r$ such candidates. For each, at most $d$ of the earlier points can be assigned to it, since $d$ steps after the first assigned point it vetoes forever. The last $d$ positions cost at most $d$ more. Divide by the box volume. The claim is trivial for $`d=0`$.

For $`d=O(1)`$ this rules out any growing gain by pooling if all the useful hits require this sensitivity. It also applies to the single **final** veto irrespective of candidate errors. At $`d=o(\sqrt\ell)`$ it excludes the midpoint margin, and at $`d=o(\ell)`$ the endpoint margin. For example, it covers designs using a different full count at each hit with overflow within $d$ further enabled positions, except for positions too near a face, whose total mass is $`O_a(d/P)`$. The score (9) in [the diagonal test](crossings.md#diagonal-escape-on-exactly-these-laws) ignores these three chains and escapes (15).

[Pooling.lean](Pooling.lean) checks the two-generator dichotomy, the first-zero counting step, the three permitted products, the diagonal interference interval and error absorption. [pooling.py](pooling.py) checks 49,989 small families with overlap budgets, 1,968 constructions and all 980 antichains on three ternary coordinates. The asymptotic estimates, placements and prices are hand arguments.
