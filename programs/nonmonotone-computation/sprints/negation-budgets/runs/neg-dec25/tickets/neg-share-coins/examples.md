# Why the joint budget increases

The [upper bound](proof.md) allows independent redesign of every recovery circuit. First we separate the cost of learning from the cost of producing the word. Then we give a short counterexample and a family attaining the general record bound.

## A sample lower bound with an easy target

Suppose an algorithm knows only that the target is an unknown constant word of $`t=2^\ell`$ bits. Give it even the whole table of each independent trial. A trial flips each bit of the target independently with probability $`1/3`$. A fixed noisy table is a total reader with $`\lceil\log_2(\ell+1)\rceil`$ NOTs and $`O(\ell^2+t(\ell+1))`$ gates by joint address inversion and positive decoding. Use the same table implementation for every underlying word so that descriptions convey just the noisy table.

Under a uniform prior on the target, after $m$ samples the posterior factors over coordinates. For a bit, all-zero and all-one observations alone contribute at least $`3^{-m}`$ to the Bayes error for $`m\ge 1`$. Each event contributes its smaller joint probability with the two hypotheses, $`3^{-m}/2`$. Independence of the observation columns and factorization of maximum posterior mass give average word success at most

```math
(1-3^{-m})^t\le \exp(-t3^{-m}).
```

Thus worst-case joint success $`2/3`$ requires $`m=\Omega(\log t)`$ full samples. This is only an oracle bound. If the word is known, every output can be a constant. In particular this argument says nothing about the number of NOTs required by a new circuit for a fixed target.

## A scalar construction from positive cuts

Suppose $T$ is integer valued in $`[0,2a+1]`$ with positive circuits of size at most $P$ per threshold. The bit to be computed is its parity. In the table indexed by $T$ the $a$ descending pairs are $`(2j-1,2j)`$, $`1\le j\le a`$. For $`0\le b\le a`$ and $`a\gt 0`$, keep $b$ consecutive pairs modulo $a$ with a uniformly random start. On every other pair replace both bits by a **single common fair bit** independent of the start. Keep the two outer endpoints unchanged. The resulting table $F$ falls exactly $b$ times. Across two pairs there is no fall, including when both are replaced.

Let $`v(z)`$ count falls through index $z$. The table $`2v(z)+F(z)`$ is nondecreasing in $z$, so any of its cuts is a constant or an original cut of $T$. Bisect $v$ using even cuts, then use the odd cut for the selected rank as in the [sum construction](proof.md). Every draw has at most $`b+1`$ records, $`\lceil\log_2(b+1)\rceil`$ NOTs and $`O((b+1)(P+1)+(b+1)^2)`$ gates. Every input is right with probability at least

```math
\frac{1+b/a}{2}. \qquad (3)
```

This applies Fathi's layer pairing to the **score**. The number of pairs now depends on its range. It gives a scalar converse to the empirical rounding proof. For polynomially bounded $`B=2^k-1`$, a scalar target has a polynomial-size trial with $k$ NOTs and pointwise success at least $`2/3`$ **if and only if** it is parity of a score in $`[0,6B+1]`$ with polynomial-size positive cuts. In the forward direction take one address and use a list good on all inputs and the cuts of $`2r_1+V_1`$ in (1). One can treat the entire original address as part of the data. In the reverse direction use $`a=3B`$ and $`b=B`$. For $`B=0`$ use the single positive cut directly. This equivalence allows arbitrary external distributions and nonuniform circuits.

## Four addresses and fair coins

Take 32 data bits, a two-bit unsigned address $`a\in\{0,1,2,3\}`$ and the total reader

```math
z=|x|+a,\qquad S(x,a)=[z\bmod 4=3].
```

Every vector is one-hot, with its one at $`3-(|x|\bmod 4)`$. The scalar score $`T=2\lfloor z/4\rfloor+S(x,a)`$ increases weakly through the range zero to 17. Its cuts are thresholds of $z$, computed by sorting the data and the address bits with the high bit repeated twice. Use (3) with eight pairs and three retained. Three fair bits choose the start and a fourth the default. Success is at least $`11/16`$ for every input with $`k=2`$ NOTs. Now $`t=4`$, $`B=3`$, $`D=12`$ and $`Q=4`$.

**Obstruction for any redesign.** On an increasing chain the input word of the NOTs is lexicographically nondecreasing. The first differing NOT input is monotone once the earlier outputs have been fixed. Within an interval of constant word every output is nondecreasing. This applies even if the whole circuit is changed and size is unlimited.

Take the chain of 33 successive prefix weights. Two correct words in the same interval must coincide since they are one-hot. Their weights must therefore agree modulo four. An interval of length $l$ has at most $`\lceil l/4\rceil\le(l+3)/4`$ hits. With at most $K$ records the total hits are at most

```math
\left\lfloor\frac{33+3K}{4}\right\rfloor.
```

For four NOTs, $`K\le16`$ gives at most 20. By expectation **every** mixture of such vector circuits has some input of success at most $`20/33`$, below $`2/3`$. [Recovery.lean](Recovery.lean) verifies the deterministic bound using the dual signature of NOT outputs. Five NOTs suffice by the upper bound, including with finite fair coins. The pointwise selector itself cannot use one NOT. At address three it has eight disjoint falling pairs on the data chain, each requiring probability at least $`1/3`$ of success at both ends. One NOT permits at most one such pair per trial.

