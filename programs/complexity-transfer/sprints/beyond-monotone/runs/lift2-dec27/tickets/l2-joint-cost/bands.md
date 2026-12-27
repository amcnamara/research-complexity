# One global weight for many local computations

**REVERSE · reuse · unconditional construction.** Use the [joint minimum and gate model](rank.md) on $P$ raw bits. Suppose we want a conjunction of $N$ increasing predicates $`f_i`$ on supports $`S_i`$ of sizes $`h_i\le h`$. Suppose each has an ordinary Boolean circuit of size at most $`O((h_i+1)^3)`$, allowing NOTs. The supports can be arbitrary. Color them in $b$ classes so supports in a class are disjoint. Colors here are a fixed scheduling choice and no color is supplied as input. We can also use a different polynomial local size bound by changing the cubic below.

Fix an integer $`1\le w\le P`$. Use the single rank $`r=\lfloor |x|/w\rfloor`$ with $`m=1+\lfloor P/w\rfloor`$ possible values. Define

```math
M(h,w)=\sum_{j=0}^{\min(w,h)}\binom hj,\qquad S(n)=n\log^2(2+n).
```

One joint monotone DAG giving all cuts and decisions for this conjunction has cost

```math
O\left(
S(P)+N(h+w+1)(h+1)^3 M(h,w)
+\sum_{c=1}^b S(P+wN_c)+bm
\right), \qquad (1)
```

