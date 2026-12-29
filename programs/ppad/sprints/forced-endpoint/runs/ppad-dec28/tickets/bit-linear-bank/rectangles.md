# A linear bank can remove all large constant-transcript rectangles

**TENSOR · bit-linear-bank · sharing · candidate.** Even at linear physical cost before the final mixing, the argument from a large fully reached rectangle fails on the [selectable-path prints](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`. The result holds simultaneously for every choice of tree, every edge and every response. This concerns what the observations can do. It does not furnish a low-rank completion of the required bit.

Write $n$ for the number of independent Boolean parameters, including data and masks, with one literal per parameter. Here $`n=\Theta(r)=\Theta(m)`$, where $r$ counts data positions, $m$ is vertex length and $`N=2m(2\lceil\log_2 m\rceil+4)`$ is the full explicit print length. All other positions are fixed. For any integer $`h=h(n)`$ tending to infinity with $`h\le(\log_3 n)/4`$, there is a fixed choice of

```math
t=O(n/\log h)=o(r)
```

nonadaptive trits for which **every** rectangle of constant transcript across **any** cut of the print has one side of size at most $`2^{h-1}`$ within this family. For example take $`h=\lfloor\sqrt{\log_3 n}\rfloor`$. This gives $`O(r/\log\log r)`$ trits and only $`r^{o(1)}`$ on the smaller side. Any proposed general lower bound on bond obtained solely by the rank of one fully specified submatrix at a leaf is then at most $`r^{o(1)}`$. Other uses of the specified entries remain possible.

The observations have one shared ternary linear circuit of $`O(n)`$ wires and $`O(\log n)`$ depth followed by $`O(n)`$ scalar products of pairs of its outputs and free linear recombination. Here each product multiplies two trits. Fan-out is unrestricted. The estimates count physical wires at their receivers once, including wires to the products. A direct address list for these stages costs $`O(n\log n)`$ bits. Dense final mixing can use $`O(nt)`$ coefficients and as many field operations. The linear bound excludes this last cost as stipulated by the model.

Every final trit is a quadratic over $`\mathbb F_3`$ in Boolean parameters and expands to a sum of functions of pairs of printed records. Diagonal terms can use one record and ignore a second. The controller only gets the final trits. Intermediate sums, individual products and random choices are hidden. All random choices in the proof fix nonuniform wiring and coefficients in advance. The claims are exact. The same construction applies to the [prefix family](../bit-shared-transcripts/proof.md#the-family-and-its-ordinary-circuit), and to just the data at fixed masks in the [two-copy mask family](../bit-shared-transcripts/dense.md#two-graphs-and-a-fixed-print).

## Reduce the question to bilinear maps

Let $Q$ be a list of homogeneous quadratic forms and write

```math
B(u,v)=Q(u+v)-Q(u)-Q(v).
```

We arrange that for **every** pair of $h$-dimensional subspaces $U,V$ of $`\mathbb F_3^n`$, even overlapping ones, the span of $`B(U,V)`$ has dimension $`\Omega(h\log h)`$. This is a lossy two-source rank condenser in the terminology of [Forbes and Guruswami, Definition 4.1](https://arxiv.org/pdf/1411.7455#page=11). Symmetry and the cost of producing the linear forms matter here.

Indeed, suppose $`X\times Y`$ is a nonempty rectangle of constant transcript at a cut. Regard rows and columns as vectors on disjoint parameter coordinates, extending by zero on the other side. Subtracting four corners gives $`B(x-x',y-y')=0`$ for every two rows and two columns. This holds for the original quadratic expressions, with no reduction modulo the Boolean relations needed. By bilinearity it holds on the two difference spans. An affine space of dimension $d$ has at most $`2^d`$ Boolean points, by projection to pivot coordinates. So a rectangle violating the claimed bound gives a forbidden pair $U,V$. This implication requires distinct parameter assignments on each side, supplied by the literal positions of the print.

## Shared encoder

We use a linear map $`C:\mathbb F_3^n\to\mathbb F_3^M`$ with $`M=\Theta(n)`$, a linear number of wires, logarithmic depth and more than $`3M/5`$ nonzero entries on every nonzero input. Here is an elementary construction so that the alphabet and circuit cost are explicit.

Pad by zeros to a power of two $m_0$ with $`n\le m_0\lt2n`$. At each size $l$ produce $`c l`$ output symbols for a fixed sufficiently large multiple $c$ of 16. At size one use repetition. At each larger size do the following.

1. Map $l$ symbols to $`l/2`$ buckets, adding each symbol into eight independently chosen uniform buckets with multiplicities. Fix choices that send no nonzero word supported on at most $`\alpha l`$ places to zero, for some absolute $`\alpha\gt0`$. In fact a support of size $j$ without a singly occupied bucket has its $`8j`$ occurrences in at most $`4j`$ buckets. For $`\alpha\le1/8`$ a union bound at size $j$ is

```math
\binom lj \binom{l/2}{4j} (8j/l)^{8j}
 \le \left(e^5 8^4 (j/l)^3\right)^j.
```

Choose $`\alpha`$ so the base is at most $`1/4`$, then sum. A single occurrence of a nonzero symbol cannot cancel.

2. Recursively encode the buckets. Concatenate the original $l$ symbols and the recursive output of length $`cl/2`$. For each nonzero input this intermediate vector has a fraction at least $`\eta=\min(\alpha,3c/10)/(1+c/2)`$ of nonzero symbols. Use the original part for a dense input and the child for a sparse input.
3. Each of the $`cl`$ new output coordinates is the sum of $L$ independent uniform samples of intermediate coordinates with independent uniform signs. For an intermediate word of nonzero fraction $p$ the probability that one output is nonzero is

```math
\frac23\left(1-(1-3p/2)^L\right).
```

This follows by the recurrence for returning to zero when the next summand is zero with probability $`1-p`$ and each sign otherwise with probability $`p/2`$. Choose $L$ constant for $`p\ge\eta`$ to make the probability at least $`13/20`$. By the bounded independent trials tail bound, the probability of at most $`3cl/5`$ nonzeros is at most $`\exp(-cl/200)`$. For example $`c=1024`$ permits a union bound over all $`3^l`$ words except zero. Fix a succeeding choice.

The recursion has one child per level. A bucket of large fan-in may use one linear gate with all its incoming wires charged. Alternatively the bucket choices can be made from eight random balanced assignments, each using every bucket twice. The same probability bound applies since sampling slots without replacement only decreases the chance of hitting a fixed set of buckets each time. This keeps bucket fan-in at most 16. Use bounded fan-in sums throughout in this version. The geometric sum of wire counts is linear and the depth is logarithmic. Take $`M=c m_0`$. The constants here and below are for existence only.

## A bound on exceptional labels

Fix bases for $U,V$. Evaluate code coordinate $i$ on the two bases to obtain column vectors $`a_i,b_i\in\mathbb F_3^h`$ and put $`z_i=(a_i,b_i)`$. Fewer than $`2M/5`$ of the $`a_i`$ lie in any proper linear subspace. Otherwise a nonzero linear functional vanishing on it would contradict the distance of $C$ on a nonzero combination of the basis vectors of $U$. The same holds for the $`b_i`$.

A product of code coordinates $i,j$ has mixed matrix on $`U\times V`$ equal to

```math
H(z_i,z_j)=a_i b_j^\top + a_j b_i^\top .
```

Ignoring the second summand here would ignore a possible cancellation. Write

```math
s=\lfloor(\log_3 h)/4\rfloor,\qquad L_0=\lfloor hs/16\rfloor .
```

Fix any linear space $W$ of $`h\times h`$ matrices of dimension at most $`L_0`$. Call a label $z$ exceptional when more than $`3^s`$ labels $w$ in the full label space satisfy $`H(z,w)\in W`$.

Choose a maximal list of exceptional labels whose first components are linearly independent and whose second components are also linearly independent. Its length $j$ satisfies

```math
js\le 2\dim W,\qquad j\le h/8 .
```

For the proof use separate invertible changes on both components to send each listed pair to $`(e_i,e_i)`$. They act on $W$ by invertible left and right multiplication. Choose a set $P$ of $`\dim W`$ matrix positions that determines a member of the changed space, by taking pivot coordinates. At pair $i$, the matrix $`H((e_i,e_i),w)`$ lives on row or column $i$. Within $W$ the positions of $P$ there suffice to identify it. Given the matrix, one additional scalar, the first component's coordinate $i$ of $w$, suffices to determine $w$ by reading the row, column and diagonal. Hence if $`p_i`$ positions of $P$ touch $i$, there are at most $`3^{p_i+1}`$ neighbours, so $`p_i\ge s`$. Each pivot touches at most two indices. This proves the inequality for sufficiently large $h$ so that $`s\ge1`$. [Cross.lean](Cross.lean) checks the finite injection and double counting in `crossBound`.

By maximality every exceptional label has its first component in the first span or its second in the second span. Enlarge both spans by the respective components of the $`\lfloor h/4\rfloor`$ most frequent joint labels, or all occurring labels if fewer. These are still proper subspaces. Keep indices whose two components both avoid their respective enlarged spans. The surviving set $S$ has size greater than $`M/5`$, and on it

* every label has at most $`3^s\le h^{1/4}`$ possible neighbours in the relation $`H(z,w)\in W`$,
* each label occurs at most $`4M/h`$ times, since the most frequent labels were removed.

The relation is symmetric. Both bounds hold even if the original two subspaces were the same.

## One sparse pairing works for all spaces

Use $`d=65536`$ independent random matchings between two copies of the $M$ code positions. Each matching assigns two independent uniform permutations to $M$ ordered edge slots, one for each side. For each slot compute the product of the indicated code coordinates. Even with multiplicities this uses $`dM`$ products and twice as many input wires.

With probability tending to one, every two sets of size at least $`M/8`$ have at least $`128M`$ slots joining them. For fixed sets expose images in each matching of $`M/16`$ selected left positions. Each conditional probability to hit the right set is at least $`1/16`$, so the count dominates a binomial variable of mean $`dM/256=256M`$ by coupling each draw with an independent uniform number. The probability of fewer than half this mean is at most $`e^{-32M}`$ by the multiplicative Chernoff bound. Union bound over $`4^M`$ choices.

Suppose on this event that all slot matrices for some $U,V$ lie in some $W$ as above. Keep just slots joining two copies of $S$ and iteratively discard vertices of degree below ten. This removes fewer than $`20M`$ edges. The remaining vertex sets $A,B$ on the two sides each have size at least $`M/1024`$, by the maximum degree $d$. There is a subset of slots joining them in which every vertex of either set occurs at least ten times. All their endpoint labels are related, each has at most $`h^{1/4}`$ neighbours, and the relative frequency of a label on either side is at most $`4096/h`$.

### Counting all such witnesses

We bound the probability of any witness of this last kind. Forget the bases and even allow independent assignments of joint labels on $A$ and $B$. This is useful because naively union bounding over all pairs of bases loses too much. Use natural logarithms for this count. Fix $W,A,B$, the subset of slots, and both label frequency distributions $f,g$. Write $H_f,H_g$ for their entropies. Both are at least $`\ln(h/4096)`$. The assignments with these distributions number at most

```math
\exp\bigl(|A|H_f+|B|H_g\bigr),
```

by drawing independent labels according to the specified frequencies.

For a fixed assignment with the stated degree bound on both sets of labels, condition on all left permutations. If the selected slots do not have the required left incidences, discard this case. Otherwise define $`p_z=\sum_{w:H(z,w)\in W}g_w`$. A uniform right endpoint lies in $B$ and has a compatible label with probability at most $`p_z`$. Replacing each right permutation by independent uniform draws costs a factor at most $`e^M`$ per matching for an upper bound, since $`M!/M^M\ge e^{-M}`$. The probability that the assignment works is therefore at most

```math
e^{dM}\prod_{z:f_z>0}p_z^{10|A| f_z}
 \le \exp\left(dM-10|A|(H_f-\tfrac14\ln h)\right) .
```

Indeed $`\sum_{z:f_z>0}p_z\le h^{1/4}`$ by the degree bound on **right** labels. Concavity of the logarithm applied to $`p_z/f_z`$ gives the inequality, with a zero factor immediate. The same bound holds starting on the right with $`|B|,H_g`$. Take the geometric mean of the two **upper bounds**, requiring no independence. For large $h$, both entropies are at least $`(\ln h)/2`$. Multiplying by the number of assignments, the total probability for these fixed data is at most

```math
\exp\left(dM-\tfrac32(|A|H_f+|B|H_g)\right).
```

There are at most $`2^{(d+2)M}`$ choices of vertex sets and slots, $`3^{h^2 L_0}`$ choices for $W$ by padded generators, and $`(M+1)^{2\cdot 3^{2h}}`$ choices of the two frequency lists. Since $`3^{2h}\le\sqrt n`$, the logarithm of this overhead is $`O(M)+o(M)`$. The negative term is $`-\Omega(M\ln h)`$, so the probability tends to zero. Thus some fixed matchings have the expansion property and admit no witness. For these matchings every $U,V$ gives slot matrices spanning dimension greater than $`L_0`$. Equivalently the vector-valued bilinear map of the unmixed products has image span of that dimension on $`U\times V`$, by equality of row and column rank.

## Free recombination

Choose a uniform independent ternary matrix of $`t=\lceil128 n/s\rceil`$ rows on the slot outputs. For any fixed two bases, fix an $`L_0`$-dimensional space in the bilinear image span. On it the recombination is a uniform random $`t\times L_0`$ matrix. If its rank is below $`L_0/2`$, all rows lie in a space of dimension at most $`\lfloor L_0/2\rfloor`$. Enumerating padded generators bounds this probability by $`3^{L_0^2-t L_0/2}`$. For all sufficiently large $n$ we have $`L_0\ge hs/20`$ and $`L_0^2=o(nh)`$. This beats even $`3^{2nh}`$ pairs of bases. Fix a successful matrix. It supplies the claimed simultaneous rank and the rectangle conclusion.

For sufficiently large lengths the observation history is genuinely shared. The [prior wire bound](../bit-shared-transcripts/wires.md#any-fixed-number-of-shared-layers) forces exponentially large fully reached rectangles on the prefix family for a linear-wire bank of fixed depth with cheap gate protocols, regardless of the completed rank. Thus those hypotheses cannot be restored by a shallow linear-wire redesign of these same observations there. This is a separation between powers of observation circuits. The unrestricted-depth construction gives no method of deciding the scalar on their irregular leaves.

## Formal scope

The ternary pivot count in `crossBound` takes the determining pivot set and the transformed exceptional pairs as hypotheses. Formation of those pairs, the encoder, the random matching and mixing arguments, and the print interpretation are hand proofs. The axiom report lists only `propext`, `Classical.choice` and `Quot.sound`. Use Lean 4.19.0 with sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the checkout root.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Cross.lean")
```
