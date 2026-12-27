# Distinct labels, occurrences and the choice of rule

Use [the ticket costs](transfer.md). Two different comparisons are possible. The first concerns **every** small producer and all possible choices of proofs on the required inputs. The second compares support rules on **one and the same** shared circuit.

## Every small producer needs many distinct overlaps

Take any threshold split, any positive producer of $L$ with $m$ binary gates, and one enabled proof for each minimal true input of $f$ below $p$. Each of these proofs must have support exactly that input. Every proper subset is below $p$ and has $`L=f=0`$. Moreover any sound covering rule depending only on support must accept every proof of that support, since at least one must be accepted. This holds without the special negative sets in the construction.

At each occurrence in a chosen proof, let $S$ be its support, $T$ the outside support, and $`D=S\cap T`$. At a selected OR edge record its choice and $D$. At an AND record $`(D,D_1,D_2)`$, the sets at the parent and the two ordered child occurrences. Collect these records once per **physical** gate across all the chosen proofs. Let $z$ be the total number of distinct such gate records. Then

```math
 S_0(f)\le s+O(1+p^2z). \qquad (4)
```

**Positive circuit.** At each gate maintain a wire for each recorded parent set $D$ and budget $`0\le i\lt p`$. It can certify an enabled proof there with at most $i$ distinct labels outside $D$. No affirmative wire can lack such a witness. It need not find all proofs with that property. A leaf uses its raw wire if its label is in $D$ or $`i\ge1`$, and otherwise zero. Constants keep their values. Use zero for absent internal states.

At a selected OR edge the child and parent sets agree, so pass its child state at the same budget. For each AND record, conjoin a child state at $j$ with the other child state at $k$ and route it to the parent budget

```math
 j+k+|(D_1\cup D_2)\setminus D|
```

when this is below $p$. OR contributions to each state and propagate to larger budgets by prefix OR. Each record costs $`O(p^2)`$ binary gates including the ORs. The input labels tested at the leaves still have to be present. Membership in an exceptional set only removes the charge to the budget.

Soundness follows from the set inclusion

```math
 (S_1\cup S_2)\setminus D
 \subseteq (S_1\setminus D_1)\cup (S_2\setminus D_2)
       \cup ((D_1\cup D_2)\setminus D).
```

This holds for any witnesses to the two child states, even from unrelated occurrences. For a **chosen** proof we have

```math
 D=(S_1\cup S_2)\cap T,\qquad
 D_1=S_1\cap(S_2\cup T),\qquad
 D_2=S_2\cap(S_1\cup T).
```

The inclusion becomes equality with three disjoint sets on the right. In that proof we therefore recover the exact budget at every occurrence by induction. At the root $D$ is empty. Asking for budget $`p-1`$ is sound since any resulting support is below $p$ and satisfies $L$. Every missed positive contains a minimal one below $p$ and hence enables a chosen proof. OR with the supplied $U$ to get the full decision. This proves (4), including repeated reads on a shared DAG.

