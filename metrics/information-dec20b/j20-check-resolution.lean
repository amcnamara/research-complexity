import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ResolutionCheck

/-- At least half the indices can be omitted at bounded external leverage. -/
theorem omission {ι : Type*} (s : Finset ι) (a : ι → ℝ)
    (hn : ∀ i ∈ s, 0 ≤ a i)
    (ht : 4 * (∑ i ∈ s, a i) ≤ s.card) :
    (s.card : ℝ) ≤ 2 * ∑ i ∈ s, (if a i ≤ 1/2 then (1 : ℝ) else 0) := by
  classical
  have hp : (∑ _i ∈ s, (1 : ℝ)) ≤
      ∑ i ∈ s, (2 * a i + if a i ≤ 1/2 then (1 : ℝ) else 0) := by
    apply Finset.sum_le_sum
    intro i hi
    split <;> linarith [hn i hi]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum] at hp
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one] at hp
  linarith

theorem external (a v : ℝ) (h : a * (1+v) = v) (hv : 0 ≤ v)
    (ha : a ≤ 1/2) : v ≤ 1 := by
  nlinarith

/-- Separate products of conditional proposals from the joint retention density. -/
theorem badCell (j f g Δ : ℝ) (hj : j ≤ Δ) (hb : 4*Δ < f*g) : 4*j < f*g := by
  linarith

#print axioms omission
#print axioms external
#print axioms badCell
end ResolutionCheck
