# Walking to the next class

**PREFIX · candidate.** Use the [coset representation](cosets.md) with one record per class, laid out consecutively by increasing representative $r$, each of length $L$ work cells including its header. Write $`K=2^{b-p}=2^b/(Ma^D)`$ for the number of records. Here $D$ is any sufficiently large fixed integer. There is a fixed choice of $`B,R`$ for which moving to the next record costs

```math
O\big(L h + K\,\mathrm{poly}(n)\big)
```

on **any** interval of $h$ successive chunks, including unfinished scans. Assume $`n\le L\le\mathrm{poly}(n)`$ and count local control steps as well as moves. The polynomial degree on the right can be fixed independently of $D$. Records include the basis information below. This estimate includes neither record construction nor the comparisons within a record. It permits returning to the front of a record after a comparison. A jump can go either way. In particular a binary XOR permutation of a long list can be expensive even when consecutive addresses have the same high part. Charging only a unit for each change of representative would miss this cost.

## Digits and short descriptions of long jumps

Consider a transition from chunk $u$ to $`u+1`$. Mark every bit position touched by the basis, including every pivot. Make each such bit a separate digit. Make each maximal run of unmarked bits an ordinary digit with radix two to the power of its length. Use a digit break at the end of the low $f$ bits in all cases. In $r$ the ordinary digits are unchanged. A marked bit is deleted if it is a pivot. Otherwise its output is its input XOR some **higher** pivot bits. The correction is reversible given the pivot bits, and does not cross the break. Reserve the bottom $d$ bits as independent pivots. Movement is zero if the increment changes only these bits.

Each record header stores its surviving marked bits and, per ordinary digit, the two tests for zero and for the largest value. Also store the correction matrix, the pivot count in order of visits and the corresponding low part. On each actual comparison in that record use the pivot count $z$ for the address, then increment that local counter once. Passes over the record in transit leave the counter intact. A new interval starts with counters initialized by [rank search](cosets.md#indexing-the-classes). The counters fit in $`O_D(\ell)`$ bits. All records can be premarked for the last visit of a trial. The addressed visit can be recognized by comparing $z$ in the header.

The header determines the marked input bits. The carry stops at the first digit from the low end that is below its maximum. All less significant input digits become zero. Thus one recovers all updated marked output bits, even though a long ordinary digit was never read in full. Call the stopping digit $i$. All digits **above** $i$ agree in both representatives. Use the following search on the ordered records.

1. If $i$ is marked, every lower ordinary digit in the target is zero. Compare the surviving digits through $i$ from high to low. Ordinary digits need just the old zero test. This gives the sign of the jump or equality, even if $i$ itself disappears. In the chosen direction seek the first record matching the new surviving marked bits through $i$ and zeros at all ordinary digits below it. Those conditions specify exactly one record inside the current block with fixed higher digits. The search stops before leaving it.
2. If $i$ is ordinary, its value increases by one. Go strictly right to the next record with **all** surviving lower digits zero. This is the first record of the next value of digit $i$, even when the starting suffix is already zero. Starting there, seek the first match to the new lower digits using the same zero and marked-bit tests. Such a record occurs within that value of $i$. This step never needs to carry its possibly long value on the work head.

For a carry stopping below the break use the low header alone in the search. When $E$ is just the bottom $d$ bits, a carry stopping in the remaining low bits simply selects the next record. Otherwise the low header has $`O_R(1+j^2)`$ digits. Even their positions in the low word need only $`O(\log(f+1))=O(j)`$ bits each. Above the break allow the whole header, with $`O_D(1+f^2)`$ digits and $`O(\ell)`$ bits per position. One can always inspect the source header once per chunk in $`\mathrm{poly}(\ell)=o(L)`$ time to decide which operation to use.

For precision, with $`v=j`$ or $`v=\ell`$ respectively, a list of the tests, marked bits and the full matrix on the marked positions fits $`O((1+v)^5)`$ sites. A fixed number of scans of the lists with nested loops over matrix entries and direct binary indexing take polynomial time in $v$. In transit carry a copy of the search key and flags on scratch tracks. Shifting it one site takes a sweep of its length and a return. A delimiter on a track identifies each header. At that header read the local tests and check the key, using sweeps between paired bits if needed. None of these operations requires a second head. For instance a bound of $`O(L(1+v)^{40})`$ per encountered record suffices. The key and local copies use at most order $`(1+v)^5`$ cells, and even a quadratic number of full scans in that size for matching and shifting by one site fits this bound. Transit scratch can overlap data on other tracks and be erased as it moves. All constants can depend on $`D,R,B`$. The fixed exponent does not.

## Why the jumps fit

For digit $i$ let $`r_i`$ count the possible surviving suffixes below it. The number of input suffixes there is $`s_i=\delta_i r_i`$, with $`\delta_i`$ two to the number of lower pivots. The stopping digit can be $i$ only when $`s_i\mid(u+1)`$. At that step the old and new representatives lie in identical or adjacent blocks of $`r_i`$ consecutive records. For a marked digit this follows even if it disappears, and for an ordinary digit it uses the increase by one. Counting both endpoints, the walk therefore costs at most $`2r_i`$ records. For $h$ consecutive transitions the charge to this digit is at most

```math
2r_i(h/s_i+1)=2h/\delta_i+2r_i .
```

In particular the interval need not begin at a carry boundary. The endpoint contributions over all digits cost at most $`K\,\mathrm{poly}(n)`$ steps including the navigation overhead. For the other terms take $`R=B=100`$, for example.

* A walk below the break other than a stationary step has $`\delta_i\ge m`$. In the small regime the sum costs at most $`O(Lh(1+j)^{42}/m)=o(Lh)`$, since $`j=O_B(\log\ell)`$ while $`k\ge\lfloor\ell^{1/3}\rfloor`$. In the large regime only adjacent walks arise here.
* Every carry above the break has $`\delta_i\ge M`$. Their sum costs $`O(Lh(1+\ell)^{42}/M)=o(Lh)`$. In the large regime $`M=\Theta_D(k)`$ with $`k\ge\ell^{100}`$. In the small regime $`M=mq^{100}`$.

All local header checks and the returns within records together cost $`O(Lh)`$. This proves the displayed bound. It counts steps of the actual work head. The net displacement could be much smaller.

## Verification

[Route.lean](Route.lean) proves `near` for arbitrary offsets in equal or adjacent blocks and `discounted` for arbitrary natural charges obeying this upper bound and the divisibility condition. The proof tracks the residue of the input position at both ends of the interval. Both axiom reports give `propext` and `Quot.sound`. [route.py](route.py) tests every reduced binary pivot basis up to five bits, then larger samples. It checks the record-local counters, direction, destination, width charge and interval totals against direct addresses. Of 154,732 transitions in 540 systems, 48,379 moved backwards, 16,670 moved on a carry stopping at a deleted pivot, and 939 walked more than two records on a carry stopping in an ordinary digit longer than one bit. There were 2,700 interval tests. These checks leave the derivation from the source and the tape implementation as hand proofs.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-early
python3 -B "$d/route.py"
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Route.lean")
node graph/github_math.cjs "$d/route.md"
```
