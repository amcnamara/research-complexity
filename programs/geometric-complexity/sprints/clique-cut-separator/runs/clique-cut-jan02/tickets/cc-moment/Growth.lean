import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConditionalGrowth
open Finset

/-- Miss-branch amplification. u is the weighted second moment of the
    nonnegative deficits in the miss branch, d the parent's deficit. -/
theorem miss (p d u : ℝ) (hp : p < 1)
    (hj : d^2 ≤ (1-p)*u) : (1+p)*d^2 ≤ u := by
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hp)
  nlinarith [sq_nonneg (p*d)]

/-- Sum the gains over a uniform coordinate, using the selected-mask
    marginal sum. The contributions g already include both branches. -/
theorem uniform {ι : Type*} (s : Finset ι) (p g : ι → ℝ) (d : ℝ)
    (hm : 1 ≤ ∑ i ∈ s, p i)
    (h : ∀ i ∈ s, (1+p i)*d^2 ≤ g i) :
    ((s.card : ℝ)+1)*d^2 ≤ ∑ i ∈ s, g i := by
  calc
    _ ≤ ((s.card : ℝ)+∑ i ∈ s, p i)*d^2 :=
      mul_le_mul_of_nonneg_right (add_le_add le_rfl hm) (sq_nonneg d)
    _ = ∑ i ∈ s, (1+p i)*d^2 := by
      rw [← sum_mul, sum_add_distrib]
      simp
    _ ≤ _ := sum_le_sum h

/-- The cap comparison used to amplify the first power as well. -/
theorem triple (j : ℝ) :
    let g := (j-1)*(j-2)/2
    g = g^2 + (3-j)*j*g/2 := by
  dsimp
  ring

theorem linearGain (r v w u a : ℝ) (hu : 0 ≤ u)
    (hv : 0 ≤ v) (hc : w ≤ r*v)
    (hi : a = u + (3*v-w)/2) (h : 3 ≤ r) :
    2*max 0 (-a) ≤ (r-3)*v := by
  have hp := mul_nonneg (sub_nonneg.mpr h) hv
  rcases le_total 0 (-a) with ha | ha
  · rw [max_eq_right ha]; linarith
  · rw [max_eq_left ha]; linarith

/-- Off-diagonal loss of the diluted transversal is positive. -/
theorem dilute (q η s : ℝ) (hq : -(1/8) ≤ q) (he : 0 ≤ η)
    (hh : η ≤ 1/2) (hs : s ≥ η) :
    0 ≤ (1-η^2)*s + η^2*q := by
  have h₁ : η^2 ≤ 1/4 := by nlinarith
  have h₂ := mul_le_mul_of_nonneg_left hs (show 0 ≤ 1-η^2 by linarith)
  have h₃ := mul_le_mul_of_nonneg_left hq (sq_nonneg η)
  have h₄ := mul_le_mul_of_nonneg_left h₁ he
  nlinarith

#print axioms miss
#print axioms uniform
#print axioms triple
#print axioms linearGain
#print axioms dilute
end ConditionalGrowth
