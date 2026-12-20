import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace AffineGaussian
open Finset

/-- Density of the augmented model with one positive and one negative row. -/
theorem split (a b u v : ℝ) :
    (a^2-b^2)/2-(u-a)^2/2-(v-b)^2/2 =
      u*a-u^2/2-v^2/4-(2*b-v)^2/4 := by ring

/-- Prefix state after revealing one more letter is known from the suffix. -/
theorem recover (p i f v : ℝ) :
    (p-v/2)+i = (2*(p+i+f)-v)/2-f := by ring

/-- Pair differences averaged over all partners recover centered energy. -/
theorem variation {ι : Type} (s : Finset ι) (x : ι → ℝ)
    (h : ∑ i ∈ s, x i = 0) :
    ∑ i ∈ s, ∑ j ∈ s, (x i-x j)^2 =
      2*(s.card : ℝ)*∑ i ∈ s, (x i)^2 := by
  calc
    _ = ∑ i ∈ s, ∑ j ∈ s, ((x i)^2+(x j)^2-2*x i*x j) := by
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      ring
    _ = _ := by
      simp only [sum_sub_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
                 ← mul_sum, h, mul_zero, sub_zero]
      ring

/-- Linear gain wins over the quadratic charge for a small slope. -/
theorem gain (B E t : ℝ) (hE : 0 ≤ E) (ht : 0 ≤ t)
    (hs : (B+1)*t ≤ 1/4) :
    t*E/4 ≤ t*E/2-(B+1)*t^2*E := by
  nlinarith [mul_le_mul_of_nonneg_right hs (mul_nonneg ht hE)]

#print axioms split
#print axioms recover
#print axioms variation
#print axioms gain
end AffineGaussian
