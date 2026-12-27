# Ordinary decisions and total extensions

Fix the [original model](https://github.com/amcnamara/research-complexity/blob/a701adc2855f0d1a76e435a808f984e7c8104618/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations) at $`d=\lceil\log_2 m\rceil`$. Put $`D=n+m+c+1`$. We allow polynomial changes of size with a fixed exponent and work with nonuniform DAGs. Ordinary circuits pay for unary NOT as well as binary AND and OR. Positive circuits have no NOT. For the total-code requirement we charge every independent port, the positive encoder containing the raw bits, the majority, its NOT and both positive branches. Output correctness is exact.

## Which ordinary decision is needed?

Consider pairs of arbitrary ordinary verifiers on $p$ bits, each using at most $`K\lceil\log_2 N\rceil^2`$ witness bits. Take $`N\ge4`$ at least the sum of $p$, both witness lengths and both circuit sizes. At each argument at most one side has an accepting witness. A separator is one on the left set and zero on the right, with free values elsewhere. **Total pairs** cover every argument. Write $T$ for the assertion of polynomial ordinary separator size for total pairs, and $P$ for that assertion for all such disjoint pairs, for each fixed $K$. The letter $P$ here names the disjoint-pair assertion. There is no uniform time claim.

For the proof presentation distinguish two decision tasks.

* Decide the bit on every **raw** input.
* On the full **label** space separate the two sets

```math
Y=\{z:\exists S\subseteq z,\ |S|\le a,\ U(S)=1\},
\qquad Z=\{z:\exists T'\subseteq\bar z,\ |T'|\le b,\ V(T')=1\}.
\qquad (7)
```

The second task uses all forced answers, whether enabled at an input or not. The sets are disjoint by global intersection.

**Claim.** A universal polynomial ordinary circuit bound for the raw task is equivalent to $T$. A universal polynomial ordinary circuit bound for (7) is equivalent to $P$. The one-layer reductions from verifier pairs already suffice for necessity. In particular the **requested total-code guarantee implies $T$**, even with completely redesigned tests and branches. Requiring agreement with (7) after redesign would imply $P$. We have no implication from free redesign to that extra agreement.

**Sufficiency for each ordinary task.** Apply the [band description](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-short-proofs-to-the-band) on $m$ labels. At low weights both verifiers use the ordinary value of $U$ and at high weights the value of $`V^*`$, taking opposite outcomes as appropriate. In between use (1). These are disjoint on the entire cube. They include every answer in (7). For example a high word containing a short left support cannot have $`V(\bar z)=1`$ since $`|\bar z|\le b`$. At a low word use the symmetric argument. On middle layers (1) is exact. All circuits have size polynomial in $D$ and each witness uses at most $`d\lceil\log_2(m+1)\rceil`$ bits. Thus $P$ suffices for (7). Precompose the pair with the left tests on the raw inputs. It is total by coverage and $`Q(\bar x)\subseteq\overline{P_{\rm left}(x)}`$, so $T$ suffices for the raw task.

**Necessity.** For any pair on $`p\ge1`$ bits prescribe a partial bit on $`2p`$ independent bits. Set it to zero below weight $p$ and one above weight $p$. At weight $p$ use the original pair on the first $p$ positions, ignoring the rest. This is increasing on its domain, since different words at weight $p$ are incomparable. In [the converse](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs) use $`k=p-1,w=1,L=0,H=1`$.

* For a total pair, use the identity as the raw map. Every word is defined. Any ordinary raw decision for the resulting proof presentation also decides this weight-$p$ function. Any total code gives such a circuit by composition. Only **after** obtaining the ordinary circuit, evaluate it at $`(x,\bar x)`$ using $p$ paid NOTs. This decides the original pair.
* For a partial pair take the raw map constant at the zero word, which is defined. To query (7) substitute the entire left test vector of that construction evaluated on an arbitrary core word $z$ in place of the constant core. Call this positive vector $`W(z)`$. It begins with $z$ and computes both flags and the auxiliary constants. The coverage proof there applies to every prescribed $z$, irrespective of the raw map. Hence $`W(z)\in Y`$ on prescribed ones and $`W(z)\in Z`$ on prescribed zeros. Now substitute $`z=(x,\bar x)`$ with the same paid cost in the ordinary circuit. This separates the original pair.

The empty argument length is constant. The second reduction has a **constant raw bit** even for entirely arbitrary disjoint verifier pairs. Thus the particular route through all forced labels has a stronger input specification. No separation in optimal costs is inferred.

**One-layer converse with positive gates.** Given an ordinary separator of size $s$ for the pair, simulate it on the first $p$ coordinates of the independent word, using for each negative literal the threshold $p$ on the other $`2p-1`$ positions. These values are exact at weight $p$. Propagate both polarities at at most twice the binary cost. Gate the result with weight at least $p$ and accept unconditionally above $p$. This is a positive extension of size $`O(s+p^3)`$, yielding a total code with the same order of cost by using an extra positive output port as both branches and paying for majority. Thus on the single-layer family used in each reduction, ordinary separators exactly control positive extension up to polynomial cost. There are no free complements on the raw cube.

## Exact scope of retaining all forced answers

For either of the following resources the universal polynomial bound for (7) is equivalent to the same bound for **extending arbitrary partial bands** as in [the band description](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#the-band-description), with no raw restriction. The resources are a positive circuit or a total code with the input word as its systematic part. Here a code must produce every prescribed answer after encoding, and be increasing on its full independent port cube.

In one direction use the constant raw map and $W$ above, now with the two flags for the actual exteriors and any permitted width. A prescribed point always exists at weight zero. In fact this direction preserves costs both ways for the constructed instance. Given an increasing extension $F$ on the core, on all label words with flags $s,t$ use $`s\land(t\lor F(z))`$. A short left support supplies $s$ and either $t$ or a prescribed one below $z$. A short right support in the complement excludes $t$ and either excludes $s$ or gives a prescribed zero above $z$. Extra labels can be carried as spare inputs by the projection below, and the flags combined with both branches. In recovering the core extension from a label separator, precomposition preserves systematic inputs since the first coordinates of $W$ are the core word itself. In the other direction use the band from the proof presentation. Its prescriptions include (7), as above.

More explicitly, for a **fixed** proof presentation any increasing separator $G$ of (7) can be changed to agree with the entire associated band at low and high weights by replacing it by

```math
\big(G(z)\land(U(z)\lor[|z|\ge a+1])\big)\lor
\big(V^*(z)\land[|z|\ge a+d+1]\big).
\qquad (8)
```

At low weights $`U\le G`$, at high weights $`G\le V^*`$ and middle prescriptions are already met. The cost is $`O(c+m^2+1)`$ additional gates. For a total code for $G$, do (8) on both branches using the systematic ports for $z$. Branch order and full-cube increase persist because (8) is positive in the old output and the new tests. The majority stays unchanged.

A positive separator for (7) immediately gives a raw total code by evaluating it on the left tests and exposing one positive port. For a total code for (7) precompose its encoder with the left tests. To carry the additional raw inputs, use the [positive projection](https://github.com/amcnamara/research-complexity/blob/32534ef1588b275e82f3b41349632ecb02f92cbe/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/traces.md#one-unweighted-majority) with the old ports as counted groups and only the raw inputs as spares. Thus even for this resource the implication to the raw task retains the required majority on all ports. An ordinary separator alone may fail to be increasing, so these substitutions give no such result from ordinary separation.

## Another necessary consequence of free redesign

Suppose a universal polynomial raw total-code bound holds. Let $h$ be increasing on $p$ bits with a **total pair** of the above size. Assume $`h(0)=0`$ and all words of weight greater than $`t\le K\lceil\log_2 N\rceil`$ have value one. Then $h$ has **polynomial positive** size in $N$.

Indeed form $`H(x,y)=h(x)\lor h(y)`$ on two independent blocks. At zero it vanishes and above weight $`2t`$ it is one. For the middle give a left witness choosing a block and its left certificate, or a right witness giving the right certificates for both. This only doubles the length bound up to an extra bit. Use the identity map and $`k=0,w=2t`$ in the band reduction when $`t\lt p`$. When $`t\ge p`$ the entire truth table has polynomial length in $N$ and its positive DNF suffices. One may assume $`t\ge0`$. The resulting code for $H$ composes to a circuit with one NOT.

Apply the two-copy restriction of Cruz as in [Thompson, Lemma 5, pp. 3–4](https://zenodo.org/records/25165298/files/Negation_Bounds_for_CLIQUE_via_Edge_Packing.pdf#page=3) and [COMPOSITION (12)](https://github.com/amcnamara/research-complexity/blob/9086e4f01d840df456a786448f59cff54aa477cb/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/gap.md#a-lower-bound-against-every-redesign). Write $G$ for the positive input of the NOT. If $`G(a,0)=1`$ for some losing $a$, then $`G(a,y)=1`$ everywhere, so freeze the NOT output at zero on this restriction to obtain $h(y)$. Otherwise on $`(x,0)`$ freeze it at one. This is exact at every loss and dominates the old output at every win. Either choice gives a positive circuit without adding a binary gate. By duality the symmetric edge of the cube is included. This uses the same extraction once. For a general band with lower boundary $k$, the two-copy OR may vary from weight $`k+1`$ through $`2(k+w)`$. The width in this argument then need not be logarithmic.
