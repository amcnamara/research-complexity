# Second test. Can the reader use just one pair of blocks?

There is a short alternative to the dense decoy count in the [independent check](independent.md). It returns to the frozen bucket test, but lets the report be completely arbitrary. In this test every reader question has only $`m-1`$ decoys. The following inequality is for the full task with fixed message lengths $p,q$ and pointwise error at most $`1/3`$.

```math
\frac13\le\sqrt{\frac{2p\ln 2}{t}}+\sqrt{\frac{4q\ln 2}{t}}.
\qquad (1)
```

## Pair the sites before choosing the row

Write a column as $`(i,h)`$, with $`i\in[m/2]`$ and $`h\in\{0,1\}`$, and a site as $`(i,h,r)`$ with $`r\in[4t]`$. Put $`s=t-1+m\le4t`$. For each pair independently choose a uniform injection $`R_i:[t]\to[s]`$. The same injection serves both columns of the pair. Use the **same** placement for supplier and observer,

```math
\phi(v,(i,h))=(i,h,R_i(v)),\qquad
D=[n]\setminus\mathop{\mathrm{im}}\nolimits\phi.
```

This is injective and uses exactly the permitted decoy budget. Fix $`V_{(i,h)}=(-1)^h`$. Draw the word and requested row independently and uniformly, independently of all injections. In particular the row stays uniform conditional on the supplier's entire input.

Let $S$ comprise the row $u$ and all values $`R_i(v)`$ for $`v\ne u`$. For pair $i$ sort the $m$ remaining positions in $`[s]`$ and denote them by $`r_i(w)`$, using lexicographic $a$-bit ranks $w$. Write $`R_i(u)=r_i(W_i)`$. Conditional on $S$, the ranks $`W_i`$ are independent uniform strings, by equal numbers of completions of each injection. There are $`N=am/2=t/2`$ independent fair bits here. Revealing $D$ would destroy this law. We give the counting argument only $S$.

## A legal query that tests a rank bit

If $`X_u=(i,h)`$, draw a uniform $`\ell\in[a]`$, set $`d=h\oplus W_i[\ell]`$ and use

```math
z(S,i,\ell,d)=
\{(i,d\oplus w[\ell],r_i(w)):w\in\{0,1\}^a\}.
\qquad (2)
```

No site of any other row appears. Exactly the term $`w=W_i`$ is used in the injection, and it is the selected site of row $u$. Thus both promises hold and the target is $`(-1)^h`$. The set in (2) is determined by its four displayed arguments, even when none of the ranks $`W_i`$ is known. In particular it has the same description for all completions of $S$ at fixed $`i,\ell,d`$.

## Two uses of one bound on the expected maximum

Fix the public tape giving mean correlation at least $`1/3`$. At fixed placement and each hypothetical supplier message use the scores in [the first proof](independent.md), now averaging over $`\ell`$ in (2) for each hypothetical column. Each score still lies in $`[-1,1]`$ and depends on the word only via the tested symbol. Keep the actual report and replace $`X_u`$ in the question and target by an independent uniform column. As in (2) of the first proof, optimizing $`\lambda`$ gives a decrease of at most $`\sqrt{2p\ln 2/t}`$ in mean correlation. For zero bits take the limit at zero. This comparison uses no correctness hypothesis on the modified experiment.

Now conditional on $S$, the new pair index $i$, bit index $`\ell`$ and mask $d$ are uniform and independent of each other, the hidden word of ranks and the actual report. Indeed the new $h$ is a fresh fair bit even after fixing all those ranks, the supplier input, $i$ and $`\ell`$. For a hypothetical report $b$, the resulting mean correlation at fixed ranks is

```math
\frac1N \sum_{i,\ell}(-1)^{W_i[\ell]}\,c_{b,i,\ell},
\qquad
c_{b,i,\ell}=\frac12\sum_{d=0}^1(-1)^d h_b(z(S,i,\ell,d)).
\qquad (3)
```

Here $`h_b`$ is the reader's sign function. The coefficients are in $`[-1,1]`$ and depend only on $S$ and the displayed indices. For fixed $b$ the summands are independent and centered before revealing the report. Maximizing over $`2^q`$ possible reports bounds even a report chosen using the whole placement. Apply the same expected maximum bound with $N$ bits and $q$ in place of $t$ and $p$. The resulting upper bound is $`\sqrt{2q\ln 2/N}`$ at every $S$. Averaging proves (1).

In particular $`\max(p,q)\ge t/(9(\sqrt{2}+2)^2\ln 2)`$ for all $`a\ge1`$. This calculation identifies where a random access bound enters. It takes both the replacement of the supplier symbol and a family of legal questions whose descriptions survive changing the hidden bits. Reading an address directly from one singleton would reveal the column at once in this layout.
