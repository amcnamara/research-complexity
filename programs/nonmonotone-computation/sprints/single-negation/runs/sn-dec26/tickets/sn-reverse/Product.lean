import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Pointwise and finite-sum inequalities for the support obstruction. -/
namespace ReverseProduct

-- x and y are the smaller and larger of the two error probabilities.
-- b is their intersection under the original joint law.
theorem independent (x y b c w : ℝ) (hx : 0 ≤ x) (hxy : x ≤ y) (hb : b ≤ x)
    (hc : 0 ≤ c) (root : c*(2+c) = 1)
    (w0 : 0 ≤ w) (good : 1 - x - y - c*b ≤ w) :
    1 - x - y - x*y ≤ 2*w := by
  have h : 1 - x - y - c*x ≤ w := by nlinarith
  by_cases ht : c ≤ y
  · nlinarith [mul_nonneg hx (sub_nonneg.mpr ht)]
  · have upper : c ≤ 1 := by nlinarith [sq_nonneg c]
    have step : (2+c)*(c-y) ≤ w := by
      nlinarith [mul_nonneg hc (sub_nonneg.mpr hxy)]
    have le : x*(c-y) ≤ (2+c)*(c-y) :=
      mul_le_mul_of_nonneg_right (by linarith) (by linarith)
    linarith

-- A single joint binary test shows that a larger c cannot work at w = 0.
theorem sharp (c t : ℝ) (hc : 0 < c) (h : 1 < c*(2+c))
    (ht : (2+c)*t = 1) : 1-2*t-c*t = 0 ∧ 0 < 1-2*t-t*t := by
  have tp : 0 < t := by
    by_contra! hz
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hc.le hz]
  have tlt : t < c := by
    by_contra! hz
    nlinarith [mul_nonneg hc.le (sub_nonneg.mpr hz)]
  constructor
  · linarith
  · nlinarith [mul_pos tp (sub_pos.mpr tlt)]

theorem curvature (m v : ℝ) (hm : 1 ≤ m) (hm' : m ≤ 2)
    (hv : 1 ≤ v) (hv' : v ≤ 2) :
    (v-m)^2/4 ≤ m * (1/v) - 1 + (v-m)/m := by
  have mp : 0 < m := by linarith
  have vp : 0 < v := by linarith
  have h : m*v ≤ 4 := by nlinarith
  have id : m * (1/v) - 1 + (v-m)/m = (v-m)^2 / (m*v) := by
    field_simp
    ring
  rw [id]
  exact div_le_div_of_nonneg_left (sq_nonneg _) (mul_pos mp vp) h

variable {I : Type} [Fintype I]

theorem reciprocal (p v : I → ℝ) (hp : ∀ i, 0 ≤ p i)
    (one : ∑ i, p i = 1) (lo : ∀ i, 1 ≤ v i) (hi : ∀ i, v i ≤ 2)
    (m : ℝ) (avg : ∑ i, p i * v i = m) :
    1 + (∑ i, p i * (v i - m)^2) / 4 ≤ m * ∑ i, p i * (1/v i) := by
  have low : 1 ≤ m := by
    have h := Finset.sum_le_sum (s := Finset.univ)
      (fun i _ => mul_le_mul_of_nonneg_left (lo i) (hp i))
    simpa only [mul_one, one, avg] using h
  have high : m ≤ 2 := by
    have h := Finset.sum_le_sum (s := Finset.univ)
      (fun i _ => mul_le_mul_of_nonneg_left (hi i) (hp i))
    simpa only [avg, ← Finset.sum_mul, one, one_mul] using h
  have atPoint (i : I) : p i * (v i-m)^2 * (1/4) ≤
      m * (p i * (1/v i)) - p i + (p i * v i - p i * m) * (1/m) := by
    have step := mul_le_mul_of_nonneg_left (curvature m (v i) low high (lo i) (hi i)) (hp i)
    simp only [div_eq_mul_inv] at step ⊢
    linarith
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ => atPoint i
  rw [← Finset.sum_mul, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, one, ← Finset.sum_mul, Finset.sum_sub_distrib, avg,
    ← Finset.sum_mul, one, one_mul, sub_self, zero_mul, add_zero] at h
  linarith

theorem productScore (p q : ℝ) :
    p - q - q*(1-p) = 2 - (2-p)*(1+q) := by ring

-- u is the mean reciprocal, m the mean, a and b the two selected means.
theorem split (w u m a b r t l : ℝ) (hw : 0 ≤ w) (hw' : w ≤ 1)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 2)
    (loss : 0 ≤ l*t) (var : 1 + t^2/4 ≤ m*u)
    (left : u-l*t ≤ a) (right : m-l*t ≤ b)
    (cof : (2-w)*a ≤ r) :
    2-r*b ≤ w + 18*l^2 := by
  have first : u*b - 2*(l*t) ≤ a*b := by
    linarith [mul_le_mul_of_nonneg_right left hb, mul_le_mul_of_nonneg_left hb' loss]
  have second : m*u - l*t ≤ u*b := by
    linarith [mul_le_mul_of_nonneg_right right hu, mul_le_mul_of_nonneg_left hu' loss]
  have good : 1 - 9*l^2 ≤ a*b := by nlinarith [sq_nonneg (t-6*l)]
  have h := mul_le_mul_of_nonneg_left good (show 0 ≤ 2-w by linarith)
  nlinarith [mul_le_mul_of_nonneg_right cof hb, mul_nonneg hw (sq_nonneg l)]

#print axioms independent
#print axioms sharp
#print axioms reciprocal
#print axioms productScore
#print axioms split
end ReverseProduct
