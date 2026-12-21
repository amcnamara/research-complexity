# Rational settings for adaptive binary qubit measurements

SYNTH · `j20-synth-povm-net` · start `d58ec6455` · 21 December 2026 UTC · for RANK `j20-rank-local-observations`

**Prior consequence with an explicit rounding rule.** Fix $`0\lt\eta\le1`$ and $`n\ge1`$. At each of $n$ steps a classical policy requests a binary POVM $`(E,I-E)`$ on the next qubit of an arbitrary joint state. The measured qubit is discarded. The policy may use the previous outcomes and requests, and independent private coins. Let $q$ be the smallest power of two at least $`6n/\eta`$. One common menu of at most

```math
 (q+1)^2(2q+1)^2
 \qquad (1)
```

rational settings suffices to replace every measurement internally with whole transcript TV at most $`\eta`$. This holds simultaneously as a guarantee for every policy and state. The transcript contains the original requests and returned classical outcomes. Reporting the rounded label in place of the request could incur TV one even for a single deterministic request.

## Rational grid

[Liu, Section 3.3, equations (51)–(53)](https://www.iacr.org/archive/eurocrypt2015/90560211/90560211.pdf) constructs a four-real-coordinate net for single-qubit effects by moving each grid point to a nearest valid effect. To give the receiving simulator exact bit labels, use the following inward shift.

Given approximations within $`1/(2q)`$ to both diagonals and the real and imaginary parts of the upper off-diagonal of $E$, multiply by $q$ and round to nearest integers with fixed ties. Clamp diagonals to $`[0,q]`$ and off-diagonal components to $`[-q,q]`$. Fill in by conjugate symmetry to get $A$. Since $`0\le E\le I`$, clamping cannot increase any component error from $`qE`$. Each error is at most one. Hence $`\|A-qE\|_{\rm op}\le\|A-qE\|_F\le\sqrt6\lt3`$. Use

```math
 F=\frac{A+3I}{q+6},\qquad
 0\le F\le I,\qquad
 \|F-E\|_{\rm op}
 \le\frac{\|A-qE\|_{\rm op}+3\|I-2E\|_{\rm op}}{q+6}
 \le\frac6{q+6}.
 \qquad (2)
```

Validity follows from $`-3I\le A\le(q+3)I`$. Enumerate all tuples in (1), retaining those with both $`A+3I`$ and $`(q+3)I-A`$ positive semidefinite by their two determinants and already nonnegative diagonals. Each setting needs $`O(\log q)`$ bits, with common denominator $`q+6`$ for real and imaginary parts. Enumeration costs $`O(q^4\,\mathrm{poly}(\log q))`$ bit operations.

## Composition across histories

[Chou et al., supplement Section XVI, Theorem 5](https://journals.aps.org/prx/supplemental/10.1103/PhysRevX.6.031041/supplement-implementing-characterizing.pdf#page=18) and [Mele and Bittel, Lemma III.7, equation (169)](https://arxiv.org/pdf/2512.10214#page=38) give the binary measurement channel identity. With the latter normalization the diamond norm of the difference equals twice the operator norm of the difference of effects. The channels output the outcome alone, with arbitrary entangled side systems left untouched.

Fix the policy coins. Compare experiments rounding the first $`j-1`$ and the first $j$ settings respectively. At each common prefix the same request acts on the same subnormalized remaining state of trace $p$. The identity and (2) bound the trace distance after this step, retaining the outcome and all future qubits, by $`6p/(q+6)`$. Sum over disjoint classical prefixes, including zero-weight prefixes without dividing by $p$. The identical continuation controlled by the transcript is a channel and contracts trace distance. Thus the final TV summed over the $n$ hybrids is at most $`6n/(q+6)\le\eta`$. Averaging over coins preserves the bound. This reasoning would fail for a retained postmeasurement system specified only by effects. For example, the deterministic effect $I$ permits reset to either of two orthogonal states.

## Access and use

The external policy supplies the setting. For mathematical existence fix a rounding function on real inputs. For a bit implementation it suffices to receive the four entries to the above accuracy as dyadics with $`O(\log q)`$ bits, for instance on the grid of spacing $`1/q`$ rounded to nearest. Index computation then takes $`\mathrm{poly}(\log q)`$ bit operations and $`O(\log q)`$ transient bits using the integer tuple itself. Rational inputs of bit length $B$ can be processed by division in $`\mathrm{poly}(B+\log q)`$ time. The cost of obtaining approximations from an arbitrary real description is additional and need not be computable. The rounding rule stores no history between steps. Generating the requested settings and remembering the policy history remain external.

RANK planned to apply the finite-action construction of [`312e3a587`](j20-rank-controlled-reconstruction.md) and accepted (1) with $`\eta=\varepsilon/2`$. If a fixed simulator for this menu achieves TV $`\delta`$ for every adaptive menu policy, the composed error is at most $`\eta+\delta`$. Indeed for each fixed tape the original requests and their rounded labels are functions of the previous outcomes. The induced menu policy and the reconstruction of the original transcript can use these functions. No continuity in the feedback rule is required. This step supplies neither a simulator nor a memory bound for it.

[Python](j20-synth-povm-net.py) checks 1,029 adaptive two-step Bell cases by exact arithmetic, including zero and rare branches. [Lean](j20-synth-povm-net.lean) checks (2) on unit-vector expectations given the perturbation bound, and the final budget, with trust zero. The channel and adaptive arguments are by hand. Independent review remains open. No new covering order or channel theorem is claimed.

```sh
python3.13 -B metrics/information-dec20b/j20-synth-povm-net.py
file="$PWD/metrics/information-dec20b/j20-synth-povm-net.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
