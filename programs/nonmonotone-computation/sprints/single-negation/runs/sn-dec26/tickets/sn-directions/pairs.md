# Fifteen pairs of coordinates suffice

The [separator lower bound](transfer.md) uses very little of the common-vector requirement. This note also fixes what it means to test a direction against a guard on a face. The [single-guard comparison](guard.md) is separate.

## Convention

Let $`W=\{x:H(x,0)=0,\ H(x,1)=1\}`$ and let $Z$ be the zero set of a single positive vector $T$. For a set $S$ of free coordinates define the word

```math
r_S(x)=(x\setminus S)\cup(Z(x)\cap S).
```

All bits outside $S$ are pinned to their values at $x$. The signals on the free positions are the corresponding outputs of the **same** vector evaluated at $x$. There is no input specifying $S$ to that vector. The guard on a face is obtained by pinning its other inputs. Evaluating its positive dual at the free signals gives $`\neg G(r_S(x))`$. Thus the actual guard passes precisely when

```math
G(r_S(x))=G(x)\quad\text{for every }x\in W .
\qquad (8)
```

This quantifies over all assignments of the pinned positions. It compares the original output on each face with one substitution on that face, including all uses of the same negation.

For the **two cofactor guards** $`H(\cdot,0),H(\cdot,1)`$, the joint test is just $`r_S(x)\in W`$ on every pivot. Both give total increasing answers. As $S$ ranges over all sets the images at $x$ form the entire interval from $`x\cap Z(x)`$ to $`x\cup Z(x)`$. Order convexity therefore gives exactly (1) of [the transfer](transfer.md). This fact does not require any special form of the vector.

**One-coordinate control.** For any $H$ of size $h$, take $`T_i(x)=H(x\cup\{i\},0)`$. With only $i$ free, this keeps a present bit and inserts an absent bit exactly when the upper word remains pivotal. Its price is at most $`nh`$ jointly. It passes for every compatible guard by comparability of the two words.

## Two-coordinate obstruction

For (3) of [the transfer](transfer.md), require the common vector to pass just the two cofactor guards on the following free pairs. Other coordinates, including the data and witnesses, can be pinned in all ways.

| Side | Pairs |
|---|---|
| Left | $`ab,ac,bc,ja,jb,jc,ia`$ |
| Right | $`rw,rt,wt,ir,iw,it,pr,pi`$ |

Every such vector still yields a positive separator on the original data by (4). In particular the lower bound (6) of [the connected example](lower.md) holds even for this list. To see the forcing locally, use roles $`e,m,a,b,c`$ with edges $`em,ma,ab,bc,ca`$. On the left substitute $`i,j,a,b,c`$, on the right $`p,i,r,w,t`$. Use the same witness slices as in the projection proof.

1. At each column $`ab,ac,bc,ma`$, moving the two displayed tags cannot lose both. On the left, the exact positive code still requires a nontip left tag. On the right, there must still be a right tag. The same retention applies to $em$ on the right.
2. Suppose singleton $a$ includes $m$ in its zero set. Testing $`mb,mc`$ at this singleton precludes $b,c$ respectively since neither is adjacent to $m$. Order reversal from the columns then forces both singletons $b,c$ to include $a$ in their zero sets.
3. The column $bc$ must retain an endpoint. Hence one of $b,c$ includes the other in its zero set. At that singleton test $ac$ or $ab$ respectively. This adds both other triangle tags, forbidden. Therefore singleton $a$ excludes $m$.
4. The column $ma$ now forces $a$ at singleton $m$. Testing $ea$ there precludes $e$. This is the needed exclusion on the left. On the right the column $em$ must therefore retain $m$.

This is [Transfer.lean](Transfer.lean), `forcePairs` and `projectionPairs`. Every test moves exactly two coordinates, with unchanged values permitted. Individual faces pose no computational difficulty. The price comes from imposing the same positive signals across the faces.

If the outputs being tested are generated from some other paid direction vector by the [single-coordinate insertion and deletion formulas](https://github.com/amcnamara/research-complexity/blob/3fbb560106a30db5990720d68f526938f4c76ab6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-shared-wire/pivots.md#one-output-and-one-wire), count the resulting signals. Their joint size is at most the auxiliary cost plus $`2nh+2n`$. Thus a polynomial auxiliary budget still fails on the hard family. A separate choice for each face is outside this test.
