import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite free-score inequality for unequal density powers, used in (13).
The support and correlation arguments are separate. -/
namespace AdaptiveMasks

lemma logCost {f x : ℝ} (hf : 0 ≤ f) (hf' : f ≤ 1/2) (hx : 0 ≤ x) (hx' : x ≤ 1) :
    Real.log (1 + f*(2*x-1)) ≤ f*(2*x-1) - (f*(2*x-1))^2/2 + 2*f^3 := by
  let b := -(f*(2*x-1))
  have bsmall : |b| ≤ f := by
    unfold b
    rw [abs_neg, abs_mul, abs_of_nonneg hf]
    exact mul_le_of_le_one_right hf (abs_le.mpr ⟨by linarith, by linarith⟩)
  have h : |b| < 1 := by linarith
  have sum := (le_abs_self _).trans (Real.abs_log_sub_add_sum_range_le h 2)
  have tail : |b|^3/(1-|b|) ≤ 2*f^3 := by
    rw [div_le_iff₀ (by linarith : 0 < 1-|b|)]
    have hb : 1/2 ≤ 1-|b| := by linarith
    have h3 : 0 ≤ f^3 := pow_nonneg hf _
    linarith only [pow_le_pow_left₀ (abs_nonneg b) bsmall 3, mul_le_mul_of_nonneg_left hb h3]
  have q := sum.trans tail
  norm_num [Finset.sum_range_succ, b, sub_neg_eq_add] at q
  linarith only [q]

lemma sideCost {f u a x : ℝ} (hf : 0 ≤ f) (hf' : f ≤ 1/2)
    (hx : 0 ≤ x) (hx' : x ≤ 1) (hu : 0 ≤ u) (balance : u*f = a) :
    u*Real.log (1 + f*(2*x-1)) ≤ a*((2*x-1) - f*(2*x-1)^2/2 + 2*f^2) := by
  rw [← balance]
  linarith only [mul_le_mul_of_nonneg_left (logCost hf hf' hx hx') hu]

theorem weighted {u v a f g d x y : ℝ}
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hf : 0 ≤ f) (hg : 0 ≤ g) (small : f + g ≤ 1/2)
    (balanceA : u*f = a) (balanceB : v*g = a)
    (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 ≤ y) (hy' : y ≤ 1)
    (hd : 0 ≤ d) (gap : d*(x*y) ≤ 1-x-y) :
    a * (min ((f+g)/2) ((1-f-g)*d/2) - 2*(f^2+g^2)) ≤
      -(u*Real.log (1+f*(2*x-1)) + v*Real.log (1+g*(2*y-1))) := by
  have xy := mul_nonneg hx hy
  have hR : 0 ≤ 1-x-y := (mul_nonneg hd xy).trans gap
  have cap : 4*(x*y) ≤ 1 := by
    have hsum : x+y ≤ 1 := by linarith
    linarith only [sq_nonneg (x-y), mul_le_mul_of_nonneg_right hsum (add_nonneg hx hy), hsum]
  let m := min ((f+g)/2) ((1-f-g)*d/2)
  have bound : m ≤ (f+g)/2*(1-4*(x*y)) + (1-f-g)*d/2 * (4*(x*y)) := by
    have s : m ≤ (f+g)/2 := min_le_left _ _
    have t : m ≤ (1-f-g)*d/2 := min_le_right _ _
    linarith only [mul_le_mul_of_nonneg_right s (sub_nonneg.mpr cap),
      mul_le_mul_of_nonneg_right t (show 0 ≤ 4*(x*y) by linarith)]
  have remA := mul_nonneg (mul_nonneg hf (sub_nonneg.mpr hx')) hR
  have remB := mul_nonneg (mul_nonneg hg (sub_nonneg.mpr hy')) hR
  have price : m ≤ 2*(1-x-y) + (f*(2*x-1)^2 + g*(2*y-1)^2)/2 := by
    linarith only [bound, remA, remB,
      mul_le_mul_of_nonneg_left gap (show 0 ≤ 1-f-g by linarith)]
  have ha : 0 ≤ a := balanceA ▸ mul_nonneg hu hf
  have A := sideCost hf (by linarith) hx hx' hu balanceA
  have B := sideCost hg (by linarith) hy hy' hv balanceB
  linarith only [A, B, mul_le_mul_of_nonneg_left price ha]

#print axioms weighted

end AdaptiveMasks
