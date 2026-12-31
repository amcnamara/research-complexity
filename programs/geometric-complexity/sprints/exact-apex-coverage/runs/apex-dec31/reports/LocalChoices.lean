import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexLocal
open Finset

variable {I J : Type*} [Fintype I]

private theorem sumQuot (a : I → ℝ) (c : ℝ) :
    (∑ i, a i) / c = ∑ i, a i / c := by
  simp only [div_eq_mul_inv, Finset.sum_mul]

/-- If the two moment polytopes are separated, the nonnegative row
    test dominates a quadratic with far mean one after rescaling. -/
theorem separator (f q ρ : I → ℝ) (a c gap : ℝ)
    (hρ : ∑ i, ρ i = 1) (hzero : ∑ i, ρ i * q i = 0)
    (ha : 0 ≤ a) (hc : 0 < c) (hg : 0 < gap)
    (hsep : ∀ i, c*a + gap + q i ≤ f i) :
    let s := c*a + gap
    0 < s ∧ c*(a/s) ≤ 1 ∧
    (∑ i, ρ i * ((s + q i)/s)) = 1 ∧
    ∀ i, (s + q i)/s ≤ f i/s := by
  let s := c*a + gap
  have hs : 0 < s := add_pos_of_nonneg_of_pos (mul_nonneg hc.le ha) hg
  refine ⟨hs, ?_, ?_, fun i => div_le_div_of_nonneg_right (hsep i) hs.le⟩
  · rw [← mul_div_assoc, div_le_iff₀ hs]
    unfold s
    linarith
  · simp_rw [← mul_div_assoc, mul_add]
    rw [← sumQuot, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.sum_mul, ← Finset.sum_mul, hρ, hzero, one_mul, one_mul, add_zero, div_self hs.ne']

/-- Conditional far mass at one forces capped expectation. -/
theorem capped (ρ f q : I → ℝ) (hρ : ∀ i, 0 ≤ ρ i)
    (hf : ∀ i, 0 ≤ f i) (hle : ∀ i, q i ≤ f i) :
    ∑ i, (if 1 ≤ q i then ρ i else 0) ≤ ∑ i, ρ i * min (f i) 1 := by
  apply sum_le_sum
  intro i _
  split
  next hi => rw [min_eq_right (hi.trans (hle i)), mul_one]
  next => exact mul_nonneg (hρ i) (le_min (hf i) zero_le_one)

/-- The cap inequality gives the exceptional column bound. -/
theorem columns (p bad near far err : ℝ)
    (hfar : p*bad ≤ far) (hnear : near ≤ p*bad/4)
    (hcap : 3*far/4 ≤ near + err) : p*bad ≤ 2*err := by
  linarith

/-- On any cell, all affine readings commute with the signed average.
    The mass is itself an extra feature. -/
theorem commute (μ ν f : I → ℝ) (c : ℝ) :
    (∑ i, (((c+1)*μ i - ν i)/c)*f i) =
    ((c+1)*(∑ i, μ i*f i) - ∑ i, ν i*f i)/c := by
  simp_rw [div_mul_eq_mul_div, sub_mul, mul_assoc]
  rw [← sumQuot, Finset.sum_sub_distrib, ← Finset.mul_sum]

theorem cell (μ ν : I → ℝ) (f : J → I → ℝ) (c : ℝ) (hc : 0 < c)
    (hne : ∀ j, 0 ≤ ∑ i, μ i * f j i)
    (hdom : ∀ j, ∑ i, ν i * f j i ≤ c * ∑ i, μ i * f j i) :
    ∀ j, 0 ≤ ∑ i, (((c+1)*μ i - ν i)/c)*f j i := by
  intro j
  rw [commute]
  apply div_nonneg _ hc.le
  have hd := hdom j
  have hn := hne j
  linarith

theorem outside (μ ν f : I → ℝ) (c t : ℝ) (hc : 0 < c) (ht : 0 < t)
    (hz : ∑ i, μ i * f i = 0) (hfar : ∑ i, ν i * f i = t^2) :
    (∑ i, (((c+1)*μ i - ν i)/c)*f i) < 0 := by
  rw [commute, hz, hfar, mul_zero, zero_sub]
  exact div_neg_of_neg_of_pos (neg_neg_of_pos (pow_pos ht _)) hc

#print axioms separator
#print axioms capped
#print axioms columns
#print axioms commute
#print axioms cell
#print axioms outside
end ApexLocal
