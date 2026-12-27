# Restricting only the observed calls

The [pin argument](pins.md) allowed any number of calls and required a condition on inputs beyond the donors. Here are two ways to force movement with hypotheses on **observed accepting runs only**. These use the exact decision problem and easy continuations in addition to [the original control donors](sweeps.md). Each estimate is a bound on probability under its specified law, before selecting the runs that meet its conditions.

## On the translated donors

On the translated law of (7), count paths on which every length-$`M`$ query satisfies (6). No condition is imposed on other inputs. Any such query has a negative certificate of at most $`pb`$ positions. This follows directly from (7), regardless of unprojected positions. The earlier [negative certificate argument](../tape-scale-queries/polarity.md#another-price-for-unrestricted-negative-calls) at `69e938735126c4e58ee2eac0151020e14805ebc2` already gives the following consequence for machines using only this length.

For any fixed bound $`r_n=o(N/(s n^3))`$, the probability of meeting the projection condition with at most $`r_n`$ calls and fewer than $`c' NS`$ moves after the cut is at most $`2^{-\Omega(Sn)}`$ for a sufficiently small fixed $`c'\gt0`$. Indeed the total certificate cost is $`O(r_n p b n)=o(N)`$ plus the ordinary visit fees. Positions already pending at the cut are common. On all splices the certificates keep the answers negative. Any other accepting path used as a donor must satisfy the same conditions, but the hybrids need only be sound. The input law is uniform on every fixed set of at most $`J`$ rows exactly as before.

In particular this applies to $`v\,\mathrm{poly}(n)`$ calls since $`vs=O(S)`$ and $`S/N`$ vanishes by a fixed power. For each sufficiently large length the nominal added price per call is $`\Theta(N)`$. Taking a sufficiently small **constant** multiple of $`N/(s n^3)`$ for the count cap still leaves positive slack in the counting proof, because the total certificate term is at most that constant times $`O(N)`$. Thus except on exponentially small mass, paths satisfying the projection condition must have actual movement $`\Omega(NS)`$ or nominal bill at least

```math
\Omega\left(\frac{N^2}{s n^3}\right)=
\Omega\left(\frac{N^{2\mu}}{n^3}\right) .
```

This last estimate alone excludes a fixed exponent improvement but allows a little-oh saving. The unrestricted-count conclusion of [the pin argument](pins.md) used a different hypothesis on arbitrary continuations.

## A common prefix for arbitrary numbers of calls

There is a second obstruction with no count cap, also requiring (6) only on the paths being counted. Keep $`fff`$, the polynomial $`P`$ and all the previous parameters. In the first $`p+1`$ groups of the tail replace the rows by zero except for the marked bits of $`e_*`$ from [the common offset construction](pins.md#one-offset-for-all-donors-and-calls). Keep all subsequent polynomial rows. This costs an extra $`O(np+n)=o(U)`$ gates by masking a contiguous initial interval of addresses and adding the sparse pattern. Every word is still YES. The new common part of the suffix has length $`(p+1)vb=o(N)`$. The remaining length $`L'=L-(p+1)vb`$ consists of whole rows and has the original uniformity on up to $`J`$ of them.

Cut just beyond this common part. For each $`\ell`$ all these inputs now share the same vector $`c_\ell=\pi(E_\ell(e_*))`$. By (7) applied to the zero polynomial, every $`c_\ell`$ lies outside $`\pi(B_M)`$. The list of at most $`v`$ vectors is fixed **before the remaining rows are chosen**. Any path satisfying (6) has only queries with these projected patterns at length $`M`$. Even on such a path the unprojected query bits can use the entire suffix.

For a machine asking only length-$`M`$ queries, the probability of that path condition and fewer than $`c' NS`$ moves after the new cut is at most $`2^{-\Omega(Sn)}`$. Since a later cut charges a subset of the motions, this implies the same bound from the original quarter cut. The machine can consult all its stored bits, choose further queries adaptively and use the replies with either polarity.

**Proof by a finite control in the analysis.** While simulating the machine, keep the length of the current word up to overflow and its projected prefix in a prefix tree of the $`c_\ell`$, or a failure marker. Advance at each actual append. At submission check length and that the projection is a listed vector. Abort on failure, otherwise give the NO reply and reset the control for the next word. An unused final partial word can be discarded. This works from the start, also when a query spans either cut. No readback of the buffer is used. There are at most $`1+vpb`$ tree nodes, so the product with the length counter and original states is polynomial in $`N`$. Its transition table can depend on the length. This is a counting device only.

On every input each nonaborting submission has the genuine reply, so every accepting path of this modified machine is globally sound. Its steps and work movements on the counted paths agree with the original machine. Apply the [single-word packet proof](../tape-scale-stream/travel.md#what-a-record-fixes) at `f8d6801feb03ac658231f08659784d708477d615` with this enlarged control, common old tape, no output test and $`L'`$ in place of $`L`$. All the needed inequalities persist. In particular $`F=O(n)`$ since control size is polynomial, $`k=\lfloor Jb/4\rfloor`$, $`W=\lfloor k/(16g)\rfloor`$, $`L'\sim N/4`$ and $`\log |A|=o(L')`$. Every deficient packet still reads from at most $`J`$ free rows. Thus (8) holds with $`L'`$, no pin charge and no other query term, except on mass at most $`2^{-\lfloor k/16\rfloor}`$. This gives the stated movement.

More generally the same proof works whenever a fixed polynomial-state monitor reading actual appends and submissions can certify the genuine answers on the counted paths and abort on unverified calls. A list of words with specified **partial** coordinates works here because the coordinate set and length are common. A generic collection of unrelated patterns with different selected positions need not have a small deterministic monitor.

## Limits

The shifted law leaves all the original local row marginals unchanged, while this last law fixes a short initial interval and leaves the later ones uniform. The latter has a common pattern list precisely because of that interval. Neither argument forces general adaptive machines to use these projections. For example a machine can branch on the received prefix and issue other queries. The observations show what must change in any use of this particular positive sweep strategy to decide the original language exactly.
