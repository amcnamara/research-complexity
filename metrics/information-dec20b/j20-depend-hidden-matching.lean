import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace HiddenMatching

theorem increment (z w b : ℝ) :
    (z*(1+b)*w + z*(1-b)*w)/2 = z*w ∧
    ((z*(1+b))^2 + (z*(1-b))^2)/2 = z^2*(1+b^2) := by
  constructor <;> ring

-- The finite measure is the product of the uniform index and null histories.
-- z is the likelihood through the previous batch, a the first crossing flag.
theorem crossing {ι : Type} [Fintype ι] (p z a : ι → ℝ)
    (h : ∀ i, 0 ≤ p i) (c v : ℝ) (hc : 0 < c)
    (hz : ∑ i, p i * z i ^ 2 ≤ c * v)
    (ha : c * ∑ i, p i * a i ^ 2 ≤ v) :
    ∑ i, p i * z i * a i ≤ v := by
  have aux : 2*c*(∑ i, p i * z i * a i) ≤
      (∑ i, p i * z i ^ 2) + c*(c * ∑ i, p i * a i ^ 2) := by
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    nlinarith [mul_nonneg (h i) (sq_nonneg (z i-c*a i))]
  apply le_of_mul_le_mul_left _ hc
  linarith [mul_le_mul_of_nonneg_left ha hc.le]

-- q represents 2^(j-2), u the current reversed logarithm.
theorem batch (q u L x a : ℝ) (hq : 0 ≤ q) (hl : 16 ≤ L)
    (hu : q*L ≤ u) (ha : a ≤ L/4096) (hx : 0 ≤ x)
    (he : u^2/8 ≤ x) :
    2 * (256 * (16*q^2) * a * x) ≤ x^2 := by
  have hh : 0 ≤ q*L := mul_nonneg hq (by linarith)
  have hh' : (q*L)^2 ≤ u^2 := by nlinarith
  have h1 : 2 * (256 * (16*q^2) * a) ≤ x := by
    nlinarith [mul_le_mul_of_nonneg_left ha (sq_nonneg q),
      mul_nonneg (sq_nonneg q) (show 0 ≤ L*(L-16) by nlinarith)]
  nlinarith [mul_le_mul_of_nonneg_right h1 hx]

#print axioms increment
#print axioms crossing
#print axioms batch

end HiddenMatching
