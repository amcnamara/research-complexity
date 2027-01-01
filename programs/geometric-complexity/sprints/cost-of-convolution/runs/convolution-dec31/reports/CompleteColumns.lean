import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite arithmetic used in the adverse test on the published two sections.
The lift costs, activation counts and translation to payment ranks are separate. -/
namespace CompleteColumns
open Finset

theorem consistent (t : ℤ) : 0 ≤ (t-1)*(t-2) := by
  by_cases h : t ≤ 1
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

theorem mismatch (K d a : ℤ) (hK : 1 ≤ K) (hd : d ≠ 0)
    (ha : a = 0 ∨ a = 1) : K-1 ≤ K*d^2 + d*a := by
  have h : 1 ≤ d^2 := by
    rcases lt_or_gt_of_ne hd with hn | hp
    · have h' : d ≤ -1 := by omega
      nlinarith
    · have h' : 1 ≤ d := by omega
      nlinarith
  have h2 : 0 ≤ d^2 + d*a := by
    rcases ha with ha | ha
    · rw [ha]; nlinarith [sq_nonneg d]
    · rw [ha]
      rcases lt_or_gt_of_ne hd with hn | hp
      · have h' : d ≤ -1 := by omega
        nlinarith
      · nlinarith [sq_nonneg d]
  nlinarith [mul_nonneg (sub_nonneg.mpr hK) (sub_nonneg.mpr h)]

theorem slot (K d a : ℤ) (hK : 1 ≤ K) (ha : a = 0 ∨ a = 1) :
    0 ≤ K*d^2+d*a := by
  by_cases hd : d = 0
  · simp [hd]
  · exact (sub_nonneg.mpr hK).trans (mismatch K d a hK hd ha)

theorem displaced (s K p : ℤ) (base : -3*s ≤ p) (large : 3*s+1 ≤ K)
    {ι : Type*} (T : Finset ι) (g : ι → ℤ)
    (pos : ∀ i ∈ T, 0 ≤ g i) (j : ι) (hj : j ∈ T) (loss : K-1 ≤ g j) :
    0 ≤ p + ∑ i ∈ T, g i := by
  have h := single_le_sum pos hj
  linarith

theorem identity {ι : Type*} (T : Finset ι) (c q a : ι → ℤ) (K z : ℤ) :
    (z + ∑ i ∈ T, q i * a i) +
      (∑ i ∈ T, (K*(c i-q i)^2 + (c i-q i)*a i)) =
    (z + ∑ i ∈ T, c i * a i) + (∑ i ∈ T, K*(c i-q i)^2) := by
  simp only [sub_mul, sum_add_distrib, sum_sub_distrib]
  ring

theorem second (L t c a : ℤ) :
    L + c*a = (L-t) + (t-a) + (c+1)*a := by ring

#print axioms consistent
#print axioms mismatch
#print axioms slot
#print axioms displaced
#print axioms identity
#print axioms second
end CompleteColumns
