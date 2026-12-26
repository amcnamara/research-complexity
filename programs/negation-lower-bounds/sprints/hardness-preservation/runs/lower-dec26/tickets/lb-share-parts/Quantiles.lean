import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountQuantiles
open Finset

/-- An upper quantile can be fractional only at the threshold. -/
def Upper (f : ℕ → ℝ) : Prop :=
  (∀ i, 0 ≤ f i ∧ f i ≤ 1) ∧ (∀ i j, i < j → 0 < f i → f j = 1)

/-- The two upper quantiles are compared on the same new law, possibly
after an extra sample. Positive masses are needed only on its support. -/
theorem dominate (S : Finset ℕ) (w f g : ℕ → ℝ) (hf : Upper f) (hg : Upper g)
    (pos : ∀ i ∈ S, 0 < w i)
    (mass : (∑ i ∈ S, w i * f i) ≤ ∑ i ∈ S, w i * g i)
    {i : ℕ} (hi : i ∈ S) : f i ≤ g i := by
  by_contra! bad
  have fp : 0 < f i := lt_of_le_of_lt (hg.1 i).1 bad
  have gl : g i < 1 := lt_of_lt_of_le bad (hf.1 i).2
  apply (not_lt_of_ge mass)
  refine sum_lt_sum ?_ ⟨i, hi, mul_lt_mul_of_pos_left bad (pos i hi)⟩
  intro j hj
  apply mul_le_mul_of_nonneg_left _ (pos j hj).le
  rcases lt_trichotomy j i with lt|eq|gt
  · by_cases h : 0 < g j
    · exact False.elim (gl.ne (hg.2 j i lt h))
    · exact (not_lt.mp h).trans (hf.1 j).1
  · rw [eq]
    exact bad.le
  · rw [hf.2 i j gt fp]
    exact (hg.1 j).2

/-- Decrease the amplitude by half the increase in the required graph
mean while shifting the upper quantile by that increase. -/
theorem taper (p amp δ r f g : ℝ) (newamp : 0 ≤ amp - δ/2)
    (small : amp - δ/2 ≤ 1/2) (inc : 0 ≤ δ)
    (bound : f - r ≤ 1) (step : f ≤ g) :
    p + amp*(f-r) ≤ (p+δ) + (amp-δ/2)*(g-(r+δ)) := by
  linarith only [mul_nonneg newamp (sub_nonneg.mpr step),
    mul_le_mul_of_nonneg_left bound inc,
    mul_le_mul_of_nonneg_right small inc]

/-- Once the amplitude would cross zero the uniform answer dominates. -/
theorem exit_layer (p amp δ r f : ℝ) (nonneg : 0 ≤ amp)
    (endpt : amp ≤ δ) (bound : f-r ≤ 1) : p + amp*(f-r) ≤ p+δ := by
  linarith [mul_le_mul_of_nonneg_left bound nonneg]

/-- The normalization preserves the desired average at each fixed
assignment of the remainder. -/
theorem mean {ι : Type*} (S : Finset ι) (w f : ι → ℝ) (p amp r : ℝ)
    (law : ∑ i ∈ S, w i = 1) (quantile : ∑ i ∈ S, w i*f i = r) :
    ∑ i ∈ S, w i*(p + amp*(f i-r)) = p := by
  have h (i : ι) : w i*(p + amp*(f i-r)) = w i*p + amp*(w i*f i - w i*r) := by ring
  simp_rw [h]
  rw [sum_add_distrib, ← sum_mul, ← mul_sum, sum_sub_distrib, ← sum_mul, quantile, law]
  ring

#print axioms dominate
#print axioms taper
#print axioms exit_layer
#print axioms mean
end CountQuantiles
