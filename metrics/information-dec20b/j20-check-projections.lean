import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProjectionReview
open Finset

/-- A centered test with unit second moment on the reference costs
at most the square root of the deleted mass after domination. -/
theorem loss {ι : Type*} (s : Finset ι) (p q f : ι → ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (hp : ∀ i ∈ s, q i ≤ p i)
    (center : ∑ i ∈ s, p i * f i = 0)
    (energy : ∑ i ∈ s, p i * (f i)^2 ≤ 1) :
    (∑ i ∈ s, q i * f i)^2 ≤ ∑ i ∈ s, (p i - q i) := by
  let w := fun i => p i - q i
  have pos : ∀ i ∈ s, 0 ≤ w i := fun i hi => sub_nonneg.mpr (hp i hi)
  have ee : ∑ i ∈ s, w i * (f i)^2 ≤ 1 := by
    refine le_trans (sum_le_sum ?_) energy
    intro i hi
    exact mul_le_mul_of_nonneg_right (sub_le_self _ (hq i hi)) (sq_nonneg _)
  have eq : ∑ i ∈ s, w i * f i = -∑ i ∈ s, q i * f i := by
    simp only [w, sub_mul, sum_sub_distrib, center, zero_sub]
  rw [← neg_sq, ← eq]
  refine le_trans ?_ (mul_le_of_le_one_right (sum_nonneg pos) ee)
  have h := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (w i))
    (fun i => Real.sqrt (w i) * f i)
  simp only [← mul_assoc, ← sq, mul_pow] at h
  have aux (g : ι → ℝ) : (∑ i ∈ s, Real.sqrt (w i)^2 * g i) =
      ∑ i ∈ s, w i * g i := by
    exact sum_congr rfl fun i hi => by rw [Real.sq_sqrt (pos i hi)]
  have one : (∑ i ∈ s, Real.sqrt (w i)^2) = ∑ i ∈ s, w i :=
    sum_congr rfl fun i hi => Real.sq_sqrt (pos i hi)
  rw [aux f, one, aux (fun i => (f i)^2)] at h
  exact h

/-- A uniform leaf average follows from trace control before
the second trim and does not require any rank assertion afterward. -/
theorem leaves {ι : Type*} (s : Finset ι) (d c : ι → ℝ) (k e : ℝ)
    (trace : ∑ i ∈ s, c i ≤ k) (pert : ∀ i ∈ s, d i - c i ≤ e) :
    ∑ i ∈ s, d i ≤ k + s.card * e := by
  have h := sum_le_sum pert
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul] at h
  linarith

#print axioms loss
#print axioms leaves
end ProjectionReview
