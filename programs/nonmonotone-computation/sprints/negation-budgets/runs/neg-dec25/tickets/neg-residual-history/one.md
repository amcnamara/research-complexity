# A single output detects the price of the rank

Use the positive histories $`F_j`$ of [the width construction](rank.md#recursion-and-chains), with its parameters $`m,u,B,J`$. Write $`t_j=|F_j|`$ for the number of ones. Each cut $`[t_j\ge i]`$ is the corresponding positive output bit, with constants at the two ends. All statements below are for deterministic exact computation on the **whole** Boolean cube with unrestricted sharing.

## What the cost of cuts means for NOT gates

For a circuit with $b$ NOT gates, write their input bits in topological order, with the first most significant, giving an integer $`R`$ in $`[0,2^b-1]`$. It is increasing on raw inputs by the first differing bit. If any output falls on a comparable pair, $`R`$ rises strictly, since fixing the word leaves a positive circuit. Every cut of $`R`$ has a positive circuit no larger than the original. Use the [frozen sweep](history.md#the-loss-from-changing-observations) with the desired threshold word, ending in constant one in case of equality. Each removed NOT pays for at most one binary gate. This works for unattained words as well.

Consequently every circuit producing all the complements of $`F_j`$ within $B$ gates needs $`j+1`$ NOTs. Its transcript is a rank as in [width doubling](rank.md#width-doubling-for-every-cheap-rank), so $`2^b-1\ge 2^j`$. Bisection for the exact prefix length uses $`j+1`$ NOTs and polynomial size, after which each desired answer is an OR of the appropriate length flags.

With unrestricted size the joint requirement is only $`\lceil\log_2(j+2)\rceil`$. Indeed, the longest-chain rank of width $`j+1`$ is necessary by counting changes. All its cuts are increasing and hence have finite positive DNFs. Clip each complement to each rank as in [the sufficient condition](rank.md#the-measure-and-a-sufficient-condition). The resulting bits are increasing and have finite positive DNFs as well. Bisection gives the claim. This is the special case of [Markov's inversion theorem](https://doi.org/10.1145/320941.320945) for this family.

## The one-output test

For $`1\le j\le J`$ put $`f_j=[t_j\ \mathrm{even}]`$. The following three features hold together.

1. The maximum number of falls on any increasing chain is one.
2. Every increasing restriction of $`f_j`$ by constants and projections is computable by a single positive output of the history or a constant, with the same substitutions. More generally allow arbitrary increasing input maps computed by positive circuits, charging their gates as well.
3. A polynomial-size circuit uses $j$ NOTs. **Any** circuit with fewer, even after arbitrary redesign on the same inputs, has size strictly greater than $`B=m^{u/200}`$.

First, any two comparable inputs yielding odd prefix lengths yield the *same* length. At depth one the only odd possibility is one. At a parent with children of even length, an odd length is possible only during an exposure, and arises from an odd child length, shifted by zero or by the even length of the first half. Comparable points cannot expose different children by the certificate argument. They project to comparable child inputs, proving the assertion inductively. Monotonicity of $`t_j`$ now puts all zeros of $`f_j`$ on a chain into a single interval, with ones outside. All prefix lengths occur and both corners give one, proving the first feature. Without a size cap a single NOT suffices. For instance use the negated upward closure of the zero set OR the upward closure of the ones above some zero. The interval property verifies the formula.

For the second feature, let $g$ be an increasing map from a Boolean cube into the raw inputs. If $`f_j\circ g`$ is increasing and starts at one, it is constant. Otherwise $`t_j(g(0))=v`$ is odd. All zeros in the image have length $v$ since they are above $`g(0)`$. Thus

```math
f_j\circ g=[t_j\circ g\ge v+1].
```

Likewise if the composite is decreasing and ends at zero, it is $`[t_j\circ g\lt t_j(g(1))]`$, so its complement has a positive implementation. This also covers increasing substitutions into the complement. A prescription only on incomparable test points need not have such an endpoint.

For the third feature, any increasing integer record whose cuts have cost at most $B$ and which rises on every fall of $`f_j`$ has span at least $`2^{j-1}`$. At depth one this follows from a single fall. In both embeddings around $`e(X)`$ from [the width proof](rank.md#width-doubling-for-every-cheap-rank), the parent function is exactly $`f_j`$ on the child cube, because the upper embedding shifts by the even number $`2^j`$. The restrictions of the record still meet the same hypotheses. The lower embedding forces at least $`2^{j-1}`$ units below the section for every permutation. The upper embedding forces that many above the section for every specified Hall negative. After normalization, a span below $`2^j`$ gives a forbidden Hall separator at cut $`2^{j-1}`$ on the section. This proves the induction.

Apply this to the NOT word of any proposed implementation with at most $B$ gates. We obtain $`2^b-1\ge 2^{j-1}`$, hence $`b\ge j`$. To attain the bound, determine $`v=\lceil t_j/2\rceil`$ by bisection on its $`2^{j-1}+1`$ possible values. The positive comparisons for $`v\ge i`$ use $`t_j\ge 2i-1`$. In a leaf of value $v$ report $`[t_j\ge 2v]`$, interpreting zero as the constant one threshold. The selected bit is exactly $`f_j`$. All flags, cuts and the final OR are polynomial size and the shared bisection costs just $j$ NOTs.

## Prescribed counts and the limit of the implication

On the first scale take $`n=L^{32}`$, $`p=\lfloor\log_2 L\rfloor`$ as in [the stage test](history.md#model-and-necessary-answers). For any integer choice $`1\le j\le J`$, in particular $`j=p`$ or $`j=2p`$ eventually, the construction uses $`\mathrm{poly}(L)=N^{o(1)}`$ gates and fewer than $N$ inputs. To insist on exactly $N$ essential inputs, discard irrelevant coordinates by fixing them to zero. Replace one essential variable by the OR of itself and enough new inputs to reach $N$. Each new variable is essential by zeroing the others in that OR at a witness. All old witnesses lift by setting the new variables to zero. These increasing substitutions preserve both the fall bound and the projection property, and the old function is recovered by restriction, ignoring its irrelevant inputs. The added gate cost is at most $N$, giving size at most $`N^2`$ at every sufficiently large length. The lower bound after deleting one NOT exceeds any fixed polynomial in $N$, since $`\log_2 B=\Theta(L^{3/2}\log L)`$.

For comparison on the second scale $`n=N`$, one may retune **only this example** to fit almost $N$ rank thresholds within $N$ essential variables, up to logarithmic factors. Take $`m=L^{16}`$, $`u=L`$ and any
```math
1\le j\le \left\lfloor\log_2\!\left(\frac{N}{4m^2}\right)\right\rfloor
=\log_2 N-32\log_2\log_2 N+O(1).
```
The same proof applies since $`\log_2 B=(16/200)L\log_2 L`$. The raw bit count is bounded by $`2^j(2m^2+2m+1)\le N`$. The history costs $`O(2^j\mathrm{poly}(m)+j2^j)`$ gates, and the selection tree with depth flags costs $`O(j2^j)`$. After the same essential padding the total is $`N(\log N)^{O(1)}`$, below the fixed quadratic allowance. Thus the separation at cost $j$ versus $`j-1`$ and the cheap increasing-substitution property hold throughout this range. The upper end still loses order $`\log\log N`$ from the general inversion budget.

This is a **nonmonotone** single-output example. It gives an exact failure of reducing the NOT budget by one with polynomial size for these low-decrease functions. It also rules out explaining this example by extracting a hard total increasing function through cheap positive input substitutions alone. It leaves the increasing-output hierarchy open. The large lower bound here uses the reviewed Hall theorem through the section argument, without relying on the stage theorem.
