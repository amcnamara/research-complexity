# How many bits must an endpoint address carry?

GEOMETRY · Candidate for [alternative](../../../../../../OBLIGATIONS.md) · 29 December 2026 UTC

**No.** In the [wider placement](../bit-fixed-depth/expanded.md) the index of a diagonal tile has $`\ell`$ bits. At locality two, $`\ell=m+O(\log m)`$ cannot give exact signed correspondence with a fixed projection, fixed depth and $`m\log^{O(1)}m`$ wires. For each fixed AND and OR depth $`d\ge2`$, near-linear wires require

```math
\ell-m=\Omega_d\left(\frac{m}{(\log\log m)^{d-1}}\right).
```

Constants may depend on the exponent and constant in the wire bound. This lower bound holds for arbitrary reassignment within the projection, even with a highly uneven number of possible locations per endpoint. Only unique-sink instances of **one fixed colour** are needed. The requirement on all source-valid instances, including mixed ones, implies this restriction.

With logarithmic extra bits, the lower bound on labeller wires is $`\Omega(m^2)`$ at depth two and

```math
\Omega_d\left(\frac{m^{1+1/(2d-4)}}{(\log m)^{((d-1)^2-2)/(2d-4)}}\right)
```

at depth $`d\ge3`$. It retains the [previous fixed-patch comparison bound](../bit-fixed-depth/placement.md) even when there is a polynomial disjunction of patches. Compiling the disjunction by copying the circuit would lose this conclusion. The proof uses a necessary condition on the individual labeller with an input-dependent choice of which copy would succeed.

## What is supplied and what is charged

The [input](../../../../../../CONTROL.md) is a complete binary description $D$ of two maps $S,P$. Their $2m$ rows each have two $`\max(1,\lceil\log_2 m\rceil)`$-bit names followed by four truth bits, first named pin the low index digit. The rows are in vertex bit order from the most significant bit, names encoded low bit first. Hence $`N=|D|=2m(2\max(1,\lceil\log_2 m\rceil)+4)`$. One literal slot carries each printed input bit. All other wiring, header bits and gate types are fixed by length. Arbitrary branching after the slots is allowed. In particular installing a data-dependent layout at printing time is outside the hypothesis.

Count all incoming gate ports with repetition and output connections in $W$, including coordinate processing, both maps if used, decoding, failed trials, control distribution and every use of a shared value. There is no requirement to compute either map explicitly. Negations can be put on wires for the lower bound. A polynomial-time uniform family would in particular give such a nonuniform family at every length. The restriction therefore rules out uniform generation as well. A print listing predecessors with fixed-width identifiers also has to pay for those wires.

Use the [parent triangulation](../bit-simplex/geometry.md) at width $`\ell`$. For $`M=2^\ell`$ take integer points in $`x,y\ge0,\ x+y\le64M`$, northwest to southeast diagonals. Labels on the base are $1$ through $`x=24M+7`$ inclusive and $2$ thereafter. The remaining boundary above the base has label $0$. A full triangle has labels $0,1,2$, with cyclic counterclockwise order positive. An endpoint is a noninitial vertex incident in exactly one direction of the mutual graph, with sign positive at a sink and negative at a source. Require a bijection preserving signs. The half of the least horizontal coordinate reports the original first bit.

A diagonal tile at index $j$ has southwest corner $`(24M+16j,1+16j)`$ and side $16$. Supplying its index, the two four-bit offsets of a square and one triangle bit costs $`\ell+9`$ bits. Three two-bit labels suffice to test fullness and sign. The projection back to an original vertex is fixed, with no prescribed inverse. Our proof permits even a fixed arbitrary decoder of the address and observed labels. It also works with a list of $`O(2^\ell)`$ candidate triangles anywhere, provided each can be specified by $`\ell+O(1)`$ bits without consulting the instance. Interior labels are unrestricted. The prescribed boundary may be free.

