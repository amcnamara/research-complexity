# A structural ceiling from the binary proof

**Candidate upper bound on unrestricted real mass.** Count the literal occurrences once for each signed binary digit of each integer coefficient. For any exact proof with $S$ terms and this count $T$, there is a rational proof with absolute mass at most

```math
 S\,2^{\sqrt{2T}}.
 \qquad (1)
```

There is no claim of polynomial support, small degree or integrality of the replacement. The cost also admits a version weighted by bit position. When all terms have bounded width and the coefficients are signed powers of two, a lower bound of $`2^{\Omega(n)}`$ on **minimum real mass** with $S$ polynomial in $n$ forces $`\Omega(n^2)`$ terms and $`\Omega(n^3)`$ coefficient bits in such a proof. Thus a bounded-incidence implementation of this type can approach a square-root exponent in the number of inputs, but cannot exceed that order. The conclusion is independent of the graph used in the links.

## Cut a proof at every binary position

Use a single integer equality $`\sum_{t=1}^S a_t W_t=1`$ on the whole cube, with each $`W_t`$ a violation with arbitrary added literals, width $`w_t`$. Retain repeated terms if desired. For $`i\ge1`$ reduce each coefficient into a signed interval of radius $`2^{i-1}`$ modulo $`2^i`$, calling the result $`r_{it}`$. Either tie convention works and must be fixed before seeing the assignment. Set

```math
 P_i=\sum_t r_{it} W_t,\qquad
 \rho_{it}=2^{-i}|r_{it}|,\qquad
 T_i=\sum_t w_t\rho_{it}.
```

Every value of $`P_i`$ is one modulo $`2^i`$, and so has magnitude at least one. Let $`e_i`$ be the number of essential variables of $`P_i`$, meaning those with a flip changing the value somewhere. A variable essential at this cut must be in terms with total normalized weight $`\sum_{t:x\in W_t}\rho_{it}\ge1`$. A flip witnessing essentiality changes the integer value by at least $`2^i`$, while each incident cube changes by at most one in absolute value. Sum over essential variables. This gives $`e_i\le T_i`$, even when variables are reused across arbitrarily distant layers.

Tabulate $`1/P_i`$ on the $`e_i`$ essential bits. Multiply the reduced identity for $`P_i`$ by this table, written as a sum over the complete cells of those bits. Each term is still a legal refinement or zero, and the sum is identically one. Therefore

```math
 L_{\mathbb R}\le 2^{e_i}\sum_t|r_{it}|
 \le S\,2^{i-1+e_i}.
 \qquad (2)
```

Compare [the earlier modular control](../ge-synth/modular.md) at `ed26680a21ba3e934504adf667f4a8c3116521d6`. Positive remainders there give a cover with slack. Here the table corrects **all** nonunit values, using rationals of either sign and allowing a degree increase of $`e_i`$.

## Two costs forced by a large lower bound

Choose any expansion $`a_t=\sum_{j\in J_t}\sigma_{tj}2^j`$ with signs in $`\{-1,1\}`$ and $`J_t`$ a finite multiset of nonnegative digit positions. For each cut use the low digits as an available representative. Minimum absolute residues give

```math
 \rho_{it}\le \sum_{j\in J_t,\,j\lt i}2^{j-i}.
```

A digit at $j$ thus costs at most one in sum over $i$ and at most $j+2$ in sum weighted by $i$, by geometric summation. Put

```math
 T=\sum_t w_t |J_t|,\qquad
 B=\sum_t w_t\sum_{j\in J_t}(j+2).
```

If $`L_{\mathbb R}\gt S2^{h-1}`$ for some positive integer $h$, (2) gives $`e_i\ge h-i+1`$ through $i=h$. Consequently

```math
 \frac{h(h+1)}2\le\sum_{i=1}^h e_i\le T,\qquad
 \frac{h(h+1)(h+2)}6\le\sum_{i=1}^h i e_i\le B.
 \qquad (3)
```

Use $`h=\lceil\log_2(L_{\mathbb R}/S)\rceil`$ when positive to obtain (1) and also the exponent $`(6B)^{1/3}`$. For one signed power per coefficient, $T$ counts literal occurrences and $B$ charges width times the bit length of the magnitude plus one per literal. The conclusions in the opening follow. For $N$ variables, bounded occurrences **in the proof** and a constant number of signed powers per coefficient, $T=O(N)$. With nonempty cubes also $S=O(N)$. An occurrence bound only on the input clauses suffices if this proof uses each bare clause at most a constant number of times with no further literals.

## Two controls

**Count links.** Suppose each link imbalance is a signed sum of bare violations with coefficients of magnitude at most two. List magnitude-two contributions twice. Weight the main links by $`2^{i-1}`$ and the terminal link by $`2^n`$. Use residues retaining the sign at ties. In the chain of [the signed transfer](transfer.md), for $`1\le i\le n`$ the reduced function is exactly

```math
 P_i=1+2^i(n-C_i)
```

by telescoping through link $i$. The $2n$ activities of this layer are all essential. After two-bit parity the count is $`e_i=4n`$ regardless of the routing cost. For $`i\gt n`$ the function is one. Thus there is a quadratic total of essential variables across the cuts, even if one were to find a smaller local implementation. More generally, with disjoint layers (2) requires linearly many essential bits on each of linearly many early layers to get an exponential real lower bound and polynomial support. This explains a separate obstruction to thinning the activity lists.

**Dense digits.** Take $h$ disjoint triples $(x,u,v)$, with clauses giving the unit violation $x$ and, for example, a clause $`x\vee u\vee v`$ to include the other variables. Include two contradictory unit clauses on one further variable, contributing their usual sum of one. Per triple add to this proof

```math
 a(xu+x(1-u)+xv+x(1-v))-2ax,\qquad
 a=\sum_{j=0}^{h-1}4^j .
```

This adds zero on distinct legal columns. For even $`4\le i\le2h`$ the centered residue of $a$ is $`(2^i-1)/3`$, strictly between $`2^i/4`$ and $`2^i/2`$. The centered residue of $-2a$ then makes the reduced block equal $`2^i x`$. All $h$ variables of type $x$ are essential on $h-1$ cuts. Even after merging identical columns the list has linear support and literal occurrences, but the sum of essential counts is quadratic. This refutes dropping the digit charge from that intermediate estimate. The example has a two-unit proof, so it says nothing against a better upper bound using a different proof.

## Checks

[Digits.lean](Digits.lean) checks the modular gap, the normalized charge per flip, both finite geometric identities with their remainders and the two sums in (3). All five theorems print `propext`, `Classical.choice` and `Quot.sound`. The table expansion and global double counting are hand proofs. [digits.py](digits.py) tests all integers from minus 1024 to 1024 through cut 24, both digit costs, and the dense control through 64 digit pairs. It also verifies table correction on all inputs of small count chains with offset one, two activities per layer, two-bit parity and all local mismatch patterns. The three instances have 16, 256 and 4096 inputs respectively.

```sh
python3 -B digits.py
file="$PWD/Digits.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
