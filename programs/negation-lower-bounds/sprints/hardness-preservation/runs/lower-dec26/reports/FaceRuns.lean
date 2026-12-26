import Std

namespace FaceRuns

/-- Increasing the truncation point keeps a possible unit of answer. -/
theorem step (i r f : Nat) (bit : f ≤ 1) :
    min r i + f ≤ min (r + f) (i+1) ∧
    min (r + f) (i+1) ≤ min r (i+1) + f := by
  omega

/-- The running truncation costs the sum of odd integers. -/
theorem accumulate (mass : Nat → Nat) (gain loss n : Nat)
    (link : ∀ i < n, mass i + gain ≤ mass (i+1) + (2*i+1)*loss) :
    n*gain ≤ mass n + (n*n)*loss := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => link i (by omega))
    have next := link n (by omega)
    have sq : (n+1)*(n+1) = n*n + (2*n+1) := by
      rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
      omega
    rw [sq, Nat.add_mul (n*n), Nat.succ_mul n gain]
    omega

/-- A nondecreasing subsequence of keys cannot spend more rank
    increases than the interval between its two extremes. -/
theorem spare (j m lo hi d : Nat)
    (inside : m + lo ≤ hi + 1) (last : hi < j) :
    min lo d + min (j-1-hi) d ≤ min (j-m) (2*d) := by
  omega

/-- A rank from zero through j-1 and its
    reversed counterpart stay in range. Compare their truncated cuts. -/
theorem reverseCut (j r f i : Nat) (valid : r < j) (bit : f ≤ 1) :
    (i ≤ j-1-r + (1-f) ↔ r+f+i ≤ j) := by
  omega

#print axioms step
#print axioms accumulate
#print axioms spare
#print axioms reverseCut
end FaceRuns