**Consequence.** In the family of [the transfer](transfer.md#selecting-a-parent-after-paying-for-the-witness), write $`S_0(f)\ge k^{\alpha-o(1)}`$, $`s+C+1\le k^{1+o(1)}`$ and $`n=k^{o(1)}`$ with fixed $`\alpha\gt1`$. For any producer with $`m\le k^{1+o(1)}`$, some physical gate needs at least $`k^{\alpha-1-o(1)}`$ distinct records, whatever proofs were chosen. Thus some physical node has at least $`k^{(\alpha-1)/3-o(1)}`$ distinct crossing sets, since a product uses three sets and an OR has only two choices of edge. A single proof must have some occurrence with at least $`\Omega(\log k/\log(n+1))`$ distinct labels shared with the exterior. Indeed there are at most $`(n+1)^h`$ sets of size at most $h$, by listing and padding. If each minimal input permitted a proof avoiding such a large overlap we could have selected those proofs simultaneously. Hence **one minimal input forces large overlap on every proof**. These conclusions apply in particular to a producer in any minimum-price pair defining $C$.

This gives an adverse test for charging leaf occurrences instead of distinct labels. With no overlap on one good proof per minimal miss the ordinary occurrence budget needs only $`O(p^2 m)`$ gates. A bound on the number of distinct labels shared at a hole is different from a bound on the multiplicity of each label. The argument gives no growing multiplicity for a *single* label. Compare [Jukna, Lemma 1 and the read conditions](https://arxiv.org/pdf/2207.08701v3#page=7) and [the earlier balanced-cut assumption](https://github.com/amcnamara/research-complexity/blob/81dd0907c253b071c51356de39639b4b885926ba/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-formula/splice.md).

## On the doubled gate the default rule can be costly

The default test accepts a proof if its support has size below $p$. It always covers the misses. At a product of two occurrences of the same producer, suppose the child has proofs of $N$ distinct supports of size $`p-1`$. Use one such proof per support for the first child, and the matching choices for the second child in the contexts. The default submatrix at the child is the $`N\times N`$ identity because two different supports have union of size at least $p$. At least $N$ rectangles are required. Counting leaf occurrences can even reject all the diagonal entries when $`p\ge2`$.

**Without changing the instance.** For the polynomial graph family, fix two distinct labels at a common point. Every set of size $a$ containing them is a minimal true input of $L$, since it does not fit and $`a\lt p`$. Every set of size $`p-1`$ containing them is a union of at most $`p-1`$ such sets. Use a subset for each additional label, possible since $`a\ge3`$. Starting from any producer of $L$, take $`\lceil\log_2(p-1)\rceil`$ successive ANDs with both wires from the preceding output. This makes all those unions available, padding with repeated choices. Double once more. The default needs at least $`\binom{n-2}{p-3}`$ rectangles at the last child. The arbitrary rule still has at most $`n+1`$ at every physical node by (1). This changes the gate count by $`O(\log p)`$.

## A superpolynomial contrast in the entire price

Here is a separate variant using just **one** extra AND on any chosen lower child. In the level argument increase the floor to $`2^{\lceil\log_2(n+2)\rceil^4}`$. This preserves the exponent up to $`o(1)`$. Put $`t=\lceil\log_2(n+2)\rceil`$. Add $`M=2^{t^2}`$ new independent inputs $y$ and write $`H'_j=[|x|+|y|\ge j]`$, $`E=[|y|\ge1]`$. Choose the new increasing target

```math
 f'=f(x)\lor(E\land H'_{p-1}).
```

By cases on $E$, its two children at the same threshold $p$ are

```math
 L'=L(x)\lor(E\land H'_{p-1}),\qquad
 U'=H'_p\land(U(x)\lor E).
```

The new thresholds can be built with $`O((n+M)^2)`$ positive gates. Pinning all new inputs to zero recovers $f$. Thus the lower bound remains and $`n+M=k^{o(1)}`$.

Double any producer of $`L'`$. Keep the old excluded sets on the enlarged universe with **no** new label in any excluded set. Each proof of $`L'`$ has at least $d$ labels because $`p-1\ge a\ge d`$. A produced support using a new label is true for $`f'`$. Indeed it either reaches weight $`p-1`$ or satisfies $L$ below $p$. A support on the old labels is treated as before. Every true input below $p$ enables an accepted proof, since any enabled $`L'`$ proof at that weight is either on old labels with true $f$, or contains a new label. So the same no-fit rule and proof of (1) apply, with $`n+M`$ labels. Taking a cheap producer gives $`s'+C'+1\le k^{1+o(1)}`$.

Now every $`(p-1)`$-subset of the new labels alone is a minimal true input of $`L'`$. Consequently **any** such doubling has a default identity of order

```math
 N=\binom{M}{p-1}\ge (M/(p-1))^{p-1}.
```

In fact $`\log_2 N=\omega(\log k)`$. The original positive answer can always be obtained by ORing $U$ with a positive term for every true support below $p$. This costs at most $`s+O(n(n+1)^p)`$. Since $`S_0(f)\ge k^{\alpha-o(1)}`$ for $`\alpha\gt1`$, this forces $`p=\Omega(\log k/\log(n+1))`$. Hence $`\log_2 N\ge(p-1)(t^2-t)=\Omega(t\log k)`$.

For any support-only covering rule on the same producer, the diagonal entries are mandatory by minimality. If $r$ rectangles suffice there, assign each diagonal to a covering rectangle. The assigned classes of orders $`N_i`$ force at least $`\sum_i N_i^2\ge N^2/r`$ accepting ordered pairs in this square. At most $N$ are diagonal. Every off-diagonal pair has a union at weight at least $p$ and each union can occur at most $`4^{2(p-1)}`$ times, by assigning membership in the two subsets. Thus polynomial $r$ in $k$ forces acceptance on $`k^{\omega(1)}`$ different high supports. All proof answers can still be consistent.

The default lower bounds here use the two copies meeting at one AND. They do not bound the optimum over unrestricted redesign with the default rule fixed. The refutation of the ticket uses an **upper** bound on the joint optimum, so it survives even if some other producer admits cheaper rules.
