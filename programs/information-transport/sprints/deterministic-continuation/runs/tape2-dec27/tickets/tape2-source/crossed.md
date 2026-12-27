# One family with balanced questions and private completions

**SOURCE · [source obligation](../../../../../../OBLIGATIONS.md) · candidate hand proof.** On genuine exact MCSP tables, a common pair of late suffixes gives opposite verdicts in both orders, each on **half** the prefixes. The same prefixes support independent questions, conjunctions of answers and an identity matrix of log size $`(1-o(1))S\log_2 S`$. On one distribution of YES words from that identity matrix, the last bit itself gives a balanced crossed test. No support signal is used.

## The cut and the labels

Take $`N=2^n`$, increasing binary address order, and every integer
$`256n\lceil\log_2 n\rceil\le S\le 2^{n/8}`$ for all sufficiently large $n$.
The circuit for the table pays one per binary AND, binary OR or unary NOT. Inputs, output selection and fan-out are free. Constants may cost zero or one. All logs are binary. Set

```math
h=n-\lfloor n/2\rfloor,\quad L=2^{n-h},\quad
k=\lfloor n/32\rfloor,\quad d=n-h-1-2k,\quad c=S-h-k .
```

Address fields in descending significance are $H$ of length $h$, one bit $D$, a list $X$ of $k$ pairs of bits, and $z$ of length $d$. Cut just after advancing past the first $N-L$ bits and before inspecting any bit of the final block $`H=1^h`$. We supply neither an address nor the cut to the machine.

Below we construct, for each $`u\in\{0,1\}^m`$, a nonconstant $`g_u(z)`$ of **minimum** size $c$ whose final $m$ entries spell $u$, with $`m\sim S\log S`$. Independently choose one coordinate from each pair of $X$, giving a set $A$. Write $`X_T=\bigwedge_{i\in T}X_i`$, with empty conjunction one. Put

```math
f_{A,u}(D,X,z)= X_A\land g_u(z).
```

Use the table of this same function in every block of the prefix. Rows are uniform independent choices of $A,u$. All rows and columns are fixed before any machine. The following are exact MCSP labels on their full Cartesian product.

| Common final block | YES exactly when | YES mass of a fixed column |
|---|---|---|
| $`X_T`$ for any subset $T$ of the $2k$ coordinates | $`T\subseteq A`$ | $`2^{-\lvert T\rvert}`$ if at most one coordinate per pair, zero otherwise |
| $`f_{B,v}`$ for any allowed row index | $`(A,u)=(B,v)`$ | $`2^{-(m+k)}`$ |
| Any block depending on $D$ | Never | Zero |

In particular the two projections in each pair have answer patterns YES/NO and NO/YES with probability $1/2$ each. The $k$ choices are independent. With any independent distribution on individual projection queries, every suffix-only rule, even with length advice and coins independent of the input, errs with probability $1/2$. Guessing NO on an independent uniform identity column alone would err with probability just $`2^{-(m+k)}`$. These are different tests of the same histories.

Take the **diagonal YES law** by completing each row with its matching block. For every $`1\le b\le L/2`$ cut instead just before the last $b$ symbols of these same words. Every different completion changes the $D=1$ half while leaving the matching $D=0$ half intact. Thus **only the original completion works**, even against arbitrary changes. For $`b\le m`$ every binary suffix of length $b$ has YES frequency $`2^{-b}`$, since the last $m$ entries equal $u$. All the prefixes at each of these cuts are distinct because a whole earlier block recovers the row. At $b=1$ the two literal final bits split the same row sample equally. The projection test uses the earlier cut. It does not assert that two projection columns differ only in the final symbol.

## Why an extra gate matters

Write $C(f)$ for minimum size. Propagating formal constants in a restriction removes a NOT on a constant and any AND or OR with a constant pin, selecting a constant or an existing wire. A nonconstant output needs no remaining constants, so its minimum cost agrees for free and paid constants and is unchanged by extra ignored inputs. Constant outputs themselves cost zero or one and fit here. Any optimal circuit for a nonconstant function uses only relevant inputs. Otherwise restrict an irrelevant input that is read, removing a gate without changing the function. A raw output would have to be relevant. Also

```math
C(f\land x)=C(f)+1
```

for a nonconstant $f$ and fresh $x$. One gate suffices. Fixing $x=1$ removes at least the first gate reading this essential input. This gives $`C(f_{A,u})=c+k=S-h`$.

