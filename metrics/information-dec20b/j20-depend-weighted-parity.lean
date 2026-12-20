import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace WeightedParity

/-- A tangent at one applied after taking a square root. -/
theorem logRoot (x : ℝ) (hx : 0 < x) :
    2 * (Real.sqrt x - 1) / Real.sqrt x ≤ Real.log x := by
  have hs := Real.sqrt_pos.2 hx
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hs)
  rw [Real.log_inv, Real.log_sqrt hx.le] at h
  rw [div_le_iff₀ hs]
  nlinarith [mul_le_mul_of_nonneg_right h hs.le, mul_inv_cancel₀ hs.ne']

/-- Endpoint comparison needed in scalar inequality (6). -/
theorem endpoint (u : ℝ) (h : 1 ≤ u) (hu : u^2 ≤ 3) :
    0 ≤ u^2 * Real.log u + Real.log (2-u) := by
  have hl : 0 < u := by linarith
  have hu' : u ≤ 1733/1000 := by nlinarith
  have hu'' : 0 < 2-u := by linarith
  let a := Real.sqrt u
  let b := Real.sqrt (u*(2-u))
  have ha : a^2 = u := Real.sq_sqrt hl.le
  have hb : b^2 = u*(2-u) := Real.sq_sqrt (mul_pos hl hu'').le
  have ha' : 0 < a := Real.sqrt_pos.2 hl
  have hb' : 0 < b := Real.sqrt_pos.2 (mul_pos hl hu'')
  have h1 : a ≤ 33/25 := by nlinarith
  have h2 : 17/25 ≤ b := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hu') (sub_nonneg.mpr h)]
  have h3 : 44/25 * (a*(a+1)) ≤ 2*(u+1) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h1)
      (show 0 ≤ 44 - 6*(33/25 + a) by linarith)]
  have h4 : 2 ≤ 44/25 * (b*(b+1)) := by nlinarith
  have lo : 44/25 * (u-1)^2 ≤ (u^2-1)*Real.log u := by
    apply le_trans _ (mul_le_mul_of_nonneg_left (logRoot u hl)
      (show 0 ≤ u^2-1 by nlinarith))
    change _ ≤ (u^2-1)*(2*(a-1)/a)
    rw [← mul_div_assoc, le_div_iff₀ ha']
    apply le_of_mul_le_mul_right _ (show 0 < a+1 by linarith)
    have h5 := mul_le_mul_of_nonneg_right h3 (sq_nonneg (u-1))
    linear_combination h5 - 2*(u^2-1)*ha
  have hi : -(44/25)*(u-1)^2 ≤ Real.log (u*(2-u)) := by
    apply le_trans _ (logRoot _ (mul_pos hl hu''))
    change _ ≤ 2*(b-1)/b
    rw [le_div_iff₀ hb']
    apply le_of_mul_le_mul_right _ (show 0 < b+1 by linarith)
    have h5 := mul_le_mul_of_nonneg_right h4 (sq_nonneg (u-1))
    linear_combination h5 - 2*hb
  rw [Real.log_mul hl.ne' hu''.ne'] at hi
  nlinarith

/-- Pointwise crossing inequality in natural logs. -/
theorem crossing (x y : ℝ) (hx : 1/3 ≤ x) (hu : x ≤ 1) (hy : 0 < y) :
    (1/3-y)*x*Real.log (3*x) ≤
      2/3*(x*Real.log (2*x/(x+y)) + y*Real.log (2*y/(x+y))) := by
  let u := Real.sqrt (3*x)
  have hp : 0 < x := by linarith
  have hs : u^2 = 3*x := Real.sq_sqrt (by linarith)
  have hu0 : 0 < u := Real.sqrt_pos.2 (by linarith)
  have hu1 : 1 ≤ u := by nlinarith
  have hu2 : 0 < 2-u := by nlinarith
  have hb := endpoint u hu1 (by nlinarith)
  have aux : ∀ v t : ℝ, 0 < v → 0 < t →
      v*Real.log t - v*Real.log (2*v/(x+y)) ≤ t*(x+y)/2 - v := by
    intro v t hv ht
    have H := Real.log_le_sub_one_of_pos
      (show 0 < t / (2*v/(x+y)) by positivity)
    rw [Real.log_div ht.ne' (by positivity)] at H
    have he : v*(t/(2*v/(x+y))) = t*(x+y)/2 := by field_simp; ring
    nlinarith [mul_le_mul_of_nonneg_left H hv.le]
  have lg : Real.log (3*x) = 2 * Real.log u := by
    rw [← hs, Real.log_pow]
    norm_num
  rw [lg]
  have h1 := aux x u hp hu0
  have h2 := aux y (2-u) hy hu2
  rw [hs] at hb
  nlinarith [mul_nonneg hy.le hb]

theorem twoSplits (h e d r b : ℝ) (hr : 0 ≤ r) (hb : b ≤ 1/16)
    (hs : h ≤ d + 2*b*r) (ho : (1-4*b)*r ≤ 2*e + 2*d) :
    h ≤ e/3 + 4*d/3 := by
  nlinarith [mul_le_mul_of_nonneg_right hb hr]

theorem entropy (h e e' d H m j : ℝ) (h1 : h ≤ e/3 + 8*d/3)
    (h2 : e ≤ e') (h3 : j ≤ e')
    (h4 : 2*H ≤ h + 2*m + (H-m)/3 + 2*j/3 - e') :
    H ≤ m + 8*d/5 := by linarith

theorem allocationSlack : (32:ℕ)^4 < 2 * 27^4 := by norm_num

theorem tail (j cost loss a : ℝ)
    (h1 : cost + a < j) (h2 : j - loss ≤ cost + 8*loss/5) :
    5*a/13 < loss := by linarith

#print axioms twoSplits
#print axioms entropy
#print axioms allocationSlack
#print axioms tail
#print axioms logRoot
#print axioms endpoint
#print axioms crossing
end WeightedParity
