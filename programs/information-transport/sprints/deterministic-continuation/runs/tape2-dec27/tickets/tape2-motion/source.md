# Six endings on a prefix with many different data bits

**MOTION · source for the access test.** The last 126 bits give six fixed choices. Each prefix accepts three, and changing just the preceding bit exchanges the YES and NO columns. The YES tables attain the exact threshold. The same experiment supplies many disjoint earlier intervals of high projection entropy. This latter property will charge work even if the machine has copied the input. A machine promised only the twelve entries per seed could instead remember the preceding bit and test the ending.

Take binary logarithms, $`N=2^n`$, $`L=\lceil\log S\rceil`$ and an integer threshold with

```math
256n\lceil\log n\rceil\le S,\qquad SL=o(N).
```

All claims hold for sufficiently large $n$ along any such schedule, including $`S=n^2`$ and $`S=\lfloor N^\mu\rfloor`$ for fixed $`0\lt\mu\lt1`$. The input is the whole truth table in increasing binary address order. Binary AND, binary OR and unary NOT cost one each. Inputs, fan-out and the output wire are free. Free or unit-cost constants give the same decision here. Propagate constants away for a nonconstant function. A constant itself costs at most one under these conventions.

## A projection source

Use the following variation of the [two-level construction](https://github.com/amcnamara/research-complexity/blob/1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md). A short list of binary linear maps replaces its inner polynomial. This permits a common parameter choice up to exponential thresholds. Put $`d=n-8`$ and set

```math
\begin{aligned}
k&=\left\lfloor\left(\frac{SL}{2^{20}n}\right)^{1/3}\right\rfloor,\quad
a=2^{\lceil\log(8nk/L)\rceil},\quad b=2^{\lceil\log(8kL)\rceil},\quad q=2^{\lceil\log k\rceil},\\[0pt]
f&=\log a,\qquad j=\log q,\qquad t=ab,\qquad K=\lfloor k/16\rfloor,\qquad h=\lfloor Kt/2\rfloor .
\end{aligned}
```

Here $`k\to\infty`$, $`64nk^2\le t\lt256nk^2`$, $`tq\le SL/2048`$, $`h=\Theta(SL)`$ and $`t=o(2^d)`$. Also $`f=L/3+(2/3)\log(n/L)+O(1)`$, hence $`L/4\le f\le L`$ eventually since $`\log n\le L`$ and $`L\le n`$. We use $`S\ge128nL`$ eventually, by monotonicity of $`s/(\log s+1)`$ at and above the lower endpoint.

Split a $d$-bit address $x$ into a high word $u$ and two low fields $i,p$ of widths $f$ and $`\log b`$. Read $u$ in consecutive $f$-bit coefficients, padding with zeros, of a polynomial over a field of size $a$ in a fixed binary basis. Let $`v_u(i)`$ be its value at $i$. Choose $b$ binary linear maps $`H_p`$ from $f$ bits to $j$ bits so that each pair of distinct vectors collides for at most $`4b/k`$ choices of $p$.

Indeed take independent uniform binary matrices. For one pair the collision count $C$ has $`\mathbb E[2^C]=(1+1/q)^b\le e^{b/k}`$. Its probability of exceeding $`4b/k`$ is at most $`\exp(-(4\ln 2-1)b/k)`$. The union over fewer than $`2^{2f}`$ pairs costs less than one. Fix any successful list before sampling the data.

For independent uniform seed bits $`U_{i,p,r}`$, with $r$ a $j$-bit word, form

```math
D_U(x)=U_{i,p,H_p(v_u(i))}.
```

A chunk consists of the $t$ consecutive addresses for one $u$. Two chunks share at most $`5t/k`$ seed coordinates. The outer polynomials coincide on at most a fraction $`n/(fa)\le 1/(2k)`$ of field points by the root bound. At each remaining point apply the collision bound. Each chunk has $t$ distinct coordinates internally. Thus **every** set of $K$ chunks sees at least $`Kt-\binom K2 5t/k\ge h`$ distinct coordinates. A prescribed pattern there has probability at most $`2^{-h}`$. All coordinates and the choice of chunks here refer to the positions, without conditioning on a trajectory.

### Gate budget

* Horner evaluation needs at most $`n/f`$ stages. One field multiplication uses at most $`f^2`$ bit products and $`2f^2`$ XORs for coefficient summation and fixed linear reduction. One XOR takes four gates. Including addition, $`14f^2`$ per stage suffices, for a total at most $`14nL`$.
* Hardwire every matrix and select the required output by decoding $p$. The cost is $`O(bfj+bj+\log b)=O(kL^3)=o(S)`$ since $`k\le S^{1/3}`$. The basis and matrices are parts of the inner circuit.
* For the $`tq`$-bit lookup let $l$ be the largest power of two at most $`L/2`$. Generate all equality indicators on the low $`\log l`$ address bits and on the rest by prefix trees with shared input negations. Each tree on $m$ leaves uses fewer than $`2m`$ ANDs. Precompute all subset ORs of the $l$ low indicators for at most $`2^l`$ gates and one zero. Select the prescribed subset for each high address by wiring, mask by that high indicator and OR the results. The cost is at most $`4tq/l+2l+2^l+O(L)\le S/128+o(S)`$.

In particular $`D_U`$ costs less than $`S/2`$. There is room for the following initial tests of $`O(n)`$ gates. Neither a description of the maps nor the seed is supplied to the machine.

## Reaching the exact threshold

Use seven low address bits in the order $`r_1,r_2,z,v_3,v_2,v_1,v_0`$, a high selector $e$ and the intervening $d$ bits $x$. Start with the following function.

* At $`e=1`$ return $`D_U(x)`$ except at the all-ones $x$, where the value is $`v_0\lor v_1`$.
* At $`e=0`$ return $`r_1`$.

Apply the [one-gate substitutions of MERGE](https://github.com/amcnamara/research-complexity/blob/11fba9bad1800d4c3825651c90aeaca160e35d01/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input). Each precomposition substitutes at one input of a minimum circuit with unrestricted sharing. Its cost can increase by at most one. Starting from $`r_1\lor F(x)`$ at $`e=0`$ with $F$ initially false, substitute $`r_1\gets r_1\lor r_2`$. Append the literals of a point test in $x$ by the following substitutions.

* For a positive literal use $`r_2\gets r_2\land x_i`$.
* For a negative literal substitute at $`r_2`$ three times, first negation, then OR with $`x_i`$, then negation. The net effect replaces the old input by $`\neg(\neg r_2\lor x_i)`$.

Finally substitute one for $`r_2`$. The disjunction now includes that point test. The entire sequence preserves the other half and ignores $z$. The cost-one constant convention also works. By disjoining any subset of the point tests, the endpoints realize $`2^{2^d}`$ different functions, distinguished on $`e=r_1=0`$. An upper bound on the log count of all YES words is

```math
Z=\left\lceil\log\big((n+S+2)(3(n+S+2)^2)^S\big)\right\rceil=O(SL)=o(2^d)
```

by padding with unused gates and naming both predecessor slots. On some sequence the first cost above $S$ has a predecessor of cost exactly $S$. Choose such a predecessor for each seed before choosing any machine, breaking ties in a fixed order. This is existential and gives no efficient sampling guarantee.

## The common endings

Permute the four $v$ inputs. The last 128 entries now use the OR on any pair $P$ from $`\{0,1,2,3\}`$. They have unchanged minimum cost $S$, since the permutation is invertible. All earlier entries are identical for a given seed. Index the final block from 0. Its first value is zero and the next is $`\beta_P=\mathbf 1[0\in P]`$. Let $`s_P`$ be entries 2 through 127. These six strings are distinct by looking at the four singleton inputs with $`z=1`$. Let $`p_{\beta}(U)`$ be the common table through entry 0 of that block followed by the bit $`\beta`$.

| Prefix | 01 | 02 | 03 | 12 | 13 | 23 |
|---|---|---|---|---|---|---|
| $`p_0(U)`$ | NO | NO | NO | YES | YES | YES |
| $`p_1(U)`$ | YES | YES | YES | NO | NO | NO |

Column names denote the pair $P$ giving $`s_P`$. A mismatched prefix changes **one position** of the corresponding YES table. It now depends on $z$, since its mate at $`z=1`$ is unchanged. Restricting to $`z=1`$ retains the old nonconstant function, whose minimum is still $S$ because adding an ignored input cannot save gates by constant propagation. The restriction removes at least one gate reading $z$ in any putative size-at-most-$S$ circuit, a contradiction. Every NO in the table follows at the same threshold.

At the cut after $`N-126`$ advances there are

```math
B=2^{d-1}/t=N/(512t)
```

designated disjoint chunks from $`e=1`$ and the first half of $x$ in address order. Each data bit is repeated 128 times, so a physical chunk has length $`128t`$. The $K$-chunk guarantee still holds. Neither the arbitrary filler on $`e=0`$ nor the last block is counted as fresh data. In particular $`B/K\to\infty`$. Sampling $U$ uniformly and either fixing $`\beta`$ or choosing it independently gives both the fixed suffixes and the needed source law.

The two rows by themselves have a one-bit summary. On this promise one can retain the last 127 bits in fixed control. Charging movement therefore requires correctness on inputs outside this comparison. The projection and gate estimates are hand deductions. Priority is open.

## Finite checks

Run `python3 -B source.py` in this directory. For eight inputs and threshold two the high selector masks the chosen OR. Enumerating all 690 tables at cost at most two with free constants gives the same twelve decisions, including all six rejections. This checks the gadget at a small threshold. It uses no large projection source. Separate tests exhaust all 256 substitution endpoints on three data bits and check the integer parameter margins at five large example sizes. They do not enumerate the asymptotic circuits or certify minimum cost there.