**Exact rule for a repeated prefix.** Let $f$ be any nonconstant low block of cost $C$. Repeat it off $`H=1^h`$, with $`h\ge1`$, and place $q$ there. At budget $C+h$ the accepted choices are precisely $f$ and the following modifications of an optimal circuit for $f$. Choose one wire, including a raw input, and set it to one on any chosen subset of its outgoing pins, allowing the output designation as a use. Keep the ordinary value at all other uses. Evaluate that modified circuit to get $q$.

Indeed, one can compute $`P=\bigwedge_i H_i`$ with $h-1$ AND gates and OR it into the chosen wire for the chosen uses. Conversely assume $`q\ne f`$. Set $h-1$ high bits successively to one. Before each restriction the bit remains essential by setting the other high bits to one at a disagreement. Each restriction removes at least one gate and preserves a nonconstant output. We are left with one high bit $w$, cofactors $f,q$ at zero and one, and at most $C+1$ gates.

Discard unused gates. Fixing $w=0$ must lose exactly one gate. Two direct readers would both disappear. A NOT or AND reading $w$ would become constant, removing also a successor, or making the output constant. An OR with both pins $w$ fails for the same reason. Thus the sole reader is $`w\lor a`$, for a wire $a$ independent of $w$. Bypassing it gives an optimal circuit for $f$. At $w=1$ exactly the previously redirected uses of $a$ instead receive one. This proves the rule even with arbitrary sharing. In particular a different $q$ can use no input ignored by $f$, and if nonconstant has $`C(q)\le C-1`$ because that OR and at least one successor disappear at one. If the OR is the output then $q$ is constant.

This proves every NO in the table. An unselected $`X_i`$ or the ignored $D$ would be a new essential input. Distinct row indices give different functions of exactly equal cost, as seen by fixing all $X$ to one to recover $u$ and then fixing $z$ at a one of $`g_u`$ to recover $A$. Repeating a matching block uses $S-h$ gates. For $`T\subseteq A`$ use

```math
X_T\land\big((g_u\land X_{A\setminus T})\lor P\big).
```

This takes $c$ gates for the core, exactly $k$ more ANDs for selected variables, $h-1$ ANDs for $P$ and one OR. Empty variable groups require no extra gate. The total $S$ is tight since a differing extension loses at least $h$ gates when restricted to the repeated block. Even one gate less would lose the projection tests. No lower bound assumes that a competing circuit follows this layout.

## Many exact cores with a prescribed ending