**Exact record count for arbitrary mixtures.** Reaching 22 hits on average requires $`K\ge19`$. To attain 19, color the nine consecutive triples of weights from 1 through 27 by repeating three colors in order. Assign also weights 28 and 29 to the first color, 0 and 30 to the second, 31 and 32 to the third. A trial omits one uniform color, retaining 22 weights. Across each of its three omitted triples the two retained neighbors have the same correct word, since their distance is four. Thus at most 19 constant pieces suffice. Extend the first answer left and every answer right up to the next retained weight. Bisection of the start weights by positive Hamming thresholds computes the word with five NOTs and 19 records. Every weight is retained in two of three trials.

## Attaining the general record bound

Fix $`B=2^k-1\ge1`$ and put $`p=3B`$. Arrange $t$ different labels in ordered classes. The first and last classes are singletons. There is at least one interior class and each interior size $m$ is at least $`2p+2`$. We use either of these total address maps.

* For any $`t\ge 2p+4`$, take $`t-2`$ bits. Weight at least two reads the first label, a singleton reads its corresponding interior label and zero reads the last. There is just one interior class.
* For $`t=2^\ell`$ and $`\ell\ge2p+2`$, use each binary address as its own label. Order classes by **decreasing** Hamming weight. Each interior size is at least $`\ell`$.

In both cases, a prefix of the class order with any subset of the next class is a positive address predicate of polynomial size. In the first case use the weight-two threshold and an OR of selected bits, with constants for the extremes. In the second use a disjunction of positive conjunctions for the minimal included words.

**Sequence.** Concatenate $`p+1`$ permutations of the labels, one round for each $`r=0,\ldots,p`$. Each round visits classes in order. Number the labels of each interior class cyclically modulo $m$ and take the first $m$ terms of

```math
r,\ r-1,\ r+1,\ r-2,\ r+2,\ \ldots \pmod m.
```

They are distinct since they are a consecutive interval of integers read in alternating order. Let $`n=pt`$. For data of weight $`w=0,\ldots,n`$ let $V$ be the indicator of the three labels at positions $`w,w+1,w+2`$, starting at zero. There is room since $`t\ge3`$.

**No repetitions.** A triple inside one round has three different labels and at least two consecutive labels of one interior class. Indeed both end classes are singletons and all interior classes have size at least eight. Adjacent labels within a class sum to $2r$ or $`2r-1`$ modulo $m$. Those residue pairs are disjoint over rounds since $`m\ge2p+2`$. If two labels of the triple lie in that class, their pair determines the round. If all three do, two paths on the same three labels share an undirected edge, again forcing the same round. In one round each label occurs just once, so the set determines the starting position.

A triple crossing a round boundary contains both singleton labels. Its third member is the end of the last interior class in round $r$ or the start of the first interior class in round $`r+1`$, for $`0\le r\lt p`$. These ends have indices $`r+\lfloor m/2\rfloor`$ modulo their class size and the starts have indices $`r+1`$. Each list has distinct terms, and even for just one interior class the lists are disjoint by $`m\ge 2p+2`$. Such a triple cannot lie inside one round. Hence all $`pt+1`$ outputs have weight three and are pairwise incomparable.

**Scalar reader.** Write $`P_i(u)`$ for the count of label $i$ in the first $u$ positions. For the label $i$ read at the address, set

```math
T(w,i)=P_i(w)+P_i(w+3)=2P_i(w)+V_i(w).
```

The rank $`P_i(w)`$ is at most $p$. Every prefix includes each earlier class member at least as often as each later class member, since all complete rounds contribute equally. Thus for fixed $w$ every cut of $T$ has the positive address form above. The score is also nondecreasing in $w$. To implement a cut take the OR over $`c=0,\ldots,n`$ of $`[w\ge c]`$ AND the address predicate for that cut at $c$. Sorting the data and generating these tables costs $`O(n^2+(n+1)t^2)`$ per cut for either encoding. Apply (3) with $`a=p`$ and $`b=B`$. This gives pointwise success at least $`2/3`$ using $k$ NOTs and polynomial size on **all** addresses.

**Joint lower bound.** Along the data chain a deterministic vector circuit can hit at most one weight per constant transcript interval. A mixture with simultaneous success at least $`2/3`$ at each weight therefore needs a per-draw record cap at least

```math
\left\lceil 2(pt+1)/3\right\rceil=2tB+1.
```

Exact recovery needs $`pt+1=3tB+1`$ records. The [upper bounds](proof.md) match both. The extra NOT follows by rounding the actual joint record count. The selector uses its full budget as well. At the last singleton the first $p$ occurrences each produce one downward step of that bit when the occurrence exits the window. The disjoint falling pairs require at least $`p/3=B`$ expected record increases by the same two-endpoint test.

**Finite fair sampling on growing instances.** Exact equality in (3) allows a uniform choice from $3B$ starts, which need not be dyadic. For $`k\ge2`$ use $`p=3B-1`$ instead. The proof of distinct words is unchanged with $`m\ge2p+2`$. The success margin in (3) above $`2/3`$ is $`1/(6p)`$. Reducing a uniform draw from a power of two at least $`12p^2`$ modulo $p$ loses at most $`1/(12p)`$ in success. For the binary case $`2^Q=t(B+1)`$ and $`2(pt+1)/3\gt t(B+1)`$. Thus the full one-NOT loss persists at growing binary lengths with finite fair coins. The exact record equality above is for the arbitrary-distribution model.
