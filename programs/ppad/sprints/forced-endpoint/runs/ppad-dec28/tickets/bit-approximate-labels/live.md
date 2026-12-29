# A lower bound on simultaneous physical reads at arbitrary width

[The first restriction](restriction.md) charged for the range of possible names. A much wider target might reserve many possible names for coordinates that always return zero. The following refinement counts only positions at which a proposal can be nonzero. It uses the source and the label requirement at the **first successor** of zero. There is no prior tensor premise in this note.

Fix any $`0\le\delta\lt 1`$, let $`r=\lfloor\delta m\rfloor`$, $`\beta=(1-\delta)/4`$, and take the [blue two-edge cube](physical.md) with $`n=2^k`$ the largest power of two at most $`\beta m`$, for sufficiently large $m$. Thus $`k=\Theta(\log m)`$, $`q=m-n-3\gt r`$. Put $`W=m\log_2(m+1)`$ and let $R$ be the maximum **simultaneous** number of genuine argument positions in $F$ and $G$ together on one print in this cube. Keep the three-use cap per coordinate. The full printed descriptions can have any width $M$.

**Unconditional claim.** $`R=\Omega_\delta(W)`$. The quantitative intermediate result for the conditional strengthening is as follows. Fix $X$ to **any** table, and choose a constant $`\eta\gt 0`$. One can fix at most $`\eta mk`$ query bits, to chosen values, so that the signed endpoint tensor with any $`t\le m`$ designated readable outputs has volume

```math
      O_{\eta,\delta}\left(W+R(1+R/W)\right).                         \qquad (7)
```

Moreover, apart from free input legs, the tensor depends on at most $`O_{\eta,\delta}(m+R(1+R/W))`$ remaining old bits. The assignments used for the restriction can depend on $X$. All header and local decoding constants are fixed.

## Why few coordinates can be nonzero

Call a row potentially active when it has a real argument somewhere on the whole cube. With $a$ local header bits, a potentially active argument is genuine on a fraction at least $`2^{-a-1}`$ of the uniform cube by the [header and null argument](restriction.md). So the total number $J$ of potentially active argument positions in both lists is at most $`2^{a+1}R`$. All other rows are constant in their vertex input, although their printed values can vary on the cube. In particular $G(0)=0$ gives $`|G(v)|\le R`$ in Hamming weight for every $v$, using also the simultaneous read count on the particular print.

To control $F(0)$ under the entry-zero convention, choose a fair bit $`\tau`$ and put $`X_j`$ equal to the parity of $j$ plus $`\tau`$ modulo two. Conditional on $`\tau`$, choose the address bits uniformly among assignments forcing disagreement with $F(0)$ on all $q$ query positions. Each query requires the parity of its $k$ low bits to disagree with a literal or constant, after accounting for $`\tau`$. For $`k\ge3`$ this is possible **even after arbitrarily fixing any one address bit**. Indeed apply the removal argument of [the direct bound](physical.md) to any remaining set of $l$ equations. At most $l+1$ of its $kl$ own bits are observed on the right or fixed, leaving a private parity bit to set last. Counting choices by this elimination gives exactly $`2^{qk-q}`$ solutions, or $`2^{qk-q-1}`$ after any single pin. Thus every address bit is fair. Each $`X_j`$ is also fair by the choice of $`\tau`$.

In this distribution $F(0)$ has an incoming mutual edge from zero and cannot be an endpoint, since $`q\gt r`$. Consequently $G(F(F(0)))=F(0)$ and $`|F(0)|\le R`$ throughout the distribution. Yet every coordinate of $F(0)$ ever equal to one on the **whole independent cube** is a one with probability at least $1/2$ here, by literal projection and those marginal probabilities. At most $2R$ such coordinates exist. Combining these coordinates with all potentially active rows of either list gives a fixed set $I$ of size at most $2R+J$ outside which **both proposals vanish on every word and every print in the cube**.

### Variant with a bounded decoder at zero

If the forward value at zero depends on at most $g$ old variables per coordinate for some fixed $`g\ge1`$, the same conclusion holds with $`O_g(R)`$ coordinates. The following distribution meets every assignment to at most $g$ specified cube variables with probability bounded below in terms of $g$ alone.

Choose a fixed prefix length $h$ with $`2^{h-g}\gt g`$ and take $`k-h\gt 2g`$. Select a uniform set of $g$ exceptional prefixes out of $`2^h`$. Fill their array blocks with independent fair bits. In all other blocks use parity on the last $k-h$ bits. Choose each address prefix independently uniformly among the nonexceptional ones. Conditional on the array and prefixes, choose the low bits uniformly subject to disagreement on all $q$ queries. Among $l$ remaining equations the right sides use at most $gl$ bits, and even with $g$ low bits already pinned the equations own more than $gl+g$ low bits. As before, removing one equation leaves exactly one setting of its reserved bit for each assignment satisfying the others. Thus all prescribed sets of up to $g$ low bits have uniform marginals.

For any prescribed cube assignment of that size, its specified array entries can all be in exceptional blocks with probability at least $`1/\binom{2^h}{g}`$. Their values match with probability at least $`2^{-g}`$. Each constrained address prefix has a permitted extension since even $g$ pins leave more than $g$ possible prefixes. At most $g$ such prefixes are constrained, costing a factor at worst $`2^{-hg}`$. The remaining low-bit requirements cost at worst another factor $`2^{-g}`$. This proves the asserted positive lower bound. Every ever-one forward zero value has a witnessing assignment of this kind. The same weight argument bounds the number of such positions, uniformly in $m$. The standard proof only needs one-bit marginals.

