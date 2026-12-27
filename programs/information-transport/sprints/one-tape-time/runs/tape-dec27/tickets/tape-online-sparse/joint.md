# Movement, submitted length and distinct catalogue entries

ONLINE · Candidate lower bound · [Path and record definitions](replay.md#model) · [Counting lemma](replay.md#charging-the-actual-words)

## The path statement

At each length $`m\ge1`$ designate a reply with $`K_m`$ words as rare, where for fixed $`C\ge0`$ and $`0\lt\nu\lt1`$,

```math
K_m\le 2^{C m^\nu\log(m+2)} .
\qquad (6)
```

The designated bit can vary arbitrarily over lengths. Write $`\ell=\log(n+2)`$, $`A=1+D/n`$ and $`Z=\max(D,L)`$. All constants below may depend on the fixed machine and the fixed parameters. For some $`a,b\gt0`$, for every sufficiently large $n$, with probability at least $`1-2^{-b n/\sqrt\ell}`$ over independent uniform pairs, **every accepting path** satisfies

```math
A + A^{1-\nu} L^\nu \ \ge\ a\,\frac{n}{\ell^{3/2}},
\qquad
Z=\Omega\!\left(\frac{n^{2-\nu}}{\ell^{3/2}}\right).
\qquad (7)
```

Thus it is exponentially unlikely that there exists even one cheaper accepting path. Conditional on a positive the conclusion still holds with an adjusted constant. The lag-one subdiagonal gives rank $`n-1`$ for the full lag matrix, so conditioning on the data gives $`\Pr[F=1]=(1-2^{1-n})/2`$ for $`n\ge1`$. There is no inference of a cost on correctly rejected inputs. The two resources in (7) are measured together and are never added as a bound on elapsed steps.

## A bound with actual submission costs

First take $`D\le n^2`$ and all submitted lengths at most $`n^B`$ for any fixed $`B\gt0`$. Choose

```math
w=\left\lfloor\frac{n}{256g}\right\rfloor,\qquad
c=\lfloor D/w\rfloor .
```

Choose the cheap boundaries in [the construction](replay.md#choosing-one-split-on-a-path) by a fixed tie rule. Then the number $h$ of submitted names is $`O_g(A)`$. For each record fix any one collection of distributions as in [(4)](replay.md#charging-the-actual-words). Use $`j_i`$ for the negative log probability for the actual word in occurrence $i$ and $`J=\sum_i j_i`$. With the same order of exception, every such accepting path satisfies

```math
A\ell+J=\Omega(n/\sqrt\ell).
\qquad (8)
```

The assertion holds for each fixed choice rule, made before looking at the private paths beyond their records. It also holds for the following smaller cost.

### Sharing an entry across submissions

For any subset of names, assign to each either the left or right owner and a **rare word** at the right length agreeing on that owner's positions. Different names may point to one word even for different splits, different designated owners or different replies. No requirement is made that the rare word itself was submitted. Let $E$ consist of the distinct words so used. Charge

```math
J'=\sum_{i\ \mathrm{unassigned}} j_i+
      \sum_{y\in E}\log K_{|y|} .
\qquad (9)
```

Use the minimum over all valid assignments, including none. The bound (8) holds with this minimum in place of $J$. No monotonicity in the oracle set is assumed.

**Proof.** Fix a record. Encode the assignment pattern by an unassigned marker or a pointer to the first name using that word, with one bit for the chosen owner. At most $`(2h+1)^h`$ patterns suffice, one for $`h=0`$. Each referenced name fixes the length of its word. For a fixed pattern the distinct entries have at most $`2^s`$ choices with $`s=\sum_{y\in E}\log K_{|y|}`$, determined by the lengths, discarding inconsistent patterns. For a specified entry and side the fragment on that side is fixed. The opposite projection of any retained donor already gave the required reply with this fragment. Their product is safe, whether the answer is rare or common. This is one rectangle per pointer after specifying the entries. The side bit matters. If only `0000` is rare, the common words `0011` and `1100` agree with it on opposite halves. The mixed word `0000` is rare.

For a threshold $u$, retaining $`J'\le u`$ leaves at most $`u-s`$ to charge on the other names. Therefore [(5)](replay.md#charging-the-actual-words) bounds the input mass by $`2^{u-s-r}`$ per pattern and entry list. Summing over the lists cancels $`2^s`$. This sum bounds existence of an assignment and paths can belong to several groups. The pattern cost is $`O_g(A\ell)`$ bits. It is harmless also to omit pointers altogether when using $J$.

For fixed $D$, the [record counts](replay.md#one-name-per-spanning-submission) and rank bounds now give, for a constant $H$ independent of $D,n,u$,

```math
\Pr[\text{some such acceptance with }J'\le u]
\le 2^{HA\ell+u}
 \left(2^{-n/(256\sqrt p)}+2^{3wg-7n/32}\right).
\qquad (10)
```

Here $`p=\lfloor\log n\rfloor`$. For $`A\ell+J'\le a_0 n/\sqrt\ell`$ take $`u=a_0 n/\sqrt\ell`$ and restrict to $`A\ell\le u`$. Choose $`a_0\gt0`$ small enough that $`(H+1)a_0\le1/1024`$. Since $`3wg\le3n/256`$, both terms decay as required even after summing over at most $`n^2+1`$ move counts. This proves (8) and (9). The path assembled for soundness need not obey $`J'\le u`$.

### From names to the joint bound

Use the [two reply covers](replay.md#sparse-and-common-replies). When $h$ is positive,

```math
J \le \sum_{i=1}^h\log(K_{m_i}+1)
 \le h+C\log(L+2)\, h^{1-\nu}\left(\sum_{i=1}^h m_i\right)^\nu
 \le h+C\log(L+2)\,h^{1-\nu}L^\nu .
\qquad (11)
```

This is concavity applied once per named submission. If $`h=0`$ the cost vanishes. The logarithmic factor can also use the maximum submitted length in place of $L$. Use $`B=1/\nu`$. If $`D\gt n^2`$ or any submitted length exceeds $`n^B`$, the first conclusion of (7) is automatic from $A$ or $`L^\nu`$. In the remaining case (11) with the maximum length gives $`J=O(A+\ell A^{1-\nu}L^\nu)`$, proving the first inequality via (8). This requires no cap on the sum of local lengths.

For $`Z\le n`$ the left side of (7) is $`O(1+n^\nu)`$, too small. Otherwise $`A\le2Z/n`$ gives an upper bound $`O(Z/n^{1-\nu})`$ on that side, proving the second conclusion. Under the smaller catalogue bound $`K_m\le 2^{C m^\nu}`$, (11) loses the logarithmic factor on its second term. Then $`A\ell+A^{1-\nu}L^\nu=\Omega(n/\sqrt\ell)`$, which gives $`Z=\Omega(n^{2-\nu}/\sqrt\ell)`$ since $`\ell=o(n^\nu)`$.

## Two meanings of halting

**If all branches halt**, even the movement $D$ alone obeys the lower bound for $Z$ in (7). In fact on any input with no infinite branch the entire elapsed time is $`O_{q,\Gamma}(D+n+1)`$ on every path.

Mark each step with a work move or a strict input advance. There are at most $`D+n`$ such steps. In any intervening stationary stretch put $`b=q|\Gamma|`$. Between submissions there can be at most $b$ successive non-submitting steps. Otherwise a state and current work symbol repeat with the input unchanged. The intervening local choices can repeat forever because no one observes the pending word, however much it grows. Also there are at most $b$ submissions in the stretch. After each the buffer is empty, so repeating the post-submission state and cell symbol would permit repeating all the intervening steps with the same true replies forever. The rest of the tape is unchanged throughout the stretch. These arguments work for a partially filled incoming buffer and arbitrary empty calls. Each stretch has length at most $`(b+1)^2`$. Summing proves the claim. The result for $D$ follows since the bound on $Z$ is superlinear. No analogous estimate is inferred from finiteness of a single selected accepting path.

**If infinite branches are permitted**, the joint statement still holds. For $`D\lt w`$ there is only the narrow case, since no two visited cells can be $w$ apart. Then $`c=0`$, and at most the stop junction remains. In (10) only the narrow exponential occurs. For paths under the polynomial length cap this gives $`J=\Omega(n)`$ except on mass $`2^{-\Omega(n)}`$. With (11), including the automatic large-length case, this gives

```math
L=\Omega\!\left((n/\ell)^{1/\nu}\right)
\qquad (D\lt w).
\qquad (12)
```

A matching stationary example is given in [the controls](controls.md#an-infinite-branch-changes-the-movement-conclusion). It is excluded by all-branch halting.

## What must a fast path actually use?

Suppose (6) holds and, for fixed $`d\ge0`$ and a fixed constant multiplier, consider paths with $`Z=O(n^{2-\nu}\ell^d)`$. Choose any fixed

```math
s\gt\frac{d+3/2}{\min(\nu,1-\nu)},\qquad
\lambda=n^\nu/\ell^{d+1}.
```

Fix in advance for each length, split and reply any polynomial-size list of rectangles within that reply. For instance the list can cover a default region certified by a local format violation. With exception as in (7), **on each such accepting path** there is a set $I$ of named submissions on its one input split with the following properties.

1. Each length $m$ in $I$ lies in $`[n/\ell^s,n\ell^s]`$. Both owners supplied at least $`\lambda-O(1)`$ positions. Neither fragment rules out the rare answer, yet for either fragment the fraction of rare words agreeing with it is at most $`2^{-\lambda+O(1)}`$.
2. No word in $I$ is covered by its fixed list. Every certificate of its actual reply obtained by fixing individual bits of that word uses $`\Omega(\lambda/\ell)`$ bits.
3. **Every** collection of rare words agreeing, for each occurrence in $I$, with at least one of its two fragments at the right length contains at least

```math
\Omega\!\left(\frac{n^{1-\nu}}{\ell^{3/2+s\nu}}\right)
\qquad (13)
```

distinct words. The set $I$ itself has at least this many occurrences. These are requirements on the projected catalogues. The path need never submit the rare words or even receive the rare reply.

### Proof of the three requirements

Use (8) with sharing (9) and one fixed mixture of a constant number of rectangle distributions, giving each method a fixed positive weight. Empty options may use the empty rectangle. Include the sparse cover from (11), the sharper common cover and the fixed list sampled uniformly. Also include these options.

* For either chosen owner, fix its literal fragment uniformly and allow all opposite fragments giving the recorded answer. A fragment of width $a$ thus gives $`j_i\le a+O(1)`$.
* For either owner, take the rectangle of all its fragments missing from the rare projection times the whole opposite side on a common reply. In a separate component of the mixture for **either** reply, draw a uniform rare word if the catalogue is nonempty, fix the chosen fragment to its projection and allow exactly the compatible opposite fragments. Thus an absent projection gives constant charge, and a positive fraction $f$ of agreeing rare words gives $`j_i\le-\log f+O(1)`$.
* Draw a width $t$ uniformly from zero through $m$, then a uniform subset of that size and uniform bits there. Use the corresponding cylinder if it forces the recorded answer and the empty rectangle otherwise. A certificate fixing $t$ bits gives $`j_i\le O(1)+\log(m+1)+\log\binom{m}{t}+t`$.

All options are safe for the same split. The machine needs no access to these descriptions. Here $`A\ell=O(n^{1-\nu}\ell^{d+1})=o(n/\sqrt\ell)`$. Small and large lengths outside the indicated interval contribute respectively at most

```math
O\!\left(h+\ell h(n/\ell^s)^\nu\right),\qquad
O\!\left(h+\ell L(n\ell^s)^{\nu-1}\right)
```

to $J$ by (11) termwise, with an extra constant per occurrence from mixing. Both are $`o(n/\sqrt\ell)`$ by the choice of $s$, since $`h=O(A)`$. Entries with $`j_i\le\lambda`$ contribute at most $`h\lambda=O(n/\ell)`$. Take for $I$ the remaining occurrences in the stated interval. The individual options prove the first two properties. In particular a list of polynomial size has logarithmic cost and cannot account for any of $I$.

For any proposed covering collection, assign every occurrence in $I$ to one of its matching representatives, choosing either possible side. Drop unused representatives. Only $`o(n/\sqrt\ell)`$ charge remains outside these assignments. By (9) the distinct representatives must therefore cost $`\Omega(n/\sqrt\ell)`$. Each costs at most $`O(n^\nu\ell^{1+s\nu})`$ by (6), proving (13). The collection consisting of one chosen completion per occurrence is possible by property 1. This argument is simultaneous over the choices of representatives. The violation list, in contrast, was fixed in advance. The statement would fail if one could choose a one-entry list after seeing the word.

## Genuine circuit tests

For $`m=2^a`$ use as rare catalogue all truth tables in increasing address order with circuits of at most $`u=\lfloor m^\nu\rfloor`$ gates on $a$ variables. Use binary AND and OR, unary NOT, and free wires, constants, output choice and fan-out. Other lengths may reject constantly. List a topological order of gates with their types and at most two earlier wire indices each, then the output. This proves

```math
\log K_m\le O((u+1)\log(u+a+2))=O(m^\nu\log(m+2)).
```

Thus (7) holds for **actual** membership replies. In (13) the representatives are distinct small-circuit truth tables, regardless of multiplicity of circuit descriptions. Each of the two partial assignments on a selected query can be extended to a genuine table. For each of those partial assignments at most a fraction $`2^{-\lambda+O(1)}`$ of the catalogue agrees with it. The result concerns a verifier for (1) with access to this oracle. The raw truth-table decision in the [program objective](../../../../../../STATE.md) has a different input, no oracle and no supplied independent pair law or mixed-rank premise.
