# Four occurrences suffice and three are impossible

**Candidate for the simulation obligation.** There is a polynomial-time constructible family with $`N=\Theta(n^3)`$ variables, each occurring **exactly four times**, and $4N/3$ distinct clauses each on exactly three distinct variables. There is a degree-at-most-15 binary integer Nullstellensatz identity of $`O(n^4)`$ bits. The minimum unary mass at arbitrary degree is $`2^{\Theta(n)}`$. Both statements charge all the input bits of the transformed formula, including copies, relay bits, split bits, enforcers and padding.

The occurrence bound is optimal for this clause convention. In any collection of $t$ clauses there are $3t$ incidences. With occurrence at most three the collection has at least $t$ distinct variables. By Hall's theorem every clause can choose its own variable and they can be set independently to satisfy their chosen clauses. This argument does not apply if smaller clauses are allowed.

Start at the split formula of [split.md](split.md) at `f77a99d1d9875b277c90ed14b034949909bc30ad`, using the direct variant. In particular the lower bound there applies to *any* real identity after identifying or fixing variables, provided the surviving sources still force split violations. First reduce occurrence, then prove the binary upper bound on **all** assignments.

## Relays and exactly three literals

Copy only parity coordinates. For a coordinate $x$ with $`d\le336`$ occurrences introduce a leaf $`p_j`$ for occurrence $j and relays $`r_0=x,r_1,\ldots,r_d`$. Replace that occurrence by its leaf with the original sign. Give each triple the directed implications

```math
r_{j-1}\longrightarrow p_j\longrightarrow r_j\longrightarrow r_{j-1}.
\qquad (4)
```

Each implication $`u\to v`$ uses its own new $t,a,b,c,d'$ and clause $`\neg u\lor v\lor\neg t`$. Force $t$ by the following six clauses, the enforcer of [Berman, Karpinski and Scott, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3).

```math
\begin{array}{lll}
(t\lor a\lor\neg b)&(a\lor b\lor\neg c)&(b\lor c\lor\neg d')\\[0pt]
(b\lor c\lor d')&(t\lor\neg a\lor\neg d')&(t\lor\neg a\lor d')
\end{array}
```

With $t=0$ the last two force $a=0$, then the first two force $b=c=0$ and the other two disagree. Setting all five new bits to one works whenever the implication holds. Every triangle forces its vertices equal, and consistent copies have this common completion.

An internal relay occurs in two triangles, hence four clauses. An end relay occurs twice and a leaf three times including its original use. A split bit or original pad occurs twice. In each enforcer the occurrence counts including the padded implication are $4,4,4,3,4$ in the stated order. Each clause is distinct. In particular a transformed split clause has a parity leaf used for just that occurrence, and its other literals are separate from that leaf's enforcers.

For each missing occurrence of any current variable $x$ take five fresh bits $a,b,c,d,e$. Add $`x\lor a\lor b`$. From the five fresh bits omit one of $a,b$ and one of $c,d,e$ in all six ways and use each remaining triple as a positive clause. This increases the old degree by one. Each of $a,b$ has three further uses, and each of $c,d,e$ has four. Setting all fresh bits to one works for either value of $x$. This achieves exact regularity with linear overhead.

## Projection of arbitrary replacement proofs

Identify the relays and leaves of each coordinate with it. Keep all split bits and original pads, and set every enforcer and regularizing bit to one. The new auxiliary clauses become satisfied identically, and every remaining clause becomes its original split clause. Therefore a refined violation in any purported identity becomes zero or a single refinement. This includes terms testing inconsistent copies or any combination of private variables. Substitution and merging increase neither mass, support nor degree, and preserve integrality.

In particular (3) of [the split proof](split.md) still holds for the **whole** final CNF, with $`q=\lfloor n/8\rfloor`$, $B=1682$ and $`A=2^{\lfloor n/2\rfloor}`$. Every integer identity has $`L\ge S`$, giving the lower bound. This implication uses the split proof's random restriction only **after** projecting the four-occurrence formula. No pinning probability for a forced bit is assumed.

## Repair on inconsistent copies

A directed edge violation $u(1-v)$ has a constant list of at most 17 positive units at degree seven. Use $u(1-v)t$ and all 16 assignments with $u=1,v=t=0$ and arbitrary $a,b,c,d'$. Each latter assignment extends an enforcer violation by the preceding argument.