where $`N_c`$ is the number of supports of color $c$. The only negations needed to return the final Boolean answer are the $`\lceil\log m\rceil`$ in [(4) of the conversion](rank.md#select-one-decision), within $6(m-1)$ additional gates. All physical computations below use binary gates.

## The shift by a whole interval

For one local support of size $`h_i`$, let $`t_i=|x_{S_i}|`$. Compute **all unary bits** of the integer

```math
z_i=t_i+w f_i(x_{S_i}).
```

Indeed, for $`1\le j\le h_i+w`$ the cut $`[z_i\ge j]`$ is zero below local weight $j-w$, equals $`f_i`$ at weights $j-w$ through $j-1$, and is one above. This is the clipped interval construction of [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) with [shared restrictions](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). We include the argument for the gate count, including windows extending past either endpoint.

For a fixed cut start with lower endpoint $j-w$ and upper endpoint $j-1$. At a set $R$ of cleared bits use those zeros throughout, count only live ones and lower the upper endpoint by $`|R|`$. At depth $w$ return simply the threshold at the lower endpoint. At earlier depths evaluate the ordinary circuit in both polarities by De Morgan duality with the dead bits and their signs set to constants. For each live position use its positive input unchanged and replace its negative literal by **the recursive answer clearing that position**. AND the result with the lower threshold, first ORing in the threshold one above the current upper endpoint. Thresholds outside the attainable range are constants.

Inside the interval on a true input, each true negative literal clears an absent bit. The lower endpoint is met and the answer is still true, either by recursion or by the shortened upper guard. On a false input each false negative literal clears a present bit. The predicate stays false by monotonicity and the new weight is at most the shortened upper endpoint. It is either below the lower endpoint or the recursion rejects it. The two-sign circuit is monotone in the supplied signs, so both conclusions survive substitution. This also proves the step adjacent to depth $w$. Outside the interval the guards already give the clipped answer.

For a given $j$ only the cleared set matters. Share all calls with that set. There are at most $`M(h_i,w)`$ nodes, each with $`O((h_i+1)^3)`$ binary gates including a quadratic threshold table. The unary cost in (1) follows after summing over $j$ and the local functions. No NOT is used for the signs.

## Share the output between all ranks

Within a class $c$ sort one list consisting of every unary vector just built in that class together with each input bit unused in the class once. The number of ones is exactly

```math
Z_c=|x|+w\sum_{i\in c} f_i(x_{S_i}).
```

The length is $`P+wN_c`$. For rank $r$ take the output wire at threshold $`rw+wN_c`$. If all local predicates pass, this threshold is met. If any fails then, on this rank,

```math
Z_c\le rw+w-1+w(N_c-1)=rw+wN_c-1 .
```

Thus a **single sort** supplies every decision for that class. AND the selected threshold wires class by class at each rank and use a separate sort of the inputs for all rank cuts. Off-rank errors are harmless. In particular a wire far inside a local computation can serve every rank. No separate cost is assigned to it for each tested restriction or output.

For completeness [Batcher's odd-even merging network, Figure 4 and sorting by merging](https://www.cs.kent.edu/~batcher/sort.pdf#page=3) gives $O(S(n))$ binary gates for all thresholds of $n$ bits. Pad with zeros to a power of two. Merge equal descending lists recursively on their odd and even subsequences. The number of ones in the merged odd list exceeds that in the merged even list by zero, one or two. Interleaving starting with odd is thus sorted except possibly one inversion between an even position and the next odd one. Compare all such pairs by OR and AND. Merging takes $`O(n\log(2+n))`$ gates, and recursive sorting satisfies the claimed bound. This proves (1).

## Other overlaps and outer circuits

For arbitrary overlaps one can take a separate color per support. Then the corrected individual sum is $`|x|+wf_i`$. Feed its cut at $rw+w$ into any monotone **outer circuit** of size $B$ on these bits and the original inputs. Replicate the outer circuit per rank at extra cost at most $mB$. Signals computed solely from original inputs by monotone gates can instead be shared across all ranks. This also implements OR over many disjoint conjunctions with separate class lists, retaining their common rank.

For example choose $N$ arbitrary faces of the port cube, each with at most $h$ free bits. Their fixed words can disagree. Accept **all** upward extensions of all promised positives on those faces, against **all** negatives. Use the standard [binary span extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget) $T$ with one column per input. On a face require its fixed ones by an AND, independently of the rank, and conjoin $T$ with the fixed coordinates set as in the face. For the latter circuit, quotient by the span of its fixed ones and retain the span of the free columns and target. This fixed configuration has dimension at most $h+1$ and an ordinary cubic circuit by the cited bound. OR the tests over all faces. Raising a face-positive preserves its test. Acceptance forces $T$ at a subword of the current word, impossible on the negative closure. In the dual direction accept all positives against all downward extensions of the face-negatives by ANDing, per face, the OR of a violated fixed zero and its restricted $T$. On a positive passing no violated zero the substituted word is a superword, and below a face-negative this face rejects. The two directions are separate promises. Both use a single network even for intersecting faces with incompatible fixed words.

## Costs at growing width

At the cap $`P^8`$, take for example $`h\le C\log P`$ with any fixed $C$. Choose $`w=\lfloor c\log P\rfloor`$ for a sufficiently small fixed $`c\gt0`$. For any specified $`\eta\gt0`$ one can have $`M(h,w)\le P^\eta`$ eventually. Indeed enlarge $h$ to $`\lceil C\log P\rceil`$ with $`C\ge1`$, take $`c\lt C/2`$, and use $`M(h,w)\le(eh/w)^w`$ from the binomial expansion at $w/h$. The coefficient $`c\log(eC/c)`$ tends to zero. The face construction therefore fits **even for $`N\le P^6`$ arbitrary faces**, in $`O(P^{7+o(1)})`$ gates by taking $`\eta\lt1`$. It uses $`O(P/\log P)`$ ranks.

More generally let $`\ell=\log P`$ and let $h$ grow with $`\log(2+h)=o(\ell)`$. At

```math
w=\left\lfloor \frac{c\ell}{1+\log(2+h)}\right\rfloor
```

we have $`M(h,w)\le(h+1)^w\le P^c`$ by encoding each set as a padded list. Consequently any $`N\le P^d`$ faces for fixed $`d\ge0`$ fit at every fixed $`a\gt1+d`$ with sufficiently small $c$ and all large orders. With $`\log(2+h)=o(\ell^{1-\beta})`$ and fixed $`0\le\beta\lt1`$ the rank count is $`o(P/\ell^\beta)`$. For $`h=O(\ell^B)`$ with fixed $B$ this works simultaneously for every such $`\beta`$.

When $`N=P^{1+o(1)}`$ and the number of disjoint classes is $`P^{o(1)}`$, (1) itself costs at most $`P^{1+c+o(1)}`$. Thus for conjunctions the same conclusion holds at any fixed $`a\gt1`$, choosing $`0\lt c\lt a-1`$. In the case $`h\le C\ell`$ use the sharper width $`c\ell`$ above with $`\eta\lt a-1`$ in place of $c$ in the cost. The selector overhead fits in the slack. No exponent changes with $P$, and the conclusions hold at every sufficiently large order.
