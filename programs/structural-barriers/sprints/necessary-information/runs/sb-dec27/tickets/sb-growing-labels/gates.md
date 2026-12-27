# Reducing the dependence on length to a double logarithm

In the [exact model](patterns.md) at $`p=\lfloor\delta R\rfloor`$, for fixed $`0\lt\delta\lt1`$,

```math
W(R,b,p)=O_\delta\big(b^2\log_2(2b)+\log_2\log_2(R+2)\big). \qquad (1)
```

We change only the large records of the [sampling construction](sampling.md). Its distribution condition, record selection, residue, first message and small records are unchanged. The reader needs a way to tell which questions might need repair, without seeing the observer input. It can test the balance of the answers of a short list of labels. A question near balance belongs to a set of bounded triangular length **for this observer input**, whenever the question is permitted. This permits hashing the exceptional block numbers.

## One large record

Continue to use $`K=2^b`$, $`\rho=1-2^{-\delta/32}`$, $`\eta=p/(16R)\ge\delta/32`$ and the recorded distribution $`\mu`$ on $F$. Every recorded question has hit mass at least $`\rho`$. Fix $y$ and let $`h(x)=\beta(x,y)`$. Keep labels of mass at least $`\rho/(4K)`$, losing at most $`\rho/4`$ mass. Normalize the retained mass to a probability $`\nu`$. For each question $z$ of this record, let $`H_z`$ consist of the retained labels occurring on its support $`A_z\subseteq F`$. Then

```math
\nu(H_z)\ge 3\rho/4,\qquad
k=\left\lceil\frac{b+\log_2(4/\rho)}{\eta}\right\rceil
=O_\delta(b).
```

For any retained label $l$, the questions with $`l\notin H_z`$ have triangular length on $F$ at most $k$. Indeed all suppliers in its fiber miss all these questions, so [condition (3)](sampling.md#distributions-and-removal) applies. As in the small-record proof, the sets $`H_z`$ on the retained labels have length at most $`k+1`$. The first label in a list is absent on all later questions, whose list lifts to suppliers. Thus VC dimension is at most $`k+1`$.

Use the [sampling fact](sampling.md#a-sampling-fact) for $`\nu`$ with error $`\rho/8`$. Select and send a list of $`t=O_\delta(b)`$ labels whose empirical frequencies approximate all $`H_z`$ to that accuracy. Every $`H_z`$ contains at least a $`5\rho/8`$ fraction of the positions.

## The reader's test

At question $z$ evaluate $`D_2`$ on every listed label. If one bit occurs on more than a $`1-\rho/2`$ fraction, output that bit. For $`Q(y,z)`$ it must be correct, since the true answer occurs at least on the positions belonging to $`H_z`$.

Otherwise use the repair field below. For a permitted question requiring repair, at least a $`\rho/2`$ fraction of the listed labels give the wrong answer and hence are absent from $`H_z`$. Let $E$ be all these permitted questions in the record. In a triangular list from $E$ of length $a$, each listed label is absent on at most $k$ questions, by taking a sublist. Counting absent positions gives

```math
a t\rho/2\le tk,\qquad r(F,E)\le u:=\lceil 2k/\rho\rceil.
```

This argument needs no estimate of the mass of an arbitrary subset of the $K$ labels. The empirical guarantee concerns just the incidence family $`H_z`$, even if every Boolean predicate is available at every support.

## A shared repair field

Use the [first-hit blocks](https://github.com/amcnamara/research-complexity/blob/f5eb9646ebb56e8d87825124c066cc4cdab93c94/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-triangular/upper.md) within the record. Choose representatives successively in $F$ admitting some previously unhit question, and assign every recorded question to its earliest representative. There are at most $R$ blocks. If $E$ touches $a$ blocks, choose one of its questions in each. Together with their representatives in order they give a triangular list on $F$. Thus at most $u$ blocks need repair.

Publicly fix a list of functions from the block numbers to $`[2u]`$ such that for every subset of at most $u$ blocks, one function is injective on that subset. A uniform random function succeeds on a fixed subset with probability at least $`2^{-u}`$, by exposing its values one at a time. There are at most $`(R+1)^u`$ subsets by padded lists. Hence

```math
\left\lceil 2^u(1+u\ln(R+1))\right\rceil
```

independent functions suffice by a union bound. The observer sends one successful index for the touched blocks. For each of the $`2u`$ outputs send a label, using $`h(w)`$ for the representative $w$ of the unique touched block with that output if any. Fill the rest arbitrarily.

The reader knows the block number from its question and hence which label to use in the repair case. A collision with an untouched block is harmless. On any permitted question routed here the selected representative admits the question and gives the right answer by the product promise. No part of this code depends on the actual supplier.

The total cost per large record is

```math
bt+2bu+O(u+\log_2\log_2(R+2))
=O_\delta(b^2+\log_2\log_2(R+2)).
```

There are $`O_\delta(1)`$ large records. The other fields give (1). In particular the bound is within a logarithmic factor of the quadratic target even for $`R\le 2^{2^{b^2}}`$. The hash list here works for all small subsets of blocks. The proof does not show that every such subset needs a distinct repair pattern under a fixed incidence.