For three cyclically consecutive vertices $u,v,w$ of (4) use

```math
u-v=u(1-v)-v(1-w)(1-u)-w(1-u)v . \qquad (5)
```

Indeed the last two products sum to $v(1-u)$. Thus a signed difference costs at most 51 units of width at most eight, with no assumption on the edge bits or any enforcer assignment. For $`r_0-p_j`$, telescope the differences $`r_{i-1}-r_i`$ for $`i\lt j`$ and then $`r_{j-1}-p_j`$. Each intermediate difference uses the negative of (5) on the closing edge, and the last one uses (5) on the opening edge. A complemented literal reverses the sign.

Apply this correction **before** expanding the split word into its first-zero terms. For a lifted word $U$ of length $`w\ge4`$ each of its parity positions occurs in precisely one of its split clauses. Write $U'$ for the word using the corresponding leaves. If $`b_i`$ denotes the required literal on the representative and $`c_i`$ the same literal on its leaf, then

```math
U=U'+\sum_{i=1}^w
\left(\prod_{j\lt i}c_j\right)(b_i-c_i)\left(\prod_{j\gt i}b_j\right). \qquad (6)
```

The first term uses the split proof's partition on $U'$, with width at most $2w-3$. The corrections use at most $`w-1+8\le15`$ variables. No other parity position uses the corrected variable's path. For $w=2$ expand the two pad patterns first and apply (6) separately on each resulting triple, leaving the pad unchanged. These corrections need at most ten bits.

Weight the resulting lists by the original signed binary coefficients. Equation (6) is a pointwise equality on all assignments, so using any split order for the word gives the same represented function. The unmerged term count is $`O(n^3)`$ since $`w\le8`$ and every path has bounded length. Each source and its literals use $`O(\log n)`$ bits. Coefficients require $O(n)$ bits each even after merging, their unmerged magnitudes at most $`2^n`$, giving $`O(n^4)`$ total proof bits and unary mass at most $`O(n^3 2^n)`$. The formula takes $`O(n^3\log n)`$ indexed bits. Enumerate the incidences, triples and truth tables in polynomial time in $n$.

The statement holds with formal twins. Complement expansion on these upper lists costs at most $`2^{15}`$ per term counting side equations and preserves degree by multilinear uniqueness. Boolean and complement side equations vanish on evaluation for arbitrary competing degrees. Nothing requires expanding such a high-degree competitor syntactically.

## Verification and source boundaries

[Four.lean](Four.lean) proves the enforcer implication, the all-true filling on equal inputs, the two cases of the edge realization, (5) and the general product telescope (6). The first four print no axioms. The telescope uses `propext` and `Quot.sound`. [four.py](four.py) checks 384 local edge assignments, all 262,144 assignments to a triangle including all three enforcers, and the exact signed expansion of each cyclic difference. It checks a whole small identity of mixed signs by full multilinear expansion of 44,512 terms on 3,264 variables, including source containment. For the cut construction at $n=1$ the regular CNF has 198,576 variables and 264,768 clauses. The script checks exact occurrence, distinct clauses and the full projection on this example, and evaluates the correction telescopes on seeded assignments. The general construction, application to every identity and asymptotics are hand arguments. Run from here.

```sh
python3 -B four.py
file="$PWD/Four.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

The bounded-occurrence comparison starts from [Tovey's satisfiability result](https://doi.org/10.1016/0166-218X(84)90081-7) and the implication cycle reviewed by [Berman, Karpinski and Scott, Theorem 3](https://people.maths.ox.ac.uk/scott/Papers/restricted3sat.pdf#page=5). A satisfiability reduction alone would leave the signed binary proof on inconsistent copies unaccounted for. Here the chain of overlapping triangles gives differences of bounded degree and the common completion provides an exact projection. The degree-three obstruction in [the opening UNARY example](../ge-unary/degree.md) at `134f9727602d705d7be97948a4ea90c0eaad2802` has a linear-mass proof at degree four. The lower bound here has no degree cap. The binary upper bound here is at degree 15, leaving open whether degree three itself suffices for such a binary upper bound with an all-degree unary obstruction.
