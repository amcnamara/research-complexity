# Reducing the disagreement set at either saving

This is an upper implication for the [reviewed pair and residual](transfer.md). It permits a further restriction of the required raw residual, at a price depending on the **sum** of chosen ambiguity bounds. In particular one common signed circuit achieves the stronger saving on a restricted promise including the switch examples below. No direction matrix or membership in that promise is supplied.

## Which inputs remain

Keep the [physical model and data](laws.md). Use $`Z_{\rm pair}=\{(F_-,F_+)=(0,1)\}`$ for the reviewed disagreement set, distinct from the affine system used to make the data. Fix any set $\mathcal J$ of exact data weights and integers $`0\le a_j\le v`$ for $`j\in\mathcal J`$. At $`|B|=j`$ use the [final lists](triples.md) computed from all triples simultaneously. Call this word covered if any of the following holds.

1. The projection is empty.
2. Some final omitted list is empty.
3. All final omitted lists are nonempty with at most $a_j$ ambiguous ones.

Outside the selected weights declare no coverage. This definition is internal to the circuit. The only inputs now required of the residual $G$ are the two full closures on **uncovered** words of $`Z_{\rm pair}`$. There is no condition on its other values.

Let $`Q_0=\sum_{j\in\mathcal J}(a_j+4)`$. For $`Q_0=O(P)`$ one can refine both reviewed bits at size $`O(P^5)`$ using just one shared selector with at most

```math
 k_1=\lceil\log_2(m+Q_0)\rceil,\qquad
 m=1+\lfloor P/\lfloor c\ell\rfloor\rfloor
```

NOTs. They give an exact full decision upon supplying $G$ on the remaining set. More precisely for $`k\le\lceil\ell\rceil`$ residual NOTs and $u$ binary gates put $`h=\max(k,k_1)`$, $`d=\lceil\log_2(h+1)\rceil`$. The joint full decision, including the selector and residual computation, takes at most

```math
 h+3\ \text{NOTs},\qquad (2d+3)u+O(P^5)\ \text{physical gates}.
 \qquad (1)
```

## One monotone score

In the computation at data weight $j$, pad all vertices outside the omitted set by a dummy singleton list. Let $N_j$ require a nonempty projection and nonempty final lists. Write $W_j$ for total padded final list size. At matching data weight with $`N_j=1`$, this is $v$ plus the number of ambiguous lists, since each omitted list has size at most two. Use **only** positive gates in building these quantities, with both signs of $B$ supplied by omitted-bit thresholds on the matched slice.

Take a list of bits consisting of the $`m-1`$ positive unary thresholds of the original raw weight quotient $R$ and, per selected $j$, the two bits $`[|B|\ge j],[|B|\ge j+1]`$ and the $`a_j+2`$ bits

```math
 [|B|\ge j+1]\lor
 \left([|B|\ge j]\land N_j\land [W_j\ge v+i]\right),
 \qquad 0\le i\le a_j+1 .
```

Every bit is monotone and has the specified meaning whenever used. Let $Y$ be their sum, counting even repetitions. The positive unary table for $Y$ costs quadratic size in the list length. A selector supplies the exact indicators of $Y$ by the binary search in [the baseline calculation](laws.md#implementation-and-scope). With these indicators one has **both signs of every listed bit**. Indeed at $`Y=t`$ a bit is zero exactly when the sum of the other bits reaches $t$. Use one omitted-bit count table per entry and OR the appropriate cuts gated by the supplied indicators. All these signs use positive gates after selection, including for constants and repeated wires.

In particular recover the exact rank indicators for $R$ and the original pair. The two data tests identify the active slice. There the $`i=0`$ bit is $N_j$ and $`i=a_j+1`$ detects overflow when $N_j$ holds. These bits in both signs tell whether coverage holds. If nonempty and covered, consecutive bits give the exact $`W_j=v+i`$, including the case $`a_j=0`$. Use omitted-port counts on the padded final lists within this slice at the chosen $W_j$ to obtain both signs of every final port. The selected data signs and these list signs give both outputs of the affine consistency test. Their correctness on the full closures follows from survival of positive witnesses and the sum of covering equations. Empty cases reject directly. Results computed on mismatched slices or at overflow are never used as decisions.

Thus there are positive gates after selection for the three mutually exclusive cases $A,D,E$, meaning covered acceptance, covered rejection and uncovered. Output

```math
 F'_- = F_-\lor(F_+\land A),\qquad
 F'_+ = F_+\land (A\lor E).
```

On a promised word the first bit cannot accept a negative and the second cannot reject a positive. Their remaining disagreement on that promise is exactly $`Z_{\rm pair}\cap E`$. Hence $`F'_-\lor(F'_+\land G)`$ is correct. All membership and coverage flags were computed internally.

The list length is $`m-1+Q_0`$. The triple computations at $`O(P)`$ selected slices cost $`O(P^5)`$ in total. The omitted-port tables on their padded lists cost at most $`O(P^4)`$ in total. All other rank and sign tables fit that allowance. The original pair's positive network costs $`O(P^{7/2})`$.

For (1) apply the [reviewed scan and layer accounting](../l3-review-residual/review.md#a-forward-scan-and-a-count-by-layer) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1`. This is a substitution into the proof, beyond the review's stated raw quotient. Replace $R$ there by $Y$. The truncations concern the residual word alone. The interval comparisons use the added integer only as positive unary cuts, the settling inequality uses a common additive value at the input, and final routing determines that value by subtraction. The only size condition needed here is $`0\le Y\lt 2^h=O(P)`$. Thus the same permanent and temporary layers cost at most $`(2d+3)u`$, the same lookup and flag tables cost $`O(P^2)`$, and the new positive network is paid once. The last two gates combine the decisions.

## Scaling and a limitation of this extension

Take $`A_0=\sqrt\ell`$ or $`A_0=\ell`$. If $`Q_0=O(P/A_0)`$ and the reduced residual uses $`k\le\ell-\log_2 A_0+O(1)`$ and $`u=o(P^8/L)`$, (1) gives that same NOT scale at the literal eighth power on the full promise. At a saturated input budget this argument gives degree $`8+\epsilon`$ for each fixed positive $\epsilon$. With no residual supplied, either refined bit gives the same saving on the corresponding restricted promise, at degree five in big-O notation. The construction is nonuniform at every sufficiently large order, and a bound on a subsequence only transfers there.

On the installed template at fixed wiring the data weight is unchanged by all switch openings, all parameter bits and all common address translations. Indeed the nontuple rows have the same sizes, translations preserve which incidences differ, each nonomitted tuple has the same list size, and the unary contribution summed over its ports depends only on that size and the neighbor count. Omitted vertices contribute just the fixed offsets. This covers any number of layouts with the selected weights and the prescribed bound on remaining ambiguity. One may even spend $`\Theta(P/\ell)`$ ambiguity units at a single weight. A uniform guarantee for the entire disagreement set is **not** obtained. An arbitrary assignment may have a different data weight or leave many ambiguous projection coordinates at every selected weight. Neither the number of possible signatures nor success on each layout with its own selector bounds this joint price.
