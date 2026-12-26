import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite counting estimates for the block certificate tests. -/
namespace CertificateBlocks
open Finset
variable {ι : Type*}

/-- Conditional on a word, a success count with mean at least 2j
and range [0,B] gives probability at least j/B of reaching j. -/
theorem predictions (S : Finset ι) (w count : ι → ℝ) {j B : ℝ}
    (wj : 0 ≤ j) (nw : ∀ i ∈ S, 0 ≤ w i)
    (rangeBound : ∀ i ∈ S, count i ≤ B)
    (mass : ∑ i ∈ S, w i = 1)
    (mean : 2 * j ≤ ∑ i ∈ S, w i * count i) :
    j ≤ B * ∑ i ∈ S, if j ≤ count i then w i else 0 := by
  have bound : ∀ i ∈ S, w i * count i ≤
      j * w i + B * (if j ≤ count i then w i else 0) := by
    intro i hi
    split
    · nlinarith only [mul_le_mul_of_nonneg_right (rangeBound i hi) (nw i hi),
        mul_nonneg wj (nw i hi)]
    · rename_i h
      nlinarith only [mul_le_mul_of_nonneg_left (le_of_not_ge h) (nw i hi)]
  have e := mean.trans (sum_le_sum bound)
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, mass] at e
  linarith

/-- d counts rows through each of the relevant chunks of one part.
The last premise is the double count of pairs of different rows. -/
theorem heavy_rows (Q : Finset ι) (d : ι → ℝ) {m s a c : ℝ}
    (nm : 0 < m) (na : 0 ≤ a)
    (lower : m * a ≤ ∑ i ∈ Q, d i)
    (upper : ∑ i ∈ Q, d i ≤ m * s)
    (pairs : ∑ i ∈ Q, d i * (d i - 1) ≤ c * m ^ 2) :
    m * (a ^ 2 - Q.card * c) ≤ Q.card * s := by
  have cs := sum_mul_sq_le_sq_mul_sq Q (fun _ => (1 : ℝ)) d
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at cs
  simp_rw [mul_sub, mul_one, ← sq] at pairs
  rw [sum_sub_distrib] at pairs
  have second : ∑ i ∈ Q, d i ^ 2 ≤ m * s + c * m ^ 2 := by linarith
  have h : (m * a) ^ 2 ≤ Q.card * (m * s + c * m ^ 2) :=
    (pow_le_pow_left₀ (mul_nonneg nm.le na) lower 2).trans
      (cs.trans (mul_le_mul_of_nonneg_left second (by positivity)))
  apply le_of_mul_le_mul_left _ nm
  linarith only [h]

/-- An occurrence in a shared chunk costs at most two repeats per
unit of excess in the incidence count. -/
theorem shared (Q : Finset ι) (d : ι → ℕ) :
    ∑ i ∈ Q, (if 2 ≤ d i then d i else 0) ≤ 2 * ∑ i ∈ Q, (d i - 1) := by
  rw [mul_sum]
  refine sum_le_sum fun i _ => ?_
  split <;> omega

#print axioms predictions
#print axioms heavy_rows
#print axioms shared
end CertificateBlocks
