import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PrivateDesign

/-- Combine the shot cap and the cubic estimate at each column. -/
theorem interpolate (a b d t : ℝ) (ha : 0 ≤ a)
    (hu : d ≤ a^3) (hv : d ≤ (b*t)^3) : d ≤ a * b^2 * t^2 := by
  rcases le_total (b*t) a with h | h
  · nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg (b*t))]
  · have hs : a^2 ≤ (b*t)^2 := by
      simpa [pow_two] using mul_self_le_mul_self ha h
    nlinarith [mul_le_mul_of_nonneg_left hs ha]

/-- Sum the coordinate bounds using the columns of a row-orthonormal matrix.
Only row norms and the projection length identities are needed. -/
theorem rankBound {ι κ : Type*} (s : Finset ι) (r : Finset κ)
    (w : κ → ι → ℝ) (a b : ℝ) (d t : ι → ℝ)
    (ha : 0 ≤ a)
    (hu : ∀ i ∈ s, d i ≤ a^3) (hv : ∀ i ∈ s, d i ≤ (b*t i)^3)
    (hn : ∀ j ∈ r, ∑ i ∈ s, w j i ^ 2 = 1)
    (hp : ∀ i ∈ s, t i ^ 2 = ∑ j ∈ r, w j i ^ 2) :
    ∑ i ∈ s, d i ≤ a * b^2 * r.card := by
  have he : ∑ i ∈ s, t i ^ 2 = (r.card : ℝ) := by
    calc
      _ = ∑ i ∈ s, ∑ j ∈ r, w j i ^ 2 := Finset.sum_congr rfl hp
      _ = ∑ j ∈ r, ∑ i ∈ s, w j i ^ 2 := Finset.sum_comm
      _ = ∑ _j ∈ r, (1 : ℝ) := Finset.sum_congr rfl hn
      _ = _ := by simp
  calc
    _ ≤ ∑ i ∈ s, a * b^2 * t i ^ 2 :=
      Finset.sum_le_sum fun i hi => interpolate a b (d i) (t i) ha
        (hu i hi) (hv i hi)
    _ = _ := by rw [← Finset.mul_sum, he]

/-- The one-variable density and its derivative yield finite Fisher information. -/
theorem fisher (x : ℝ) :
    (60*x*(1-x)*(1-2*x))^2 = 120*(1-2*x)^2 * (30*x^2*(1-x)^2) := by ring

#print axioms interpolate
#print axioms rankBound
#print axioms fisher

end PrivateDesign
