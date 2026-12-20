import Mathlib.Algebra.Star.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PhaseState
variable {R : Type*} [Ring R]

/-- The continuation factor is full rank in the positive-floor example. -/
theorem normalize [StarRing R] {ι : Type*} [Fintype ι] (A : ι → R) (C G B : R)
    (back : ∑ i, star (C * A i) * (C * A i) = star G * G)
    (right : G * B = 1) :
    ∑ i, star (C * A i * B) * (C * A i * B) = 1 := by
  calc
    _ = star B * (∑ i, star (C * A i) * (C * A i)) * B := by
      rw [Finset.mul_sum, Finset.sum_mul]
      simp only [star_mul, mul_assoc]
    _ = _ := by rw [back, ← mul_assoc, ← star_mul, right, star_one,
                    mul_assoc, right, one_mul]

def ordered (A : ℕ → R) : ℕ → R
  | 0 => 1
  | n+1 => A n * ordered A n

/-- The sign instrument accumulates the terminal quadratic form without
    measuring the auxiliary labels. Matrices multiply in temporal order. -/
theorem word (A G B : ℕ → R) (left : ∀ t, B t * G t = 1) (n : ℕ) :
    ordered (fun i => G (i+1) * A i * B i) n * G 0 = G n * ordered A n := by
  induction n with
  | zero => simp [ordered]
  | succ n ih =>
    simp only [ordered]
    rw [mul_assoc, ih, ← mul_assoc, mul_assoc (G (n+1) * A n), left,
        mul_one, mul_assoc]

/-- Pointwise contraction and loss caused by replacing a real isometry
    by a shrunken rational matrix at one layer. -/
theorem deficit (u e : ℝ) (small : e ≤ 1/4)
    (lo : 1 - 2*e ≤ u) (hi : u ≤ 1) :
    0 ≤ 1 - u^2 ∧ 1 - u^2 ≤ 4*e := by
  have hu : 0 ≤ u := by linarith
  constructor
  · nlinarith [mul_nonneg hu (sub_nonneg.mpr hi)]
  · nlinarith [sq_nonneg (u - 1)]

#print axioms normalize
#print axioms word
#print axioms deficit
end PhaseState
