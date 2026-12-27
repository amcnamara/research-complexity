# What a logarithmic deficit can encode

**Candidate for COMPOSITION.** In the [two-circuit statement](https://github.com/amcnamara/research-complexity/blob/a701adc2855f0d1a76e435a808f984e7c8104618/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations) put $`d=m-1-a-b`$. Let $`D=n+m+c+1`$, counting every label and every positive binary gate. On the output side a total code is a positive encoder containing the raw bits, followed on **independent** ports $z$ by $`A(z)\lor(B(z)\land\neg[2|z|\ge r])`$ with positive $`A\le B`$. It must be increasing everywhere and correct after encoding. Charge the encoder, all $r$ ports, the threshold, the NOT and both branches. All costs are nonuniform, with fan-out and wires free and no depth bound.

For $`d=\lceil\log_2 m\rceil`$ the input representation has an equivalent description in terms of **a partially specified band of logarithmically many layers**. Its middle decisions allow arbitrary ordinary verifiers with a quadratic logarithmic number of witness bits. This is an equivalence of *presentations of the raw target*. The total code being sought may ignore the entire presentation.

## The band description

Take a positive map $`z=E(x)`$ on $n$ raw bits with $\ell$ output coordinates. Choose integers $`0\le k\le k+w\lt\ell`$. The partial bit $h$ on $\ell$ independent coordinates has these specifications.

* At $`|z|\le k`$ prescribe a positive circuit $L(z)$. At $`|z|\ge k+w+1`$ prescribe a possibly different positive circuit $H(z)$. Both are total circuits.
* In the intervening $w$ layers use two ordinary Boolean verifiers $`C_+(z,u),C_-(z,v)`$. The existence of an accepting witness on the indicated side prescribes one or zero respectively. Both cannot occur. Neither may occur.
* The prescriptions are increasing on their domain. No specified one is contained in a specified zero. Every $`E(x)`$ has a prescription, and that bit is the target $f(x)$.

Use a size parameter $`N\ge4`$ at least the sum of $n$, $\ell$, the two witness lengths and all circuit sizes. Count binary AND, OR and unary NOT, including input negations. For a fixed constant $K$ put $`w\le K\lceil\log_2 N\rceil`$ and give each verifier at most $`K\lceil\log_2 N\rceil^2`$ witness bits. Polynomial comparisons allow fixed exponents depending on $K$. The verifiers need no monotonicity, even on their witness inputs. Witnesses express existence. They are never inputs to the final circuit.

**Equivalence.** Every instance in the [statement](https://github.com/amcnamara/research-complexity/blob/a701adc2855f0d1a76e435a808f984e7c8104618/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md) with logarithmic deficit has a band presentation at polynomial cost. Conversely any band presentation above can be encoded with that exact deficit at polynomial cost. The raw inputs and output are unchanged in both directions. Thus a universal polynomial total-code bound for either description is equivalent to the same assertion for the other, with the original quantifier over all redesigns. This includes cases with $w$ growing and unknown values off the code image.

## From short proofs to the band

Take $`\ell=m`$, $`k=a`$, $`w=d`$ and use the left test bank $P$ as the map. The right bank can be enlarged to the dual $`Q(y)=\overline{P(\bar y)}`$ by dualizing the positive gates. This contains the original right answers on the complementary argument. Set $`L=U`$ and $`H=V^*`$, where $`V^*(z)=1-V(\bar z)`$ is an equally cheap positive circuit. A bar denotes mathematical complementation. No complementary raw input is made available.

At $`|z|=a+j`$, $`1\le j\le d`$, the two verifiers check

```math
\exists I\subseteq z,\quad |I|=j,\quad U(z\setminus I)=1,
\qquad
\exists J\subseteq\bar z,\quad |J|=d+1-j,\quad V(\bar z\setminus J)=1.
\qquad (1)
```

Indeed any shorter support can be padded to the respective budget inside the available set. A list of at most $d$ indices costs $`d\lceil\log_2(m+1)\rceil`$ bits with zero for blanks. Validate distinct nonzero entries, presence, range and length, mask the coordinates by equality tests, then run the specified circuit. Binary gates for all comparisons and masks cost at most $`O((m+d+1)^3)`$ beyond the supplied gates, including the input complements. At zero deficit there is no middle call.

Every prescribed one of weight below $`m-b`$ contains a short left proof. Every prescribed zero of weight above $a$ has a short right proof in its complement. A fall not entirely in one exterior would give a disjoint pair of proofs. This includes a conflict at the very same word. The exterior circuits are themselves increasing. On the image, short proofs give the prescribed answer inside the band. Below it a true input forces $U$ and a false input precludes $U$ by intersection. Above it use the dual argument. Small $m$ and constant answers are included.

## From a band to short proofs

Here is a finite budget calculation. Use two groups of auxiliary labels of lengths $p,q$, in addition to the $\ell$ core labels and two flags. Fix $`g\ge1`$ and $`u\ge1`$ with $`gu`$ at least each witness length and set $`J=2^u`$. Suppose integers $`d,m`$ satisfy

```math
d\ge w+2g,\qquad
m\ge \ell+2+2g(J-1)+d+w . \qquad (2)
```

Choose $`D_L,D_R\ge g`$ summing to $`d-w`$. Allocate $`p+q=m-\ell-2`$, $`p\ge g(J-1)+D_L+w`$ and $`q\ge g(J-1)+D_R+w`$. The budgets are

```math
a=k+1+p-D_L,\qquad
b=k'+1+q-D_R,\qquad k'=\ell-k-w-1 . \qquad (3)
```

Their sum is exactly $`m-1-d`$, and each is at least two. To achieve the requested deficit take $`u=\lceil\log_2 N\rceil`$, $`g=Ku`$ for integer $`K\ge1`$ rounded up if necessary, $`d=(4K+4)u`$, $`m=2^d`$. These satisfy (2) since $`\ell\le 2^u`$ and $`u\ge2`$. In particular $`m\le(2N)^{4K+4}`$. This padding charges **all** labels, including unused capacity.

**Tests.** The left outputs are the core $`E(x)`$, flags

```math
s=L(z)\lor[|z|\ge k+1],\qquad
t=H(z)\land[|z|\ge k+w+1],
```

then $p$ ones and $q$ zeros. Use the dual of this entire bank on the right. Every prescribed one has $s$ present. Every prescribed zero has $t$ on the right. A high one has both flags on the left and a low zero both flags on the right.

**Left accepting circuit.** Require flag $s$. Accept with $t$ immediately. Otherwise allow the disjunction of the following tests, without testing absence of $t$.

1. Require $L$ of the supplied core labels and a fixed $`p-D_L`$ left auxiliary labels. These alone with flag $s$ leave room for at most $k$ core labels.
2. For $`1\le j\le w`$ require at least $`k+j`$ core labels, at least $`p-D_L-j`$ left auxiliary labels, at least $`J-1`$ in each of $g$ disjoint blocks of $J$ such labels, and a positive simulation of $`C_+`$ for this layer. **Also require** a fixed set of $`p-D_L-j-g(J-1)`$ auxiliary labels outside those blocks. Its size lies between zero and $`p-gJ`$.

For a short accepting set in the second case, summing the lower bounds with the flag gives exactly $a$. It has exactly $`k+j`$ core labels, exactly $`J-1`$ per block and exactly the specified filler. No additional label can help. All distinct labels are counted once, regardless of how often a subcircuit uses them.

The missing label in each block supplies $u$ bits. For index $i$ the AND of all other labels detects omission of $i$ on these exact words. OR the corresponding indicators for each value of each bit to obtain both polarities. On the core of weight $`k+j`$, the complement of bit $i$ is the predicate that at least $`k+j`$ **other** core bits are present. Propagate both polarities through the ordinary verifier by De Morgan, exchanging wires at a NOT. This is positive throughout. All tests may have arbitrary values on words failing an exact count. They cannot cause a false short acceptance through that case.

**Right accepting circuit.** Interchange $s,t$, replace $`k,p,D_L`$ by $`k',q,D_R`$, use the right auxiliary group and use $`H^*`$ in the exterior case. At right core weight $`k'+j`$ use $`C_-(\bar z',v)`$ for the supplied core $`z'`$, swapping the two simulated polarities of each core bit. The corresponding original weight is $`k+w+1-j`$. The right simulation is positive as well.

**Global intersection.** A disjoint pair of short accepting sets cannot take either both-flag alternative, since the other side has its mandatory flag. Otherwise their core parts $S,T$ certify a prescribed one at $S$ and zero at $`\bar T`$. Disjointness would imply $`S\subseteq\bar T`$. This contradicts the domain order condition, even for two words never output by $E$. The auxiliary labels of the two halves need no mutual consistency for this argument.

**Coverage.** The two exceptional exterior cases use the flags. A low one uses its core and the fixed left auxiliary labels with $s$. A high zero uses the dual construction. At a middle word take the enabled core on the correct side, encode an accepting witness by omitting one label in each block, include the stated filler and its mandatory flag. All required auxiliary labels are enabled. The count in (3) is exact, so all images are covered.

**Cost.** A binary prefix table up to any threshold on $r$ wires uses at most $`2r^2`$ gates. Even separate other-bit tables for every core coordinate cost $`O(\ell^3)`$ per layer. Both sets of omission indicators and their bit decoders cost $`O(gJ^2+guJ)`$ by direct AND and OR. Propagation through a verifier costs at most twice its binary size. Replicating these resources separately per layer and side, computing flags and both test banks, and paying for the $m$ labels gives total size at most

```math
O\big(n+m+(w+1)(N+m^3)\big). \qquad (4)
```

No proof tree is materialized. The identities and gates use only the physical DAGs. In particular this transformation does not assume an efficient method of finding any witness.

For any resulting total-code guarantee the final ports are independent, as required in the statement. The flags and indices above are features of the **input representation**. They make no assertion that a switched expression on those features would remain increasing on inconsistent words.

## Dropped premise and checks

Consider $`m=6,d=3,a=b=1`$, $`P(x)=(x,0,1,0,0,0)`$ on one raw bit, with the dual right bank. Use $`U(z)=z_1\lor z_2`$ and $`V(z)=z_1\lor z_3`$. Every short proof enabled anywhere on its own side of the image is the singleton $`\{1\}`$. Thus all **enabled** pairs intersect, and the represented function is $x$. Off the image, $`\{2\}`$ and $`\{3\}`$ are disjoint short proofs. The former forces a one below the zero prescribed at the complement of the latter. No increasing function on these labels meets both prescriptions. A complete redesign computing $x$ is free of this difficulty. This tests the global step in the transfer.

[Band.lean](Band.lean) checks the budget identity, tight count for each case and each block, positive recovery of the missing literal and missing block index, and the passage from domain order to global intersection after the two flag alternatives. The six reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. [band.py](band.py) evaluates positive gates for three core bits, using one witness bit per side. It gives each verifier spurious accepting rows on all wrong layers. It checks all order-compatible partial tables with a one-layer middle starting at weight two and a two-layer middle starting at weight one. There are 111 and 544 tables, including 91 and 524 with holes. The global comparison uses all 454,656 and 4,456,448 independent label words, by testing the upward closures against complementary words. Coverage uses 741 and 2,984 prescribed inputs. The dropped-premise example gives 32 conflicts. The general circuit construction, resource estimates and asymptotic implications are hand arguments.
