# Width forced by the wiring and the image of one map

**Candidate obstruction.** In the [two-copy question](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5`, locality two requires

```math
  n\ge \frac52 m-O(m/\log m),\qquad
  N\ge 10m\log_2 m-O(m)
       \ge \left(\frac52-O(1/\log m)\right)L .                  \qquad (1)
```

Here $`m,n`$ count bits of a vertex and $`L,N`$ count **all printed bits** of the two descriptions. Neither extra copies, complemented copies, unrestricted stretch, nor dropping the matching condition lets a literal projection reach $`(2+o(1))m`$. This is a cost of a class of transformations of explicit representations.

## Exact hypotheses and generalization

Use the [source and mutual edge conventions](../../../../../../CONTROL.md). Each old map $`S,P`$ on $m$ bits has $K$ named inputs per output, each new map $`F,G`$ on $n$ bits has $J$. These are fixed constants with $`K\ge2,J\ge1`$. Use two arrays of fixed records per description, including ignored arguments. All source tests can use full arity with sorted distinct zero-based names. The field widths are $`\ell=\lceil\log_2m\rceil`$ and $`w=\lceil\log_2n\rceil`$, also allowing fixed extra high padding of bounded size. There are $`O_K(1),O_J(1)`$ further bits per record, respectively, and at most logarithmic fixed headers. The full lengths are

```math
         L=2Km\log_2m+O_K(m),\qquad N=2Jn\log_2n+O_J(n).
```

For each $m$ fix the layout including $n$ and every output bit's dependence in advance. Each bit is constant or a signed copy of a single old printed bit. Repetitions and omissions are unrestricted. We require a well-formed target on every input in the tests. There is no assumption on how to find the layout or any time bound on its generation.

It suffices that on valid **acyclic inputs with only blue endpoints and paths of length at most two** the following hold.

1. The target with valid source zero is exactly a directed subdivision of the old graph, together with isolates. Use an injective embedding preserving zero and colours, with internally disjoint simple replacement paths that have no embedded vertices inside them. The embedding may vary with the description.
2. At each old width the total number $T$ of crossing edges is common to all these inputs.

The two required count formulas both have this property, since the old signed imbalance is zero. They give $`T=2^m`$ and $`T=3\cdot2^{m-2}`$ for $`m\ge3`$. The same proof works with only a common total. The general bound is

```math
                  Jn\ \ge\ (2K+1)m-O_{K,J}(m/\log m).          \qquad (2)
```

We prove (2) in three steps. With compulsory use of every name bit in each map one can skip the second step entirely.

## Step 1. Force many heads while leaving the names free

Use two coordinates $`q,b`$ with $q$ the colour. On them set

```math
        S(q,b)=(\neg q,q),\qquad P(q,b)=(b,0).
```

Copy every other bit in both maps. Each suffix gives a path $`00\to10\to01`$ and an isolate $11$. This is a valid source instance. Each path forces at least two crossings by the embedded colours. Thus $`T\ge 2^{m-1}`$.

Now set $S$ constantly to one fixed nonzero blue word and $P$ constantly to zero. The only edge starts at zero. The table bits can be fixed **independently of every name**. Let

```math
           k=\lfloor\log_2(m/(2K))\rfloor,\qquad R=2^k .
```

In each map and record let the argument in column $a$, numbered from zero, range in $`[aR,(a+1)R)`$. All names are sorted and distinct within each record. The $k$ low digits of each name are independent. There are $2Kmk$ free positions. Fix everything else.

For every setting the image of $F$ has size at least $T$, since distinct mutual edges have distinct heads. If $F$ reads $s$ different coordinates in that print, at most $`2^s`$ different outputs are possible. Thus **every setting needs $`s\ge m-1`$**. With the prescribed counts only this one-edge family is needed for the image test.

## Step 2. Force occurrences even with unlimited reuse

We count which of the free **positions** occur in $F$. To justify this count we change the fixed tables and high name bits in separate comparisons. This is legitimate because the placement of each literal is common to all prints of this width. The method refines [the earlier address control](../bit-linear-subdivision/control.md) at `dd920eac518286780f7b67a218f8b4541a422786`. Here two arbitrary low digits on distinct output coordinates can be compared directly, without requiring a common column, map, or digit index.

### A comparison with just two changing positions

Reserve $`q,t,b,f`$. Choose two old output coordinates $`i,j`$ outside them with $`i\ne j`$. At each choose either old map, any one of its $K$ columns and any digit $`d\lt k`$ of that name. Use $`R\ge32`$ and let $`W=[R,2R)`$. For each choice select its own pair of helper coordinates $`u,v`$ in $W$, where bit $d$ of $u$ is zero and $`v=u+2^d`$. The pairs are disjoint and avoid all six named coordinates. Indeed each digit partitions $W$ into $`R/2`$ disjoint pairs and at most eight coordinates have to be avoided.

The selected name chooses $u$ or $v$ according to that one changing bit. For column $a$, put $a$ dummy arguments below $W$ and $`K-1-a`$ above it in sorted order. This is possible for all sufficiently large $m$. The table copies only the selected entry. At the same output coordinate in the other map copy the coordinate itself. The helper outputs in $S$ set $u$ to zero and $v$ to $t$. In $P$ they copy themselves. Set $`S_f=x_i\oplus x_j`$ and $`P_f=f`$, where $`x_i,x_j`$ denote the two stored inputs. Finally use the following rules, resetting all unused outputs in both maps to zero.

```math
\begin{aligned}
      S_t&=t,& P_t&=t\land f,\\[0pt]
      S_q&=t\land\neg q,& P_q&=t\land b,\\[0pt]
      S_b&=\neg t\lor q,& P_b&=0.
\end{aligned}
```

These are simultaneous truth tables on at most two effective inputs. In each four-way comparison **only the chosen digits change**.

On a mutual pair the tags agree by $`S_t`$. Each helper, selected output and flag agrees at both ends because one direction copies it. In that order the other directions force their values uniquely. At $`t=0`$ these fields are zero, and $`(q,b)`$ gives only $`00\to01`$ from the zero word. Also $`P(0)=0`$. At $`t=1`$ the helpers store zero and one, so the flag is exactly the XOR of the two changing bits. The predecessor tag requires this flag. A mismatch then gives exactly the additional path $`00\to10\to01`$ on $`(q,b)`$. Agreement gives no additional edge. All endpoints are blue.

### What a common successor implies

On the two diagonal inputs, both changing bits zero or both one, **all** $T$ crossings lie on the source path. On a mismatch the detached path uses at least two of them, so the source path has at most $`T-2`$.

Suppose both positions are missing from the entire successor print and their sets of predecessor records are disjoint. The diagonal targets have the same $F$. Taking the records of $G$ carrying the first position from the all-one diagonal and all other records from the all-zero diagonal realizes exactly one mismatch. This remains true with any number of copies or sign changes.

Take the shorter of the two diagonal source paths. Its arrivals form a common initial segment of the orbit of zero under $F$. At each arrival **both** diagonal predecessors return the preceding word. Selecting any whole predecessor records between them still returns that word. Thus the full shorter segment survives, already accounting for all $T$ crossings. This contradicts the mismatch. It does not matter whether the shorter terminal remains terminal. See also the pinned [segment lemmas](../bit-linear-subdivision/Segments.lean), especially `records` and `mix`.

### Charging the missing positions

Exclude the four reserved coordinates for now. Let $h$ of the remaining free positions be absent from $F$. One old output coordinate has at most $2Kk$ such positions. By the comparison, every ordered pair from different coordinates must occur jointly in some predecessor record. One record of length $`C=Jw+O_J(1)`$ accounts for at most $`C^2`$ ordered pairs, regardless of how many records share a position. Therefore

```math
        h^2\le 2Kkh+nC^2,\qquad h\le 2Kk+\lceil\sqrt n\rceil C .
```

All four excluded coordinates together cost at most $8Kk$ positions. At most $`O_J(n)`$ distinct additional digits can be carried exclusively in non-name positions of $F$. Let $D$ be the number of different free digits actually present in **name fields** of $F$. We have

```math
        2Kmk-D\le 10Kk+\lceil\sqrt n\rceil C+O_J(n).           \qquad (3)
```

The predecessor is used to prove this one-sided estimate. A symmetric estimate is unnecessary. When each free digit is compulsory in $F$, only the non-name cost is needed.

## Step 3. One adversarial setting, including repeated digits

Embedding forces $`n\ge m`$. We can restrict to $`n\le(2K+1)m`$ since larger widths already satisfy (2). Then $`w=\log_2m+O_{K,J}(1)`$, $`w-k=O_{K,J}(1)`$ and $`D\ge2Kmk-O_{K,J}(m)`$.

Return to the one-edge tests of Step 1. Apply [the simultaneous address lemma](names.md) to the $Jn$ name fields of $F$. All free digits there are still independent at the source. Constants include all fixed bits of the test. Even allowing arbitrary reuse, some one setting gives

```math
        m-1\le s\le Jn-\frac{D}{w}+\frac{8\cdot2^w}{w}+w .      \qquad (4)
```

Counting all codes here is safe even for ignored positions. The guarantee of a legal print applies to every allowed setting. Use $`2^w=O(n)`$ in (4) to get (2). For $`K=J=2`$ the full print includes **two** maps of $n$ records with two names of width $w$ each. Substitution in the length formulas gives (1). For any larger $n$ the same print lower bound follows by monotonicity or simply counting the compulsory fields.

## Checks and limitations

[control.py](control.py) compares the actual tables and wiring on 576, 1,296 and 4,096 prints at old locality two, three and four. It varies direction, column and digit independently. Some selected coordinates also lie in the helper block. It checks each changed bit position and compares all 1,024 possible tails on the ten live coordinates against the specified edges, with all other coordinates verified to be reset. These smaller fixtures select the helper pairs explicitly.

[Capacity.lean](Capacity.lean) proves the finite ordered-pair bound from common records, its square-root consequence, the injection of mutual edges into the observation words, and the integer inequality combining (3) and (4). In `budget` use $`E=2Kmk-D`$ and $`A=8\cdot2^w+w^2`$. The first three proofs report `propext`, `Classical.choice` and `Quot.sound`. The fourth reports `propext` and `Quot.sound`. The full joint assignment bound for literal fields is in [Fields.lean](Fields.lean). The graph construction, application of the segment facts to the prints and asymptotic estimates remain hand arguments.

The common crossing total and embedded colours are used explicitly. All of the source answers in these tests are blue. No such storage cost is imposed by telescoping the signed count alone. A transformation allowed to examine the wiring before choosing its layout, or to compute arbitrary new bits, lies outside the proof. A separator need not construct any subdivision.
