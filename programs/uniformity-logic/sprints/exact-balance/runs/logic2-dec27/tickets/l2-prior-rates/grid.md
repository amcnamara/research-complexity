# Published replacements for the growing grid

PRIOR · [Decision](../../../../../../OBLIGATIONS.md) · Conditional transfer · [Pinned bit claim](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md) · [Pinned fraction target](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#start-with-uniform-mixed-totals)

**Two substeps transfer.** A published binary Toeplitz family gives the masked windows exactly. Taking binary indices instead removes the restriction $`2\epsilon\lt1`$ from the seed budget. A published simulation theorem also suffices for the variable number of heads if applied to one padded language. Both uses still require the short unary loader and a common onset for the resulting bit tests. Neither gives the deterministic gap procedure. This is an applicability calculation, with the local compilation premises stated below. Independent review of the parents is separate.

## What the procedure receives

Use the [literal CLOCK format](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Put $`R=r+1`$. A valid description $e$ of $k$ bits lists unary counts and every read, write and movement field in every row. The population is all $`2^r`$ words on the first tape. All other tapes start blank and all heads start at zero. Let $p$ be the fraction with some legal accepting path by joint tick $`H=2^a`$, including time zero and tick $H$. Multiple paths on one word give one success.

* The bit procedure $`B_\eta`$ receives $`(1^r,e)`$. For fixed rational $`\eta\gt0`$, at the one deadline $`D_\eta(r)=2^{\lfloor(1+\eta)\log_2 R\rfloor}`$, it gives zero at fractions at most $`1/3`$, one at fractions at least $`2/3`$, either in between. It must do this for every sufficiently large $r$ simultaneously on all valid $`k\le\eta\log_2 R`$ descriptions.
* The fraction procedure $`F_\epsilon`$ receives $`(1^r,1^a,e)`$ with field separators. It gives a dyadic within $`R^{-\epsilon}`$ of $p$ simultaneously on all $`k\le\epsilon\log_2 R`$, $`1\le H\le R^{1+\epsilon}`$ at every sufficiently large $r$.

Each uses one deterministic machine with a common $`2^{O(R)}`$ time bound paying for input, setup, every invocation and readout. There is no graph assumption in either statement. The population calculation uses uniform strings. The deterministic procedure never draws one.

## Exactly which sampler?

[Ermon, Gomes, Sabharwal and Selman, UAI 2013, §3.3 Proposition 2](https://ai.stanford.edu/~ermon/papers/LPCount.pdf#page=3) state pairwise independence for a uniformly random rectangular binary Toeplitz matrix plus a uniform independent offset. [Maity, Mazumdar and Pal, UAI 2020 supplement, Construction 2, Proposition 3](https://www.auai.org/uai2020/proceedings/177_supp.pdf#page=8) give a direct proof and the random-bit count. Only this distributional assertion is needed. With $r$ output bits, $m$ input bits, independent strings $x,y$ of lengths $r$ and $`r+m-1`$, define

```math
 A_{tj}=y_{t+m-1-j},\qquad h(z)=Az+x\quad\text{over }\mathbb F_2,
 \qquad 0\le t\lt r,\quad 0\le j\lt m.
```

The first row and first column together use each bit of $y$ once, counting their intersection once. The diagonal rule then determines all other entries. For distinct fixed arguments the two outputs are independent uniform words, even if $`m\lt r`$.

1. Set $`m=M`$ and evaluate at the unit vector at position $`M-1-j`$. Output bit $t$ is $`x_t\oplus y_{t+j}`$, exactly the [reported sample](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md). The theorem covers overlapping windows. Its independence assertion concerns indices, so collisions of words need no correction.
2. For $`q=2^{\lceil\epsilon\log_2 R\rceil+2}`$ and $`M=2q^2`$, instead let $`m=\log_2 M`$ and use the $`m`$-bit expansions of $`0,\ldots,M-1`$. The same theorem now needs $`2r+m-1`$ bits. This fits in $`L=4R`$ eventually for **every fixed** $`\epsilon\gt0`$. Unused suffixes weight every seed equally. The query table knows $M$ from $q$ and recovers $`r=L/4-1`$ from input length, with no new field for $m$.

One fixed tape program can copy $x$ as the accumulator. For each set index bit, scan the corresponding length-$`r`$ segment of $y$ while updating the accumulator modulo two. Skip at most $`m-1`$ bits before a scan. Rewinds use marked origins. For a word this costs $`O((r+m+1)(m+1))`$ head movements on data tapes, with at most polylogarithmic counter overhead for fixed $`\epsilon`$. No random access, field setup or table of sample words is needed.

There is also a direct non-Toeplitz option. [Thorup, v9, (16) and Theorem 3.5](https://arxiv.org/pdf/1504.06804v9#page=13) proves strong universality of the multiply-shift variant credited there to Dietzfelbinger. On $`m`$-bit indices use two independent uniform integers $`a',b'`$ of $`w=r+m`$ bits and take the high $r$ of the low $w$ bits of $`a'j+b'`$. Its minimum width in that theorem is $`r+m-1`$. A shift and addition per index bit with truncation and rewinds costs $`O(w(m+1))`$ data movements. The seed is $`2w`$. This example also fits without treating multiplication of long words as one tick.

## Uniform simulation from one published language theorem

[Gurevich and Shelah, Nearly Linear Time, pp. 109–110 and §3 Theorem 2 on p. 113](https://shelah.logic.at/files/130101/277.pdf#page=6) give $`\mathrm{NNLT}=\mathrm{NQL}`$ for languages. The left side uses nondeterministic random access computers with $`O(\log n)`$-bit words and fixed programs. The right side uses nondeterministic multitape Turing machines. Nearly linear means the input length times a polynomial in its logarithm. Here is how to use this directly without demanding a simulator with a small program for each separately compiled source.

**Apply it once** to the language of triples $`(e,w,1^H)`$ with a positive deadline, a valid table and some legal accepting path on $w$ through tick $H$. Use binary self-delimiting fields and reject if $`k\gt \lceil\log_2(N+2)\rceil^2`$, where $N$ is the length of this padded triple. The cutoff is part of a single fixed language. It is eventually inactive for all $`k\le\epsilon\log_2 R`$. On these triples $`N=\Theta(R+H)`$.

* The unary syntax bounds alphabet, number of rows and number of tapes individually by $k$. Reserve a separate $`R+H`$ cells per tape, indexed by tape and position, plus a head position per tape. Charge initialization including blanks. The addresses, symbols and clock fit $`O(\log(N+2))`$ bits. Total space initialized is at most $`O(N\log^2(N+2))`$ after the cutoff. Parsing and the cutoff test also fit nearly linear time, including early rejection of malformed inputs.
* A fixed random access program can select one listed row, stage the reads at **all** old head positions, check their joint symbols, source state and boundary moves, then commit the writes and moves. A move left from zero is illegal even on the accepting row. The fields and all head operations cost $`\mathrm{polylog}(N+2)`$ per joint step. Check the initial state. After each committed step test for acceptance before rejecting at count $H$. There is no step $`H+1`$. This defines membership in nondeterministic nearly linear time, with a bound independent of the triple.
* The theorem supplies **one fixed multitape acceptor** for that language. Its time is $`O(N\log^c(N+2))`$ for a fixed $c$. Even if only the successful computations are used, enforce a fixed upper clock by counting tape steps and aborting on excess, absorbing counter costs into the log power. The one-sided normalization can fold each two-sided tape into two tracks and keep the side in finite control. Reserve separate simulator tapes, mark visited ends and clear and rewind after a successful test within the same order of time. These are fixed machine costs.

The original $H$ is semantic data for this acceptor. It is generated inside the threshold table by writing $H$ unary marks from the binary exponent $a$, for example by doubling strings with linear sweeps and rewinds. The total written length over doublings is $`O(H)`$, plus polynomial work in $`a+1`$. The padded triple never becomes the unary length submitted to the deterministic bit procedure. Such a submission would allow time exponential in $H$.

## The coefficient that remains

Use the [pinned linear loader](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#paying-for-the-payload-in-unary-syntax) as a premise. It lists the framed payload $`(e,a,q,i)`$ of a fixed interpreter in polynomial time in the payload length. Require the **complete** unary header and rows, including stationary triples on loader tapes. Allow a new absolute integer $`C_B\ge1`$ for the fixed programs just substituted. The bit length is then bounded by

```math
 K\le C_B(k+\log_2(a+2)+\log_2(q+1)+1)
 \le 2C_B\epsilon\log_2 R+O_\epsilon(\log\log(R+2)+1).
```

The exponent $a$ is a binary numeral in this payload even though it appears in unary on the fraction input. All $M$ indices are handled by loops. Hardwiring the unary string $`1^H`$, the sampled words or one subprogram per sample would invalidate the bound. The fixed interpreter contains neither $`\epsilon`$ nor $`\eta`$.

Use the [parent's threshold test](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies) with the replacements above. The table requires at least $`iM/q`$ successful indices by existentially selecting indices and checking witnesses, one successful word at a time. The aggregate still counts each seed once. No evidence of failure is needed. The branch time including setup is

```math
 O_\epsilon\!\left((M+1)(R+H)\log^{c'}(R+2)\right)
 =O_\epsilon\!\left(R^{1+3\epsilon}\log^{c'}(R+2)\right)
```

for a fixed $`c'`$. Thus the two strict conditions

```math
 2C_B\epsilon\lt\eta,\qquad 3\epsilon\lt\eta
```

suffice for the displayed resources, since $`D_\eta(L)\gt(L+1)^{1+\eta}/2`$. For example $`\epsilon=\eta/(4(C_B+1))`$ works. The original $`2\epsilon\lt1`$ is unnecessary with binary indices. For $`\epsilon=2`$ and $`\eta=12C_B`$ both strict tests pass while $`M=32R^4`$ on dyadic $R$. This illustrates the change in parameter range only. Both formulations already ask for some positive exponent.

For clarity, pairwise independence gives variance at most $`1/(4M)`$ for the sample mean of the word indicators. Chebyshev at $`1/q`$ gives failure probability at most $`1/8`$. At $`qp\le i-1`$ the fraction passing is therefore at most $`1/8`$, and at $`qp\ge i+1`$ at least $`7/8`$. In particular the thirds guarantee applies in both cases. Use the [previous fixed-precision comparison](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/transfer.md#a-fixed-precision-on-the-full-population) once, pointwise with zero violations of forced replies. For replies $`b_i`$ it bounds

```math
 \left|q^{-1}\sum_{i=1}^{q-1} b_i-p\right|\le 2/q\le R^{-\epsilon}.
```

This readout permits arbitrary answers in the gaps, including reversals. The earlier eventual guarantee for each fixed grid cannot justify zero violations on a moving grid. The **common** onset of $`B_\eta`$ does. Listing the $`q-1`$ unary inputs with tables and reading all replies costs polynomial work in $R$ outside the calls, and $`q\,2^{O(L+1)}=2^{O(R)}`$ overall. Integer powers and binary lengths suffice for floors, ceilings and field caps with fixed rational parameters. The reverse use of a fraction estimate just compares it with $`1/2`$ once its error is below $`1/6`$, taking any rational $`0\lt\eta\le\epsilon`$.

## A test for the common onset

This example addresses direct invocation. It does not separate the computational problems. Fix $`\eta=u/v`$ with positive integers $u,v$. Change the answer to zero whenever its description length $K$ and input length parameter $R$ satisfy

```math
 K^2\ge\lfloor\log_2 R\rfloor .
```

This computable change preserves any eventual guarantee per fixed table, even with a common exponential time bound. Indeed after $`R\ge2^{K^2+1}`$ it has no effect. It suffices to scan until the cutoff can be decided. Yet on $`R=2^{vt}`$ the largest eligible length is exactly $`K=ut`$, and the deadline exponent is exactly $`(u+v)t`$. Every such length for $`t\ge\max(9,v)`$ is suppressed. It is attained by a legal initially accepting table with header counts $`(1,1,K-6,0)`$. Its fraction is one. On this easy subclass start with constant one, so the failure uses no conjectured procedure.

Even on one fixed initially accepting source, **all** literal grid calls can be suppressed. At $`R=2^{vt}`$ set $`\epsilon=u/v`$ now for the grid and let the bit exponent be large enough for its resource bounds. Every payload storing $q$ has at least $`ut+3`$ bits. For payload length $s$ the pinned loader takes the least $`b\ge1`$ with $`b2^b\ge2s+1`$ and uses $`2^b`$ dedicated tapes. The unary tape count alone gives $`K\ge2^b`$. For $`b\ge4`$, $`b\le 2^{b/2}`$, hence $`K^2\ge(2s+1)^{4/3}`$. For instance $`t\ge4(v+1)^3`$ suffices to exceed $`vt+2=\lfloor\log_2(4R+1)\rfloor`$. This affects promised ones, far from the gap. A rescue condition is a uniform onset bound $`N_e\le 2^{A(K+1)}`$ with one fixed positive integer $A$. It restricts the simultaneous window coefficient to at most $`1/(2A)`$ for large lengths. In the transfer require $`2C_B\epsilon\lt\min(\eta,1/(2A))`$ as well as the time slack. No such bound follows from a bare per-table limit.

## Checks and limits

[Boundary.lean](Boundary.lean) checks the escape bound for each fixed description, the maximal-length equality, suppression and rounded exponent on exact powers, the sufficient exponential-onset inequality, and the elementary last-tick obstruction. This is arithmetic coverage. The source applications, simulation costs and unary layout dependencies are hand deductions. Lean 4.19.0 commit `6caaee842e94` with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`.

[edges.py](edges.py) checks 405 exact powers and their neighbours, both unary header lengths, the setup loss and 96 binary-index seed charges. For $`u/v=1/16`$ the weak lower bound using only the raw $q$ field and the tape-count header misses at $`64\le t\le76`$ in this test. The code keeps those 13 early exceptions to the bound. They are not assertions about the actual larger listing. For $`R=1024`$, $`\epsilon=2`$, 45-bit indices give a seed of 2,090 bits, fitting 4,096. The checks use integer and rational arithmetic only.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-rates
python3 -B "$D/edges.py"
node graph/github_math.cjs "$D/grid.md"
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$D/Boundary.lean"
)
```
