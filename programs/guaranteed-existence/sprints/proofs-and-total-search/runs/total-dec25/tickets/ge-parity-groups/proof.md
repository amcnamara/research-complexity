# A linear lower bound for adaptive residual observations

**Decision.** In the [exact endpoint model](../ge-parity-extra/proof.md#exact-setting) at `36e1f09bba4e43c1ffc0ef63d00f2d0d2d7410d5`, set both paid row budgets to zero. For $`t\ge16`$ every correct graph with at most $`\ell`$ additional decoder residuals satisfies

```math
\ell+1 \ \ge\ \frac{\log(4/3)}{\log(8/3)}(t-1).
```

In particular $`2t\le7\ell+8`$. The number of extra residuals must grow linearly even with arbitrarily many vertices. The [previous bound](../ge-parity-extra/proof.md#dependence-on-the-number-of-observations) only required $`t\lt 2^{\ell+1}(\ell+3)`$. We sum over **all answers at one vertex** before applying a signed test. Four row groups now suffice independently of $`\ell`$. A separate finite counting argument then uses the order of the decoder queries.

## Model

Each of $t$ sites has a two-bit target $`b_i`$ and arbitrary two-by-three binary blocks $`B_{ij}`$ for $`j\ne i`$, with $`B_{ii}=0`$. A tag $u$ has a three-bit word at each site. The full residual and validity predicate are

```math
R(u)=b+Bu,\qquad
V_u=[\forall i,\ (u_i\ne0)\Longleftrightarrow (R_i(u)=0)] .
```

Arithmetic inside the residual is binary. The [oddness identity](../ge-parity/proof.md) guarantees existence. No selection rule is assumed.

The finite set of labels has arbitrary fixed observation tags, possibly repeated. At a label with tag $w$, each successor and predecessor is determined by $`R(w)`$ alone and names a label or null. Retain only edges whose two choices agree. The distinguished vertex has no predecessor and is a proper source on every input. At every other proper source and every proper sink the decoder must return **any** valid tag. The decoder gets $`R(w)`$ and then at most $`\ell`$ further full residuals. Each queried tag is selected from the label and the answers so far. The final tag need not have been queried. All choices are deterministic and exact. There is no sign bit, access to neighboring observations, shared input-dependent advice or direct reading of input rows.

The lower bound will even work if the decoder at an endpoint is told the full observations at **both named neighbors** for free, as well as the endpoint sign. These are only made available after the pointer choices, and are not needed by the model.

## First fix an endpoint, without looking at its answers

Use integer imbalance, in-degree minus out-degree. The sum over all labels is zero. The distinguished source contributes $`-1`$, so the sum over the other labels is one on every input. This is where direction matters.

For a fixed nondistinguished label, partition all inputs as follows. First fix the entire residual at its tag $w$. This fixes both choices, including the names of its proposed predecessor and successor. Next fix both named neighbors' residuals. Use $w$ as a dummy tag at nulls, with the corresponding reciprocal check always false. Write $u,v$ for the two named tags. Every nonempty cell is precisely the event of three fixed residuals at $`w,u,v`$. It fixes both reciprocal checks and hence the imbalance. The names matter even if a check fails. This partition is separate for each label.

Let $C$ be the binary affine span of these tags. It contains at most four tags, namely $`w,u,v,w+u+v`$. Every residual in $C$ is fixed on the entire cell by affinity. We claim that on at least one cell of nonzero imbalance **no member of the span is valid**.

To prove the claim, partition off four disjoint groups of four rows each. Use the [parent weight](../ge-parity-extra/proof.md#a-signed-test-for-any-number-of-groups) on these groups. Here are the details that matter. In residual order $00,01,10,11$, use the contrasts

```math
h_0=(-3,1,1,1),\qquad h_c=(1,-1,0,0)\ (c\ne0),\qquad
H_A(a)=\prod_{i\in A}h_{a_i}(R_i(a)).
```

A contrast has mean zero over a uniform pair of bits and is one at every locally permitted value. Sum over assignments of distinct tags to arbitrary subsets of the four groups. For each assignment with $j$ groups left empty, include the product of the assigned factors $`H_A(a)`$ with coefficient $`(-1)^j j!`$. Denote this weight by $D$. It has mean $24$ under the uniform input, since nonempty products are centered by independence between groups.

On a cell with a valid member $`d\in C`$, delete $d$ from the possible assignments. Indeed, any incomplete assignment avoiding $d$ has $`j\ge1`$ ways to add $d$ in an empty group. Each insertion multiplies the product by one, and their coefficients sum to the negative of the original coefficient. This leaves full injections of four tags avoiding $d$. At least one assigned tag is outside $C$.

For such a tag, a binary affine function of at most three bits of the tag separates it from $C$, as proved in the next section. In its assigned group some row avoids all three sites. Translating just that row by the separating function times an arbitrary pair of bits preserves the cell and varies the outside tag's residual uniformly in that row. All other factors are fixed. Thus the conditional mean of $D$ on the cell is zero.

If every nonzero cell had a valid member, every nondistinguished label's imbalance would have zero weighted mean. Summing would contradict the mean $24$ against the unit identity. This proves the claim, for either sign of imbalance. From now on keep this label and this cell fixed. Every completion has the same endpoint and must be decoded correctly.

## How many rows remain free

After fixing $`h+1`$ full residuals including the first one, let $U$ be the affine span of their tags. Its size is at most $`2^h`$. Every member's residual is fixed. For any $`a\notin U`$ there exists an affine function taking value one at $a$ and zero at all observed tags, depending on at most $`h+1`$ bits of its argument.

For completeness, translate the first observation to zero. Extend a basis of the resulting observed span by the translated $a$ and choose a linear functional zero on that span and one at the added vector. Equivalently its linear part $F$ must satisfy $`F(a+z)=1`$ for every observed tag $z$. The all-ones vector belongs to the column span of this system of $`h+1`$ equations. Express it in basis columns, using at most $`h+1`$ bits. Choose the constant term to vanish at the first observation.

For every row $i$ outside the sites of those bits, one can add this affine function times any two-bit value to the residual map at $i$. This is a translation of the target and off-diagonal blocks in row $i$, and it respects the zero diagonal. It fixes all observed residuals and changes $`R_i(a)`$ arbitrarily. Translations on distinct rows can be made independently. They are bijections of the finite set of completions of the transcript.

It follows that under the uniform measure on these completions at least $`t-h-1`$ rows of $`R(a)`$ are independent uniform two-bit pairs. In each such row the validity condition accepts one value for a nonzero tag word and three for a zero word. Consequently, for any $`0\le k\le t-h-1`$,

```math
\Pr[V_a=1\mid\text{fixed transcript}]\le(3/4)^k .
```

This is a statement about each fixed outside tag. Independence between different tags is neither asserted nor needed.

## An adaptive decoder cannot escape in few observations

Put $`k=\max(0,t-\ell-2)`$. We prove the stronger integer statement

```math
4^k\le 2^{\ell+1}3^k .
```

Assume the reverse strict inequality. It implies $`k\ge 2`$ and $`t\ge\ell+4`$. Pad short decoder branches with repetitions of the first tag. Start on the cell found above with three observed tags and $`h=2`$. Maintain a nonempty cell of real inputs on which all answers so far are fixed and every tag in their affine span is invalid. The initial three tags count even if the decoder has not been told the neighbor observations.

Just before a query we have $`h\le\ell+1`$. The next queried tag $z$ is fixed on the current cell by determinism and the order of observations. After adjoining $z$, the new span is the union of $U$ and its translate $`z+w+U`$, where $w$ is the first tag. At most $`2^h`$ tags are newly added. Each is outside $U$, hence has validity probability at most $`(3/4)^k`$ on the **current** cell. By the union bound the probability of any new valid tag is at most

```math
2^h (3/4)^k \le 2^{\ell+1}(3/4)^k \lt 1 .
```

Take a real completion with none. Restrict the cell by fixing just its residual at $z$. This fixes every residual in the new span, so all its members remain invalid on every completion. Keeping the entire resulting cell makes the next conditional count valid. Repeated or dependent queries cause no difficulty.

At the leaf, $`h=\ell+2`$. The decoder's answer is now fixed. A member of the final span is invalid. For an outside answer, at least one row is still free since $`t-h-1=t-\ell-3\ge1`$. Choose a completion making the answer invalid in that row. In either case there is a real input with the original nonzero imbalance and an incorrect answer. This contradicts the requirement at that endpoint and proves the integer bound.

Taking logarithms gives the displayed linear bound. For the simpler integer consequence, if $`2t\ge7\ell+9`$ then $`2k\ge5(\ell+1)`$. Since $`(4/3)^5\gt4`$, this would give $`(4/3)^{2k}\gt4^{\ell+1}`$, impossible. The use of $`t\ge16`$ is confined to finding the initial cell.

## What happens to the previous counterexample

In the [two-vertex component](../ge-parity-extra/boundary.md) the extra source and sink have opposite imbalances on exactly the same inputs, so their signed sum is zero against any common weight. More specifically, the presence of the edge certifies the validity of both observation tags. Every nonzero cell at either label therefore already has a valid span member. The four-group test gives zero on each such cell even if the decoder uses arbitrarily many residuals and returns different valid answers. Restricting the cell by a particular decoder output could destroy that zero. The proof never takes this restriction in the signed identity.

This conclusion concerns exact causal decoding with no paid rows. The weight uses only the observations that fix the imbalance. The subsequent counting argument requires the next query to be determined before its residual is returned. Stability of a completed list of observations alone would not justify this step.
