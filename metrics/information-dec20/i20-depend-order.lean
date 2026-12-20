import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace CountMixture
open Finset Real

/-- Off the central count cube the baseline component alone dominates. -/
theorem exterior (l s g z a : ℝ) (hl : 0 ≤ l) (hs : 2 ≤ s) (hz : 1 ≤ z)
    (hg : g ≤ 2*l*s) (ha : 1 ≤ a) :
    let u := exp (-10*l*s+g)
    let v := exp (-8*l*s) + (a-1)*exp (-8*l*z)
    u ≤ v ∧ v - u ≤ a*exp (-8*l) := by
  dsimp
  have h : exp (-10*l*s+g) ≤ exp (-8*l*s) := exp_le_exp.mpr (by linarith)
  have hv : 0 ≤ (a-1)*exp (-8*l*z) :=
    mul_nonneg (sub_nonneg.mpr ha) (exp_pos _).le
  have h₁ : exp (-8*l*s) ≤ exp (-8*l) := exp_le_exp.mpr (by nlinarith)
  have h₂ : exp (-8*l*z) ≤ exp (-8*l) := exp_le_exp.mpr (by nlinarith)
  constructor
  · linarith
  · linarith [mul_le_mul_of_nonneg_left h₂ (sub_nonneg.mpr ha), exp_pos (-10*l*s+g)]

/-- On all remaining cube points the second component leaks little. -/
theorem central (l z a : ℝ) (hl : 0 ≤ l) (hz : 1 ≤ z) (ha : 1 ≤ a) :
    let v := 1 + (a-1)*exp (-8*l*z)
    1 ≤ v ∧ v - 1 ≤ a*exp (-8*l) := by
  dsimp
  have h : exp (-8*l*z) ≤ exp (-8*l) := exp_le_exp.mpr (by nlinarith)
  constructor
  · linarith [mul_nonneg (sub_nonneg.mpr ha) (exp_pos (-8*l*z)).le]
  · linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr ha), exp_pos (-8*l)]

/-- Domination survives normalization up to the excess partition ratio. -/
theorem normalize {X : Type} [Fintype X] (u v : X → ℝ)
    (hu : ∀ x, 0 < u x) (hv : ∀ x, u x ≤ v x)
    (Z : 0 < ∑ x, u x) (R : ℝ)
    (h : ∑ x, (v x-u x) ≤ R*(∑ x, u x)) (x : X) :
    u x / (∑ i, u i) ≤ (1+R)*(v x / (∑ i, v i)) := by
  have V := Z.trans_le (sum_le_sum (s := univ) fun i _ => hv i)
  rw [sum_sub_distrib] at h
  have bound : ∑ i, v i ≤ (1+R)*(∑ i, u i) := by linarith
  rw [← mul_div_assoc, div_le_div_iff₀ Z V]
  have hu' := hu x
  calc
    _ ≤ v x * (∑ i, v i) := mul_le_mul_of_nonneg_right (hv x) V.le
    _ ≤ v x * ((1+R)*(∑ i, u i)) := mul_le_mul_of_nonneg_left bound (hu'.le.trans (hv x))
    _ = _ := by ring

/-- The one-component lower bound uses the target mass of a row,
even when the other law gives its exterior zero probability. -/
theorem rowCharge {X : Type} [Fintype X] (p q : X → ℝ) (a b : ℝ)
    (ha : 0 ≤ a) (hq : ∀ x, 0 ≤ q x)
    (sp : ∑ x, p x = 1) (sq : ∑ x, q x = 1) :
    a * (∑ x, |p x - q x|) ≤ 2 * ∑ x, |a*p x - b*q x| := by
  have h : |a-b| ≤ ∑ x, |a*p x - b*q x| := by
    have H := abs_sum_le_sum_abs (fun x => a*p x - b*q x) univ
    rwa [sum_sub_distrib, ← mul_sum, ← mul_sum, sp, sq, mul_one, mul_one] at H
  have he (x : X) : a * |p x - q x| ≤ |a*p x - b*q x| + |a-b| * q x := by
    rw [← abs_of_nonneg ha, ← abs_mul]
    rw [abs_of_nonneg ha]
    have hh := abs_add_le (a*p x - b*q x) ((b-a)*q x)
    rw [abs_mul, abs_sub_comm b, abs_of_nonneg (hq x)] at hh
    convert hh using 2
    ring
  rw [mul_sum]
  have hs := sum_le_sum (s := univ) fun x _ => he x
  rw [sum_add_distrib, ← mul_sum univ q |a-b|, sq, mul_one] at hs
  linarith

#print axioms exterior
#print axioms central
#print axioms normalize
#print axioms rowCharge
end CountMixture
