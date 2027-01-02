import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProductPencil

/-- An omitted factor between q and 2q bounds each chosen factor by q/4. -/
theorem small_factor (e x y q s : ℝ) (hq : 0 < q) (hx : 0 ≤ x)
    (he : 0 ≤ e) (he' : 32*e ≤ 1) (hy : y ≤ 2*q)
    (hs : 7*s ≤ 8*q) (ha : q-s+(1-e)*x ≤ e*y) : 4*x < q := by
  nlinarith [mul_le_mul_of_nonneg_right he' hx,
    mul_le_mul_of_nonneg_right he' hq.le, mul_le_mul_of_nonneg_left hy he]

/-- Comparison with the singleton when q is greater than four times e*y. -/
theorem no_close_skip (q y e s w : ℝ) (hq : 0 < q) (hy : q ≤ y)
    (he : 4*e*y < q) (hs : 7*s ≤ 8*q) (hw : 4*w ≤ q*s) :
    q*s - s^2/2 + w/2 < y*(q-e*y) := by
  nlinarith [sq_nonneg (q-s), mul_lt_mul_of_pos_right he (lt_of_lt_of_le hq hy),
    mul_le_mul_of_nonneg_left hy hq.le, mul_le_mul_of_nonneg_left hs hq.le]

/-- Two opposite child parameters give a small secant for the new remainder. -/
theorem small_secant (a b u v l r δ : ℝ) (hu : 0 ≤ u) (huv : u ≤ v)
    (hv : 0 < v) (hvδ : v ≤ δ) (hgap : v ≤ 2*(b-a))
    (hl : |l| ≤ u^2) (hr : |r| ≤ v^2) : |r-l| ≤ 4*δ*(b-a) := by
  obtain ⟨hl₁,hl₂⟩ := abs_le.mp hl
  obtain ⟨hr₁,hr₂⟩ := abs_le.mp hr
  have hsq : u^2 ≤ v^2 := by nlinarith
  have h : 2*v^2 ≤ 4*δ*(b-a) := by
    have hδ := hv.le.trans hvδ
    nlinarith [mul_le_mul_of_nonneg_left hgap hδ, mul_le_mul_of_nonneg_right hvδ hv.le]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- The exact slope of a quadratic. -/
theorem secant (A B C u v : ℝ) :
    (A*v^2+B*v+C)-(A*u^2+B*u+C) = (A*(u+v)+B)*(v-u) := by ring

/-- Small slopes on two disjoint intervals bound the slope across their gap. -/
theorem between (A B x y z w d : ℝ) (hx : x ≤ y) (hy : y ≤ z) (hz : z ≤ w)
    (hl : |A*(x+y)+B| ≤ d) (hr : |A*(z+w)+B| ≤ d) :
    |A*(y+z)+B| ≤ d := by
  obtain ⟨hl₁,hl₂⟩ := abs_le.mp hl
  obtain ⟨hr₁,hr₂⟩ := abs_le.mp hr
  rcases le_total 0 A with ha|ha
  · have h₁ := mul_le_mul_of_nonneg_left (show x+y ≤ y+z by linarith) ha
    have h₂ := mul_le_mul_of_nonneg_left (show y+z ≤ z+w by linarith) ha
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  · have h₁ := mul_le_mul_of_nonpos_left (show x+y ≤ y+z by linarith) ha
    have h₂ := mul_le_mul_of_nonpos_left (show y+z ≤ z+w by linarith) ha
    exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- A unit square contribution cannot be bridged by these slopes. -/
theorem jump (l r s t k δ : ℝ) (hδ : 0 ≤ δ)
    (he : 100*k*δ = 1) (hl : l ≤ 1/64) (hr : 1/4 - 1/64 ≤ r)
    (hst : t-s ≤ 2*k) (h : r-l ≤ 5*δ*(t-s)) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hst hδ]

#print axioms small_factor
#print axioms no_close_skip
#print axioms small_secant
#print axioms secant
#print axioms between
#print axioms jump

end ProductPencil
