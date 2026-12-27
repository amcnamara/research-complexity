# A shared decoder within a logarithm and a sharp limit on the report format

**EQUIVALENCE · candidate for [cover](../../../../../../OBLIGATIONS.md).** With $b=1$, $`p=\lfloor R^{3/4}\rfloor`$ and a private supplier message, the unrestricted worst minimum report satisfies

```math
\Omega(R^{1/4})\le W(R,1,p)\le O(R^{1/4}\log R).
```

**The unrestricted logarithmic gap remains open.** The [new upper bound](peeling.md) improves the $`O(\sqrt R)`$ obtained by spending only the [previously handled budget](../sb-triangular/upper.md). It uses one bit that can depend on the supplier and all remaining bits from the observer input alone. For this format the worst cost is exactly of order $`R^{1/4}\log R`$. Even an arbitrary public recoding with overlapping sets of possible reports has the same obstruction, as detailed below.

Use the [finite model and notation](endpoint.md). The Boolean answer on $`P(x,z)\land Q(y,z)`$ is given by $`D_1(y,z)`$ and $`D_2(\beta(x,y),z)`$ with $b$ label bits. The supplier sees $x$ and sends up to $p$ bits to the observer, who also knows $y$. The reader sees $z$ and the report. Public codebooks and local work are free, lengths fixed and correctness exact. $R$ bounds the triangular length of $P$. There is no alphabet size bound.

## What changes with the budget

* [Exact endpoint](endpoint.md). Uniformly over tasks, $`W=b`$ if and only if $`p\ge b(R-1)`$. The converse uses all unit vectors and the zero vector on a row. The same file shows an arbitrarily large error in charging every later split by the original first-incidence blocks.
* [Common report](peeling.md). For $`1\le p\lt bR`$, set $`k=bR/p`$ and $`H=\lceil\log_2(2k)\rceil`$. The upper bound is $`O(b k H+k\min\{2^b,H\}\log(R+1))`$. For one bit it improves to $`O(kH+\log\log(R+2))`$. Before splitting, remove question sets that admit cheap reports on all suppliers. Concatenating their triangular witnesses bounds the total price. On the residue every large supplier set can be split, so one final label suffices.
* [Lower extension](comparison.md#the-previous-lower-bound-beyond-the-former-budget-range). The earlier tagged construction gives $`W\ge\max\{b,b^2R/(65536(p+b))\}`$ for all $p$. Single-row projections give the stronger $`bR/(4(p+1))`$ for small $b$.
* **Separate model with the first message free at the reader.** At the specified binary test the worst optimum is [of order](comparison.md#separate-comparison-with-a-free-first-message-at-the-reader) $`R^{1/4}`$. Even after optimizing both encoders independently for each model, [one family](pairs.md) at this same budget needs $`\Theta(\log R)`$ private report bits and just two with the extra input. The family separates instances. Its private cost is too small to disprove the proposed worst-case law.

## What the supplier must be able to change

In the [menu bound](limits.md), $r$ bits determined by $y$ specify a set of at most $`2^c`$ possible reports, and the observer may choose within it using the first message and $y$. In particular $c$ arbitrary positions in a fixed format can depend on both inputs, with $r$ other positions depending only on $y$. The following deductions hold at the requested budget for every sufficiently large $R$. Write $`k=R/p`$.

**One bit gives a sharp restricted law.** Use ordinary indexing with $`t=\lceil 2p/\log_2 k\rceil`$ rows and $`h=\lfloor R/t\rfloor`$ symbols. Then $`th\le R`$, $`h\sim k\log_2(k)/2`$ and $`d=h2^{-p/t}\ge h/\sqrt k`$. For $c=1$, taking $a=2$ in [inequality (1)](limits.md#a-bound-for-any-partition-and-any-menus) forces $`r\ge(h-2^{p/t})/2=\Omega(k\log k)`$. This matches the common construction for that format. The same conclusion holds even for $`c=o(\sqrt k\log k)`$ by taking $`a=2\max\{1,c\}`$. In contrast a supplier can name a balanced bin for each row using $`\lfloor p/t\rfloor`$ bits per row. The observer sends the relevant bin in public order, at cost $`\lceil h2^{-\lfloor p/t\rfloor}\rceil=O(\sqrt k\log k)`$. Hence this example cannot settle the unrestricted comparison.

**A linear number of positions can be necessary.** Fix any constant $`C\ge1`$. Suppose a uniform construction could always give $`q\le Ck`$ with a fixed subset of at most $c$ positions allowed to depend on the supplier. Choose a fixed integer $`A\gt 8C`$, $`t=\lceil p/A\rceil`$ and $`h=\lfloor R/t\rfloor`$. Then $`h\sim Ak`$ and $`d\ge h2^{-A}`$. If $`c\le d/4`$, the same choice of $a$ gives $`r\ge h/4\gt Ck`$ for large $R$, contradicting $`r=q-c\le Ck`$ for that format. Thus some tasks need $`c=\Omega_C(k)`$. This concerns the number of positions allowed to vary in the architecture. It places no lower bound of that size on the number of changed bits for any one pair of inputs.

## Evidence, replay and decision

The mathematical results are hand proofs awaiting independent review. The [source comparison](comparison.md) separates the established coloring and incidence facts from the two-message optimization. Priority is open.

[Peel.lean](Peel.lean) checks concatenation and the charge $`p\sum_i h_i\le6bHR`$ given the local lists, cross misses, triangular bound and two integer inequalities for the bands. Both theorems use `propext` and `Quot.sound`. [Endpoint.lean](Endpoint.lean) checks injectivity and the first-alphabet lower bound from correctness on the excluded-index example, even with a reader knowing the message. The two theorems additionally use `Classical.choice`. The existence of the splits, sampling proof, counting arguments and remaining protocol claims are outside this formal coverage.

[check.py](check.py) replayed 108,858 legal endpoint tests, 82,128 children under fixed representative orders, 24,496 pairwise conflicts, 165,442 integer probability inequalities, 216 menu products and 158 budget roundings. At $R=33$, $p=28$ it also checks a concrete removal on 16 positions with 240 ordered pairs and a residue of 17 positions with 131,072 possible tables. These are finite consistency tests.

From the repository root with Lean 4.19.0 and sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-header
python3 -B "$d/check.py"
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
f="$PWD/$d"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
 for source in Peel Endpoint; do
   "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$f/$source.lean" || exit 1
 done)
```

**Decision for the supervisor.** Retain the endpoint and the improved upper bound for independent checking. Close the approach that spends only one supplier-dependent bit on the final report. A sharper conversion needs a common choice of answer vectors with substantial freedom to vary by supplier cell. An unrestricted lower bound would have to survive that freedom, including the bin code above. This concerns a fixed observation order and exact answers. It gives no claim about bounded error, other schedules, efficient construction or complexity classes.
