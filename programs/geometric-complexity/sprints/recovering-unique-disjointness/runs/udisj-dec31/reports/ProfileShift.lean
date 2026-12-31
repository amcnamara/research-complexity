import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Interpolating a column profile and normalizing each vertex at
   its own minimum only adds a constant to the whole profile. -/
namespace ProfileShift

variable {J B : Type} [Fintype J]

theorem interpolate (x : B → ℝ) (z : J → B → ℝ) (w : J → ℝ)
    (p : B) (q : J → B) (err : ℝ)
    (hw : ∀ j, 0 ≤ w j) (hone : ∑ j, w j = 1)
    (hx : ∀ b, x p ≤ x b) (hz : ∀ j b, z j (q j) ≤ z j b)
    (mean : ∀ b, ∑ j, w j * z j b = x b)
    (osc : ∀ j b b', (z j b - x b) - (z j b' - x b') ≤ err) :
    ∃ c : ℝ, 0 ≤ c ∧ c ≤ err ∧
      ∀ b, ∑ j, w j * (z j b - z j (q j)) = x b - x p + c := by
  refine ⟨x p - ∑ j, w j * z j (q j), sub_nonneg.mpr ?_, ?_, ?_⟩
  · rw [← mean p]
    exact Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hz j p) (hw j)
  · have h : (∑ j, w j * (z j p - z j (q j))) ≤ ∑ j, w j * err := by
      refine Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left ?_ (hw j)
      linarith [hx (q j), osc j p (q j)]
    simp only [mul_sub, Finset.sum_sub_distrib, mean, ← Finset.sum_mul, hone, one_mul] at h
    exact h
  · intro b
    simp only [mul_sub, Finset.sum_sub_distrib, mean]
    linarith

/-- For all columns at once, the remaining correction is one
    nonnegative row scalar, given the weighted error budget. -/
theorem pad (s u : J → B → ℝ) (a c : J → ℝ) (d t : ℝ)
    (ha : ∀ j, 0 ≤ a j)
    (hu : ∀ j b, u j b = s j b + c j)
    (e : J → ℝ) (he : ∀ j, c j ≤ e j)
    (budget : d + ∑ j, a j * e j ≤ t) :
    ∃ h : ℝ, 0 ≤ h ∧ ∀ b, (∑ j, a j * u j b) + h = (∑ j, a j * s j b) + (t - d) := by
  have hle : (∑ j, a j * c j) ≤ ∑ j, a j * e j :=
    Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (he j) (ha j)
  refine ⟨t - d - ∑ j, a j * c j, by linarith, ?_⟩
  intro b
  simp only [hu, mul_add, Finset.sum_add_distrib]
  linarith

#print axioms interpolate
#print axioms pad
end ProfileShift