## A sparse set of usable names

Now fix any desired $X$. First mark variables to control overlaps. Maintain the residual variable set of every one of the $J$ argument fields, including activation bits. Give each variable in a field of current support size $`s\ge1`$ weight $1/(s(s+1))$ from that field. While a variable receives total weight at least

```math
                   C=\max(1,\lceil 2J/(\eta mk)\rceil),
```

mark and remove it, recomputing the weights. A field pays at most $`\sum_{s\ge1}1/(s(s+1))=1`$ throughout the process. Therefore at most $`J/C\le\eta mk/2`$ variables are marked. Fix them to zero. For each $`s\ge1`$, a remaining variable belongs to fewer than $Cs(s+1)$ fields of size $s$. Keep the syntactic supports, even on branches where a header disables the field.

In the group with support size $s$ consider one specific name $`i\in I`$. At most $`3(1+Cs^2(s+1))`$ fields in the group can attain it as a genuine name. To see this, greedily choose fields attaining $i$ with disjoint supports. Each choice covers itself and at most $`Cs^2(s+1)`$ others intersecting its support. Four disjoint fields would realize $i$ simultaneously, contrary to the joint cap. The argument for $s=0$ is immediate from the same cap.

Each such field has at most $`2^a`$ assignments of its remaining $s$ variables realizing the genuine name $i$. A fixed binary name string determines every variable appearing in it. Only header variables can remain free. Keep a record of each such full assignment, including its name. Thus the total number of records of size $s$ is bounded by

```math
                          3\cdot 2^a |I|(1+Cs^2(s+1)).
```

None are needed for names outside $I$. This bound allows a rare useful name surrounded by arbitrarily many useless strings.

## Paying for simultaneous tests

Independently pin each remaining address variable with probability $`\rho=\min(\eta/8,1/4)`$, with a fair value when pinned. A record of size $s$ survives with probability $`(1-\rho/2)^s`$. Charge $s+1$ for testing its residual pattern and passing the indicated vertex bit. The expected charge is at most

```math
   3\cdot2^a |I|\sum_{s\ge0}(s+1)(1+Cs^2(s+1))(1-\rho/2)^s
                = O_\eta(|I|(1+C)).
```

The expected number of additional pins is at most $`\eta mk/8`$. By the union bound and Markov's inequality there is a choice with at most $`\eta mk/2`$ additional pins and at most four times the expected charge, also when the latter vanishes. Use that choice. Further restrictions cannot increase the charge. We have $`|I|=O(R)`$ and $`C=O_{\eta,\delta}(1+R/W)`$.

Evaluate the two compositions on a word supported in $I$. For each field use an OR of the gated values for its surviving records. At most one pattern matches and an absent match returns zero, as required for every unused name and every coordinate outside $I$. This uses the usual ordered truth table with zero as the input in an unused slot, or the fixed local arity decoder. If arity also uses a null comparison, a slot without a real name must be distinguished from a real zero input only when that distinction affects truth decoding. In that convention perform the additional test described below. All bits of the local truth tables and headers are literal or constant. Compute just the rows in $I$. Every full fixed point is supported there, so the two full tests and exclusion of zero are exact on these words. Here even the **outputs** outside $I$ vanish. This is stronger than the name-only deletion in (6). Read labels outside $I$ as constants. Repeated labels use copy trees.

For the additional null test, if needed, include the unique null string among the patterns for each possibly enabled field. It need not obey a three-use cap. Each field has at most $`2^a`$ such patterns, and $`\sup_{s\ge0}(s+1)(1-\rho/2)^s`$ is finite. Add their charge before Markov's inequality, increasing the expectation by $`O_\eta(J)`$. Header-disabled slots can be recognized directly. A slot never genuine has a fixed inactive status.

The comparisons, OR gates, labels, unary weights and all wire copies use $`O_{\eta,\delta}(m+R(1+R/W))`$ volume, including the occurrences of remaining old bits. Adding independent exterior inputs, even when ignored, gives (7). All random choices fix one topology and one restriction. No randomness is used in a contraction.

## Deduction without tensor assumptions

Take $X$ to be ordinary parity, retain all $q$ query labels, and choose $`\eta=\beta/8`$. If $R=o(W)$ on a subsequence, only $o(mk)$ unpinned address bits can affect the signed tensor after the restriction. Counting both pins and used bits, at most $`\eta m+o(m)`$ rows have all $k$ bits covered. Thus more than $r$ rows have a bit free and unused. Fix all used bits. The tensor has total mass one by [directed balance](correction.md), so some label vector has nonzero mass independent of all the unused bits. Set one unused bit per uncovered row to make its true parity opposite to that fixed vector. On this completion the same nonzero mass requires a nonzero endpoint with more than $r$ errors, a contradiction. This proves $`R=\Omega_\delta(W)`$ without a compression property or an external lower bound.

[Live.lean](Live.lean) proves the marking budget after clearing denominators by a common multiple of all occurring $s(s+1)$. Its local $M$ denotes that multiple. [The finite controls](live.py), run by `python3 -B live.py`, check 16,408 conditional literal systems with $k=3$, 2,223 partial assignments on fields with rare usable names and 577 partially specified masks in a small decoder. At $k=2$ disagreement with the first literal can force the second bit, so singleton fairness uses the extra slack. The general support, counting and existence arguments are by hand.