Here is a direct version of grouped truth-table synthesis followed by [exact-size padding](https://github.com/amcnamara/research-complexity/blob/4715a565a10821401f82bd710a507757afc1e583/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/answer.md). It keeps the last $m$ entries unchanged, as in the [earlier forcing argument](https://github.com/amcnamara/research-complexity/blob/5e54b69c36885afff1821865a14394a0f1c3ed76/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-synth/prefix.md). No efficient sampler for functions of certified minimum size is assumed.

First take

```math
\begin{aligned}
\ell&=\lfloor\log c\rfloor,\qquad r=\lceil\log(\ell^2)\rceil,\qquad w=2^r,\\[0pt]
p&=\ell-4\lceil\log\ell\rceil,\qquad B=\lceil w/p\rceil,\qquad
t=\lfloor c/(B+4)\rfloor,\\[0pt]
a&=\lceil\log t\rceil,\qquad m=tw,\qquad j=a+r+4 .
\end{aligned}
```

These are positive eventually. We have $`B=\Theta(\ell)`$, $`c\sim S`$, $`m\sim c\log c`$ and $`j=\log c+\log\log c+O(1)`$. Only $`3j+3`$ bits of $z$ are needed. Indeed $`3j+3\le3n/8+O(\log n)`$ and $`d=7n/16+O(1)`$.

Use the low $a+r$ bits for row and column addresses with $w$ columns. Store $u$ in the **last** $t$ rows and fill the other rows with zeros. For a field of width $i$, all equality indicators cost at most $`2\cdot 2^i+i`$ by shared conjunctions and negated literals. For the row field we only need a consecutive suffix of $t$ indicators. To avoid rounding $t$ up to a power of two in the cost, construct its trie. At distance $s$ from the leaves there are $`\lceil t/2^s\rceil`$ nodes since the suffix ends at the last leaf. Across non-root levels at most $2t+a$ nodes suffice. The first level uses literals directly, and complements cost at most $a$ extra. Thus $2t+2a$ is a safe row price.

Split the $w$ column indicators into $B$ groups of size at most $p$. Precompute every subset OR in each group at cost at most $`B2^p+1`$, by adding one element to a smaller subset, sharing a paid zero. For each of the $t$ rows OR its $B$ selected wires, mask by its equality indicator and OR the results over the rows. This costs at most $t(B+1)$ more. In total

```math
t(B+3)+2w+2a+r+B2^p+1\le c .
```

Indeed $`t(B+4)\le c`$, $`t=\Theta(c/\ell)`$ and the remaining overhead outside $t(B+3)$ is $`O(\ell^2+c/\ell^3)=o(t)`$. The resulting function ignores the extra four bits of the low $j$ bits.

Now choose on these $j$ bits a function of cost greater than $c$. There are at most $`W(3W^2)^c`$ descriptions with free constants, where $W=j+c+2$, by padding unused gates, choosing operation and two references per gate, and choosing the output. Its log is $`(2+o(1))c\log c`$, below $`2^j\ge16m`$. On a fresh bit $y=0$ change the low table into that hard function one discrepant point at a time. Use the minterm on $y$ and the $j$ low bits, ORing it in or ANDing with its complement. Each change costs at most $j+1$ negated literals, $j$ conjunctions, one optional negation and one combining gate. Nothing changes on $y=1$. The last function has cost above $c$ by restriction.

Just before the **first** crossing the minimum cost $e$ satisfies $`0\le c-e\le2j+2`$. It is then nonconstant since $`c-2j-2>1`$. Conjoin $c-e$ fresh bits one by one, raising minimum size by exactly one each time. The total input count is at most $`j+1+2j+2=3j+3`$. Ignore any remaining variables. All added bits are one on the last $m$ entries, so these entries still spell $u$. Choices can be made in fixed lexical order at each length. This is an existence proof for the source, with no circuit or extra information given to the decider.

## Audit, comparison and verification

The [sprint control](../../../../CONTROL.md) at `a2a6b660ca90a9db67585173b0baaceae44d5789` is valid. A new positive point takes at most $n$ negations, $n-1$ AND gates and one OR, leaving the stated small-weight extension at cost at most $3S/4$. For the absent suffix use the same padded count as above with $n,S$ replacing $j,c$. In the control range its log is eventually at most $`4S\log S`$. With the control's $`r=\lceil16S\log(S)/n\rceil\le 3S`$, we have $`\log(L/r)\ge 3n/8-O(1)\ge n/3`$. Multiplying the $r$ factors of the binomial coefficient gives at least $`(L/r)^r`$ possibilities, more than all YES descriptions. The first-rejection pigeonhole step uses no monotonicity. On the chosen subfamily it gives one YES column and one NO column. Our prefixes drop the half-budget assumption. Even a zero extension would restrict to a block of cost $`S-h>S/2`$. The threshold and decision problem stay fixed.

[Li, *Tight Ordered Width for Exponential-Threshold MCSP*, v3, 8 November 2026, section 1 and Lemma 5](https://zenodo.org/records/24054558) gives an identity submatrix by selecting an independent set at a balanced cut, for each order and fixed exponential threshold. The preprint is a comparison. Here we use binary order, a short final block, balanced questions on the **same** rows and the exact rule above. The earlier forcing argument already gives private completions by reversing the block roles. We make no priority claim.

Run `python3 -B cross.py` here. It compares a paired-wire enumeration with unrestricted circuit catalogues from the [sprint code](../../../../control.py). The fork may be introduced at any depth. Only the low slice must have exact minimum size. All 24,448 tested prefix and suffix pairs agree, including 480 YES. The low arity is two or three and the number of high bits is one or two. Three other cases check every guard and identity entry and the dummy condition against all accepted tables, up to eight inputs. Twelve integer checks test the displayed allowances at selected thresholds. These finite checks do not certify the asymptotics or a time lower bound. The original control also reports 84 functions at arity and budget three and nine successful integer tests. Its integer checks use a rounded-up logarithm, so the exact ceiling above is checked separately by hand.

The rows force distinct deterministic configurations, even if a prepared tape stores everything. Indeed, for two distinct rows the same matching column accepts just one. They do not have to place the distinguishing data far from the head. The final bit on the diagonal can even be predicted by remembering one earlier copy of that bit if its position is supplied. That observation is a promise control with advice. Neither a compulsory layout nor many separate observable answers follow from the matrix. The [earlier chunk source](https://github.com/amcnamara/research-complexity/blob/8ffb455fd5548b073053f8db6c36e0958c77749b/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) controls overlap of exposed coordinates across many chunks. Repeating one block here loses that guarantee.
