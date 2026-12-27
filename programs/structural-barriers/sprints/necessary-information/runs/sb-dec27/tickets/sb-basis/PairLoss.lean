import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Conditional pair losses. All logarithms in this file are natural. -/

namespace PairedAnswers
open Real

private lemma tangent {x a : ℝ} (hx : 0 < x) (ha : 0 < a) :
    (log x - log a) * a ≤ x - a := by
  have h := log_le_sub_one_of_pos (div_pos hx ha)
  rw [log_div hx.ne' ha.ne'] at h
  apply (le_div_iff₀ ha).mp
  rw [sub_div, div_self ha.ne']
  exact h

/-- Equation (6) with masses u, v, w at losses 0, 1, 2. The variance is
    written using pairwise squared differences of independent copies. -/
theorem lossGap (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (mass : u + v + w = 1) :
    (v * (u + w) + 4 * u * w) / 25 ≤
      log (u + v/2 + w/4) + (v + 2*w) * log 2 := by
  let r := Real.sqrt (1/2)
  have hr : 0 < r := Real.sqrt_pos.mpr (by norm_num)
  have hr2 : r^2 = 1/2 := Real.sq_sqrt (by norm_num)
  have hr₀ : 7/10 ≤ r := by nlinarith
  have hr₁ : r ≤ 4/5 := by nlinarith
  have lr : 2 * log r = -log 2 := by
    have h := Real.log_pow r 2
    rw [hr2, log_div one_ne_zero (by norm_num), log_one] at h
    norm_num at h
    exact h.symm
  let a := u + v*r + w/2
  let b := u + v/2 + w/4
  have ha : 0 < a := by
    dsimp [a]
    linarith only [mass, hu, hv, mul_le_mul_of_nonneg_left hr₀ hv]
  have hb : 0 < b := by dsimp [b]; linarith
  have hb₁ : b ≤ 1 := by dsimp [b]; linarith
  have hmean : -(v + 2*w) * log 2 ≤ 2 * log a := by
    have h₀ := tangent zero_lt_one ha
    rw [log_one] at h₀
    have h₂ := tangent (show (0:ℝ) < 1/2 by norm_num) ha
    rw [log_div one_ne_zero (by norm_num), log_one] at h₂
    apply le_of_mul_le_mul_right _ ha
    have h := add_le_add (add_le_add (mul_le_mul_of_nonneg_left h₀ hu)
      (mul_le_mul_of_nonneg_left (tangent hr ha) hv)) (mul_le_mul_of_nonneg_left h₂ hw)
    have hsum : v * log r * a - w * log 2 * a ≤ log a * a := by
      calc
        v * log r * a - w * log 2 * a =
            u * ((0 - log a) * a) + v * ((log r - log a) * a) +
            w * ((0 - log 2 - log a) * a) + (u+v+w)*(log a * a) := by ring
        _ ≤ u * (1-a) + v * (r-a) + w * (1/2-a) + (u+v+w)*(log a * a) :=
          add_le_add h (le_refl _)
        _ = (u+v*r+w/2) - (u+v+w)*a + (u+v+w)*(log a * a) := by ring
        _ = log a * a := by rw [mass, show u+v*r+w/2 = a from rfl]; ring
    have hl : 2 * log r * v * a = -log 2 * v * a := by rw [lr]
    linarith only [hsum, hl]
  have decomp : b - a^2 = u*v*(1-r)^2 + v*w*(r-1/2)^2 + u*w/4 := by
    have eq : b = u + v*r^2 + w/4 := by rw [hr2]; dsimp [b]; ring
    calc
      b - a^2 = (u + v*r^2 + w/4) * (u+v+w) - a^2 := by rw [← eq, mass, mul_one]
      _ = _ := by dsimp [a]; ring
  have hu₀ : (1:ℝ)/25 ≤ (1-r)^2 := by nlinarith
  have hw₀ : (1:ℝ)/25 ≤ (r-1/2)^2 := by nlinarith
  have bound : (v*(u+w)+4*u*w)/25 ≤ b - a^2 := by
    linarith only [decomp, mul_nonneg hu hw,
      mul_le_mul_of_nonneg_left hu₀ (mul_nonneg hu hv),
      mul_le_mul_of_nonneg_left hw₀ (mul_nonneg hv hw)]
  have gap : b - a^2 ≤ 1 - a^2 / b := by
    have hvar : 0 ≤ b - a^2 := by
      rw [decomp]
      exact add_nonneg (add_nonneg (mul_nonneg (mul_nonneg hu hv) (sq_nonneg _))
        (mul_nonneg (mul_nonneg hv hw) (sq_nonneg _)))
        (div_nonneg (mul_nonneg hu hw) (by norm_num))
    rw [le_sub_comm, div_le_iff₀ hb]
    linarith only [mul_le_of_le_one_right hvar hb₁]
  have ht := log_le_sub_one_of_pos (div_pos (pow_pos ha 2) hb)
  rw [log_div (pow_pos ha 2).ne' hb.ne', log_pow, Nat.cast_ofNat] at ht
  change _ ≤ log b + _
  linarith only [bound, gap, ht, hmean]

/-- The conditional mean square minus the squared conditional mean in (2).
    h is the match probability for B, p is the error probability for A. -/
def variance (h p : ℝ) := 1-h + 4*h*p - (1-h + 2*h*p)^2

/-- Equations (4) and (6) on a physical product posterior. -/
theorem charge (h p : ℝ) (h₀ : 0 ≤ h) (h₁ : h ≤ 1) (p₀ : 0 ≤ p) (p₁ : p ≤ 1) :
    max (h*(1-h)) (4*h*p*(1-p)) ≤ variance h p ∧
    variance h p / 25 ≤ log (h*(1-p) + (1-h)/2 + h*p/4) + (1-h + 2*h*p)*log 2 := by
  have hv : variance h p = h*(1-h) + 4*h^2*p*(1-p) := by unfold variance; ring
  have hv' : variance h p = 4*h*p*(1-p) + h*(1-h)*(1-2*p)^2 := by unfold variance; ring
  constructor
  · refine max_le ?_ ?_
    · rw [hv]
      exact le_add_of_nonneg_right (mul_nonneg (mul_nonneg (mul_nonneg
        (by norm_num) (sq_nonneg _)) p₀) (sub_nonneg.mpr p₁))
    · rw [hv']
      exact le_add_of_nonneg_right (mul_nonneg (mul_nonneg h₀
        (sub_nonneg.mpr h₁)) (sq_nonneg _))
  · have gap := lossGap (h*(1-p)) (1-h) (h*p) (mul_nonneg h₀ (sub_nonneg.mpr p₁))
      (sub_nonneg.mpr h₁) (mul_nonneg h₀ p₀) (by ring)
    linarith only [hv, gap]

/-- The fixed-schedule step of (10) after conditioning on absolute gaps. -/
theorem fixed (k v : ℝ) (hk : 0 ≤ k) (hv : 0 ≤ v) (hv' : v ≤ 1/4) :
    v ≤ (18/5)*k*v + (81/25)*(k-5/9)^2 := by
  by_cases h : 5/18 ≤ k
  · nlinarith only [mul_le_mul_of_nonneg_right h hv, sq_nonneg (k-5/9)]
  · nlinarith only [mul_nonneg hk hv, hv', h, sq_nonneg (k-5/18)]

#print axioms lossGap
#print axioms charge
#print axioms fixed

end PairedAnswers