We prove the result for the following more general interface. A rule fixed by length receives a supplied string of $a$ bits. It can ask up to $`q\ge1`$ adaptive questions for vertex labels or individual bits of the print and then return an original vertex or failure. Reports must be sound for **every** string and collectively cover all answers. The rule may use unrestricted computation on the string and its observations. This relaxation is only for a lower bound. The table of the rule is not granted as auxiliary data in a proposed upper bound. The parent corresponds to $`a=\ell+9,\ q=3`$ with a fixed projection. A supplied triangle can be located anywhere within its allowed fibre.

## A positive test for a prescribed target

The [earlier fixed-location test](../bit-fixed-depth/placement.md#a-fixed-location-with-varying-literal-slots) occupied its fixed tile on a **mismatch**. A short witness could just point to a differing bit. We need occupancy on equality and simultaneous exclusion on every one-bit mismatch.

Let $n=m-3$, let $`\pi_s(i)=(i+s)\bmod n`$ be a cyclic shift and write $`(\pi_s X)_i=X_{\pi_s(i)}`$. Choose a colour $b$, a target payload $u$ and data $X,Y$. Each of $u,X,Y$ has length $n$. For a vertex $`(c,H,T,z)`$ define

```math
\begin{aligned}
 S(c,H,T,z)&=(b\land H,\neg H,H,\ \text{if }H\text{ then }(\pi_s z)\oplus Y\oplus u\text{ else }X),\\[0pt]
 P(c,H,T,z)&=(0,T,0,(T\land X_i)_i).
\end{aligned}
```

Each last-field row of $S$ has the two named pins $`H,z_{\pi_s(i)}`$. The two branches are simply different **table entries**. For fixed $u,b$ the printed bits are fixed signed literals of $X,Y$, constants, or control bits of $s$. No data literal changes position when $s$ changes. The fixed wiring restriction is essential here.

Put $`h_X=(0,1,0,X)`$ and $`v_u=(b,0,1,u)`$. We have $`P(0)=0,\ S(0)=h_X\ne0,\ P(h_X)=0`$. Since

```math
P(S(c,H,T,z))=(0,H,0,(H\land X_i)_i),
```

the complete mutual edge set is the two steps

```math
0\longrightarrow h_X\longrightarrow v_{(\pi_s X)\oplus Y\oplus u}.
```

All other vertices are isolated. The unique noninitial endpoint is a sink of colour $b$, equal to $`v_u`$ exactly when $`Y=\pi_s X`$. Every flip of $X$ alone then moves it elsewhere. No restriction of the witness location has entered this argument.

## Freezing the observed questions

Choose $u,s,z$ independently uniformly, fixing $b$, and take $`X=z,\ Y=\pi_s z`$. For each such description choose any successful supplied string. Let $A$ denote that string **together with** the sequence of replies, padded to $2q$ bits with the stopping time determined by the fixed rule. Its range has size at most $`2^{a+2q}`$. The report, and therefore $u$, is determined by $A$. Using base-two entropy,

```math
H(A\mid u,s)=H(A\mid s)-H(u\mid s)\le a+2q-n .\qquad (1)
```

This accounts even for an arbitrary choice among many successful strings. Choose a fixed target $u$ for which the shift-averaged conditional entropy is no larger than (1). For this target we have a single literal substitution valid over all shifts.

For the analysis, replay the rule on the recorded string and replies. This fixes all question locations before the comparison. A one-bit flip of $X$ alone must change at least one reply **on this very list**. If all agreed, induction on the question number would give exactly the same adaptive execution and the now incorrect report $`v_u`$.

Make $q$ parallel copies of the labeller with coordinates fixed by these controls. A print bit can instead be read by one AND per slot with its selector indicator and one OR. The fixed parts of the print cost only a control value. Indicators, address bits, public boundary values and question types may be arbitrary functions of the supplied record in this lower-bound model. For fixed query type one can supply a separate pair of output ports for the labeller and one for a print read, ignoring unused replies. Thus even a variable question type needs no additional logic depth. The resulting comparison has

```math
W'\le O(q(W+N+1)),\qquad b'\le3q,\qquad d'=\max(2,d).
```

For labels only, $`W'\le O(q(W+1))`$. All physical copies and indicator readers are charged. One may give the comparison unrestricted reuse of each original data bit. There is no charge for actually generating all possible records because the comparison lemma permits arbitrary control encodings. This only makes the lower bound stronger. A free, data-dependent choice of a new topology would invalidate that lemma.

The hypotheses of [the supplied comparison](entropy.md) now hold with witness $A$. For a triangle and $`\ell=m+O(\log m)`$, (1) costs $`O(\log m)`$ bits of entropy. In fact at fixed target the projection can be handled by choosing a small fibre by counting if the decoder only uses the supplied location. The joint entropy argument also covers adaptive inspection. The claimed wire bounds for constant-size patches follow immediately. Supplying the old endpoint separately is unnecessary. If it is given to a membership test, it is a fixed parameter at the chosen target and its $m$ bits have to be counted in the total supplied length.

## A stronger address bound at near-linear size

We sharpen the [restriction estimate](entropy.md) using a **monochromatic subcube partition**. The gain comes from the number of gates per input in the auxiliary test. Use only the terminal path argument of that proof here. This part does not require its criticality estimate.

Assume $`W\le m\log^C m`$ and $`q\le\log^K m`$ up to constants, for fixed $C,K$. Then for some fixed $`B\ge1`$ the comparison has $`W'=O(n\log^B n)`$ and $`b'=O(\log^K n)`$. Write $d$ for its depth. Mark every output as before and every gate above level one and below level $d$ with more than

```math
T=\lceil\log^{B+4}(2n)\rceil
```

input ports. Record the **whole tuple** $R$ of first controlling ports at these marked gates, in fixed topological order, including null symbols. Given the witness, this costs at most

```math
\rho=(b'+W'/T)\log_2(W'+1)
=O\left(\log^{K+1}n+n/\log^3 n\right)
```

bits of entropy. We distinguish this logarithm of a range size from a rounded physical code length.

For matched $z$ call a direction stable if its paired flip keeps this entire record unchanged when the witness and shift are held fixed. Let $J$ count stable directions at this input. Every stable direction must be covered by an ordered pair of terminal paths below the same unmarked predecessor, by the [common predecessor argument](entropy.md#accounting-for-changes). At level $`l\ge2`$ a gate of arity $`r\le T`$ has at most $`rT^{l-2}`$ terminal paths. Summing the squares over this level costs at most $`W'T^{2l-3}`$. The terminals contribute $O(W')$. Thus the integrated cost of at most $16$ per pair and division by $n$ shifts give

```math
\mathbb E_{s,z} J
\le O_d\left(\frac{W'}n\, T^{\max(0,2d-5)}\right)
\le \log^{O_{d,B}(1)}n
```

in expectation. There is no factor for the number of witnesses or the number of records. Most of the information about $z$ cannot be represented by these stable directions.

### The auxiliary predicate and its cells

Fix the shift, witness and a possible record $r$. On a variable matched word $x$ test equality of the whole tuple to $r$. As in the proof for a single level, **one conjunction** of required child values tests every first-port or null condition. Because all children in that conjunction have level at most $d-1$, the predicate has depth at most $d$. Taking the conjunction directly across all levels avoids an additional layer. The witness-dependent control values are constants here.

**External published input.** [Impagliazzo, Matthews and Paturi, SODA 2012, Theorem 1.2](https://doi.org/10.1137/1.9781611973099.77), [author copy, pp. 2–4](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoMatthewsPaturi_2012_soda.pdf#page=2), [arXiv:1107.3127, Theorem 1.2 and Section 2](https://arxiv.org/pdf/1107.3127#page=3). Use only this structural consequence. For an alternating layered depth $d$ Boolean circuit with $n$ inputs, at most $cn$ gates per layer, input negations and description length $S$, there exists a partition into constant-valued subcubes of cardinality at most

```math
\mathrm{poly}(n)\, S\,2^{n(1-\mu)},\qquad
\mu\ge\frac{1}{(C_0(\log_2 c+d\log_2 d))^{d-1}}
```

for an absolute constant $`C_0`$ and $`c\ge2`$. The bound on the expected number in the theorem suffices for existence. One can use total gates for $cn$ here as well. The cells are restrictions fixing individual variables, with the remaining positions independent. A bound merely on correlation would not give this property.

For clarity, the layered normalization must preserve the **near-linear gate count**. Compute both polarities of each gate by De Morgan duals. Flatten adjacent like connectives by reaching through them to the first unlike gates or literals, deduplicating each input list. The gates still number $O(W')$ although this auxiliary wiring can now be quadratic. With one root, all reverse paths to each connective have the same parity. Put each gate at its longest reverse distance from the root. Fill gaps by alternating unary gates. For each source share its entire chain of copies towards the root, tapping the appropriate layer for each use. Input literals can similarly supply every needed layer. This costs $`O_d(W'+n)`$ gates, with no increase in depth and only polynomial description length. A shallower test can be padded at its root. No such extra connections have been taken for free inside the labeller or the path count.

It follows that $`c=O_d(1+W'/n)`$ suffices. For the near-linear sizes here, after absorbing the additive $`O(\log n)`$ from the polynomial prefactor, every test admits a partition into at most $`2^{n-\Delta}`$ cells with a common

```math
\Delta=\Omega_d\left(\frac{n}{(1+\log_2(2+W'/n))^{d-1}}\right).
```

Fix one such partition for every triple. No uniform advice or partition information is required by a labeller.

### Decoding the matched word

At $z$ choose the partition for the actual $s,A,R$ and the cell containing $z$. Its predicate value is one, so every free coordinate of the cell is a stable direction. Knowing the cell fixes all other bits of $z$. Denote the cell number by $I$. Given $s,A,R,I$, at most the dimension of that cell in bits of entropy remains. The chain rule, the record bound and uniformity of $z$ give

```math
\begin{aligned}
n=H(z\mid s)
&\le H(A\mid s)+H(R\mid A,s)+H(I\mid R,A,s)+H(z\mid I,R,A,s)\\[0pt]
&\le H(A\mid s)+\rho+n-\Delta+\mathbb E J .
\end{aligned}
```

Here $u$ is fixed as selected after (1). Neither the selector nor the record needs to be constant on the cell. The predicate being partitioned **holds their values fixed**. By the two error estimates, $`\rho+\mathbb E J=o(\Delta)`$. Consequently

```math
a+2q-n\ \ge\ H(A\mid s)\ \ge\ (1-o(1))\Delta .
```

Substituting $`a=\ell+O(1)`$ proves the announced extra length, even with polylogarithmically many adaptive observations. If the comparison has only $O(n)$ wires, the same partition step forces linear extra length. The open construction question is whether $`\ell=O(m)`$ suffices under the one-slot constraint. The parent upper bound has a polylogarithmic factor in its address length.

## If the observation budget grows

In the opposite direction fix $`a=m+O(\log m)`$ and $`W=O(m\log^C m)`$. Write $`C'=\max(C,1)`$. Allow a variable $q$ of adaptive label and print queries. The explicit [comparison inequality (3)](entropy.md#accounting-for-changes) retained the output count. If $`W'\ge n^2`$ the wiring estimate already forces $`q=\Omega(n/\log^{C'}n)`$. Otherwise $`\log W'=O(\log n)`$, $`H(A\mid s)=O(q+\log n)`$ and $`b'\le3q`$. If the transcript and output terms take half the budget then $`q=\Omega_d(n/\log^d n)`$. Otherwise the fixed-patch wire bound applies to $W'$ with constants independent of $q$. Therefore for fixed $`d\ge3`$,

```math
q=\Omega_d\left(\frac{m^{1/(2d-4)}}{
(\log m)^{C'+((d-1)^2-2)/(2d-4)}}\right).
```

At depth two the conclusion is $`q=\Omega(m/\log^{\max(2,C')}m)`$. These are necessary observations for **sound and covering reports from the short string** under the stated interface. A polynomial-time procedure reading the entire description can exceed these budgets.

See [geometry, prior work and replay](scales.md) for the precise distinction between addresses and free coordinates, the signed boundary and the remaining gap.
