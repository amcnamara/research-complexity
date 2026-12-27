# A bound that forces every position to be used

Fix integers $`0\lt a\lt d`$. We test at least $`\lceil n^{a/d}\rceil`$ true and as many false first points on **one** graph of positive size $n$. Write $b$ for the number of true starts. The exact test is

```math
 n^a\le b^d\quad\land\quad n^a\le(n-b)^d .
```

Use integer arithmetic, including for sizes between consecutive perfect powers. For the assigned test $`a=1,d=2`$. At $`n=1,2,3,5`$ the two sides cannot both be large enough. At four points one edge with two isolates and the sentence testing an isolated start attains equality on both sides.

## Two inequalities suffice

Suppose a graph supplies an alphabet of $`s\ge2`$ letters determined by that graph. Assume the following conditions.

* Each word of length $d$ has at least one representing vertex. Different words cannot share a vertex.
* Each true start has an address of length $a$ over the same alphabet. Different true starts cannot share an address.

There are $`s^d`$ different words and $`s^a`$ addresses. Thus $`n\ge s^d`$ and $`b\le s^a`$. A passing graph satisfies

```math
 s^{da}\le n^a\le b^d\le s^{ad}.
```

Both bounds are tight. Every vertex represents a word and each word has just one representative. Every possible address is used. Conversely these populations pass, since $`n-b=s^a(s^{d-a}-1)\ge s^a=b`$. This also resolves the false-start requirement at small $s$. In particular $`n\ge b^2`$ for the square-root construction. If one more vertex is present, even at $`n=s^d+1`$, the lower cutoff is at least $`s^a+1`$. If one vote is lost at the same size $`s^d`$, the cutoff still requires $`s^a`$.

## How to realize a power by local tests

Take $`M\ge2`$ fixed letters, including $0$, and $x$ more letters supplied by **certified** groups of the actual graph. Then $`s=M+x`$. Replace each group letter in a word by a placeholder, retaining all fixed letters. The resulting pattern of length $d$ has rank equal to its number of placeholders. The [graph proof](layout.md) establishes the following rules.

1. At rank zero there is a structural vertex for each word. At rank one there is one vertex of each rank-one pattern for every certified group. Its unique variable coordinate reads that group's letter.
2. At rank at least two, let $j$ be the rightmost variable coordinate. Replace it by the fixed letter $0$ to make the parent word. For every representative of the parent there is an adjacent vertex of the new pattern reading the prescribed group letter at $j$.
3. Every such link copies the other coordinates of the parent. Reading a coordinate at a vertex is single-valued wherever defined. Some defective vertices may lack readings.

Induction on rank now supplies a representative of every word, including those with repeated group letters. The extension rule alone could reuse one child at incompatible parents. Copying prohibits that. An unambiguous reading separates different words without assuming that every vertex passed its tests. The only patterns eligible to vote have the **fixed suffix of $`d-a`$ zeroes**. Require unambiguous representation and at most one voting vertex per such word. Prefixes of length $a$ then give precisely the needed address bound. On intended graphs all these words vote.

At rank $k$ the budgets for required vertices and possible true starts are respectively

```math
 \binom{d}{k}M^{d-k}x^k,\qquad
 \binom{a}{k}M^{a-k}x^k\quad(k\le a),
```

with zero possible votes above rank $a$. For $`d=2,a=1`$ this means $`M^2`$ structural vertices, $2M$ positions per certified group and one vertex per ordered pair of certified groups. The true positions are $M$ structural vertices and one per certified group. No auxiliary vertex is free of charge.

## Why the exponent matters

This method covers every **fixed rational** exponent strictly between zero and one. The two word lengths are fixed nonnegative integers. With positive address length, equality of the leading powers requires exactly the ratio $`a/d`$. An exponent above this ratio rejects even the intended populations. For any smaller positive exponent $`\beta`$, the populations

```math
 n=(s+1)^d,\qquad b=s^a
```

pass for all sufficiently large $s$, since $`d\beta\lt a`$ and $`n-b\ge b`$. The [single failed row example](layout.md#one-failed-row) realizes these numbers for an unsatisfiable source. Thus replacing a real exponent by a nearby rational in this construction is unsound. No conclusion about other encodings of irrational powers follows.

## Formal and numerical checks

[Words.lean](Words.lean) derives word counts, expansion and the exact cutoff over natural numbers. The `Rules` structure states the seed and extension hypotheses. `Own` permits missing readings but at most one value per coordinate. `audit` deduces the two exact populations and excludes unused vertices from the local hypotheses and the voter-address condition. It does not assume that all roots are certified. The [finite checks](powers.py) compare the integer formula to the square-root ceiling, test the gaps and evaluate perturbations of the power. See [the evidence](evidence.md) for scope.
