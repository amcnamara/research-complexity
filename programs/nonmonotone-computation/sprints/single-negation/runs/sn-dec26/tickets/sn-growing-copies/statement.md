# A growing disjunction with a short-proof deficit

**COMPOSITION · statement for review.** All circuits are exact nonuniform DAGs. Count each physical binary AND, binary OR and unary NOT once, including input negations. Inputs, constants, wires, depth and fan-out are free. A positive circuit uses no NOT. Write $`S_0(f)`$ for minimum positive cost allowing arbitrary redesign.

## Hypothesis

Let $f$ be an increasing bit on the full $n$-cube. For an integer $`r\ge2`$ use the OR of $r$ copies on disjoint blocks of $n$ bits. Words are sets of their one positions. Suppose there are two positive banks $P,Q$ with $m$ outputs each and two positive circuits $U,V$ on $m$ labels. Bound all their gates jointly by $c$. Every test may read all $`rn`$ raw bits. For nonnegative integer budgets $a,b$ and deficit $d$ require

```math
a+b+1+d=m,\qquad Q(\bar x)\subseteq\overline{P(x)} .
```

A short left proof is a set $I$ of at most $a$ distinct labels with $`U(I)=1`$. A short right proof is a set $J$ of at most $b$ with $`V(J)=1`$. Every left proof must intersect every right proof, including away from the image. For every true input some left proof is in $`P(x)`$. For every false input some right proof is in $`Q(\bar x)`$.

The question also supplies a circuit of size $s$ with at most one NOT computing $f$. It asks for one polynomial in $`rn+s+m+c+1`$ bounding $`S_0(f)`$ when

```math
0\le d\le\lceil\log_2 m\rceil,\qquad
r=1+\lceil\sqrt{d+1}\rceil .
\qquad (1)
```

## Bound for any number of copies

Under the proof hypothesis alone, put $`h=\lfloor d/r\rfloor`$. Then

```math
S_0(f)\le c+(h+1)(c+2m^2+3)\sum_{i=0}^h\binom{m}{i}.
\qquad (2)
```

This gives a polynomial for any fixed upper bound on $`d/r`$. For (1) it gives an exponent of order at most $`1+\sqrt d`$. The proof uses successive false inputs, with one restriction devoted to each end of the range of possible proof lengths. The growing exponent is a limitation of this estimate.

## Equivalent hypotheses at the prescribed number of copies

For nonconstant $f$ the following three presentations have polynomially related prices.

1. The proof system above with (1), allowing mixed tests.
2. Such a system with (1), each nonconstant test reading a single block and $Q$ the dual of $P$. The proof circuits may still mix all labels.
3. A system of sparse positive maps with one **joint** pair of ordinary verifiers, as specified below.

For 1 and 2 take the price $`rn+m+c+1`$. For 3 take a size bound $`N\ge4`$ and put $`q=\lceil\sqrt{\log_2 N}\rceil`$. Fix an integer $`K\ge1`$. Use $q$ positive maps, one per independent $n$-bit block. Each map sends zero to zero and outputs either a word of weight at most $`Kq`$ or the full word. Its length exceeds $`Kq`$. A full word certifies that copy is true. On tuples of sparse words two ordinary circuits prescribe one and zero by existence of a witness, at most $`Kq^4`$ bits for each side **for the entire tuple**. No prescribed one may lie below a prescribed zero. Holes are allowed. Every all-sparse image tuple receives the disjunction of the $q$ answers. Charge against $N$ the sum of raw input lengths, map output lengths, witness lengths and all gates. No agreement is required among the maps.

The conversions may change all gates, labels, the deficit and the number of copies, retaining $f$ and its $n$ input positions. They obey (1) whenever returning to a proof system. From 1 one obtains 3 for an absolute $K$. Conversely any fixed $K$ works, with one polynomial independent of $q$. No conversion uses the extra one-NOT source. Keeping that source and charging $s$ in each version therefore preserves the equivalence of the questions about positive deletion. Constants cost zero.

**Status.** Neither the bound (2) nor the change of presentation settles the requested unrestricted polynomial estimate at (1).
