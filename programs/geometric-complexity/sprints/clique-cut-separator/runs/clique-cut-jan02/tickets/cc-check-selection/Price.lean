import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset Real

namespace SelectionPrice

/-- A protected edge can be charged at any clipping factor in [0,1]. -/
theorem clip {a m z t : ℝ} (ha : 0 ≤ a) (hm : 0 ≤ m) (ht : 0 ≤ t) (ht' : t ≤ 1) :
    t * z + a / 2 * (t * m) ≤ max 0 (z + a * m) := by
  have h := mul_le_mul_of_nonneg_right ht' (le_max_left 0 (z + a*m))
  have h' := mul_le_mul_of_nonneg_left (le_max_right 0 (z + a*m)) ht
  linarith [mul_nonneg ht (mul_nonneg ha hm)]

private theorem log_bound (u : ℝ) (hu : u ≤ 1/2) :
    -u - 2*u^2 ≤ log (1-u) := by
  have hp : 0 < 1-u := by linarith
  have hi : (1-u)⁻¹ ≤ 1+u+2*u^2 := by
    apply (inv_le_iff_one_le_mul₀ hp).mpr
    linarith [mul_nonneg (sq_nonneg u) (show 0 ≤ 1-2*u by linarith)]
  linarith [one_sub_inv_le_log_of_pos hp]

private theorem one_factor {a w x : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hw : w ≤ 1) (hx : |x| ≤ w) :
    0 < 1 - a/8*x ∧
    -(a/8)*x - (a^2/32)*w ≤ log (1-a/8*x) := by
  have hu : a/8*x ≤ 1/2 := by
    linarith [mul_le_mul_of_nonneg_left ((le_abs_self x).trans (hx.trans hw)) ha]
  have hx' : x^2 ≤ w := by
    have b := mul_le_mul_of_nonneg_left (hx.trans hw) (abs_nonneg x)
    rw [← sq, sq_abs, mul_one] at b
    exact b.trans hx
  constructor
  · linarith
  · linarith [log_bound _ hu, mul_le_mul_of_nonneg_left hx' (sq_nonneg a)]

variable {I : Type*} [Fintype I]

/-- On the bad event the product of affine factors is large. -/
theorem certificate {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (w x : I → ℝ) (hw : ∀ i, w i ≤ 1) (hx : ∀ i, |x i| ≤ w i)
    (bad : (∑ i, (x i + a/2 * w i)) ≤ 0) :
    exp (a^2/32 * ∑ i, w i) ≤ ∏ i, (1-a/8*x i) := by
  have h (i : I) := one_factor ha ha' (hw i) (hx i)
  have hp : 0 < ∏ i, (1-a/8*x i) := prod_pos fun i _ => (h i).1
  have hb := sum_le_sum (s := univ) (fun i _ => (h i).2)
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, ← log_prod _ _ (fun i _ => (h i).1.ne')] at hb
  rw [sum_add_distrib, ← mul_sum] at bad
  have hl : a^2/32 * ∑ i, w i ≤ log (∏ i, (1-a/8*x i)) := by
    linarith [mul_nonpos_of_nonneg_of_nonpos ha bad]
  exact (exp_le_exp.mpr hl).trans_eq (exp_log hp)

variable [DecidableEq I] {Ω : I → Type*} [∀ i, Fintype (Ω i)]

/-- For finite independent samples the certificate has mean one. -/
theorem unit_mean (a : ℝ) (p x : ∀ i, Ω i → ℝ)
    (mass : ∀ i, ∑ j, p i j = 1) (center : ∀ i, ∑ j, p i j * x i j = 0) :
    (∑ ω : ∀ i, Ω i, (∏ i, p i (ω i)) * ∏ i, (1-a/8*x i (ω i))) = 1 := by
  have one (i : I) : (∑ j, p i j * (1-a/8*x i j)) = 1 := by
    simp_rw [mul_sub, mul_one, mul_left_comm (p i _) (a/8)]
    rw [sum_sub_distrib, ← mul_sum, mass, center, mul_zero, sub_zero]
  have h : (∏ i, ∑ j, p i j * (1-a/8*x i j)) = 1 := prod_eq_one fun i _ => one i
  rw [Fintype.prod_sum] at h
  simpa only [prod_mul_distrib] using h

/-- Nonuniform finite laws are allowed. Any event on which the total
clipped payment is nonpositive has exponentially small mass. -/
theorem failure {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (p x : ∀ i, Ω i → ℝ) (w : I → ℝ)
    (pn : ∀ i j, 0 ≤ p i j) (mass : ∀ i, ∑ j, p i j = 1)
    (center : ∀ i, ∑ j, p i j * x i j = 0)
    (hw : ∀ i, w i ≤ 1) (hx : ∀ i j, |x i j| ≤ w i)
    (E : Finset (∀ i, Ω i))
    (bad : ∀ ω ∈ E, (∑ i, (x i (ω i) + a/2*w i)) ≤ 0) :
    (∑ ω ∈ E, ∏ i, p i (ω i)) ≤ exp (-(a^2/32 * ∑ i, w i)) := by
  let weight (ω : ∀ i, Ω i) := ∏ i, p i (ω i)
  have hwgt (ω : ∀ i, Ω i) : 0 ≤ weight ω := prod_nonneg fun i _ => pn i _
  let t := a^2/32 * ∑ i, w i
  change (∑ ω ∈ E, weight ω) ≤ exp (-t)
  rw [exp_neg, ← one_div, le_div_iff₀ (exp_pos _), sum_mul]
  calc
    _ ≤ ∑ ω ∈ E, weight ω * ∏ i, (1-a/8*x i (ω i)) := by
      apply sum_le_sum
      intro ω hω
      exact mul_le_mul_of_nonneg_left
        (certificate ha ha' w (fun i => x i (ω i)) hw (fun i => hx i _) (bad ω hω)) (hwgt ω)
    _ ≤ ∑ ω, weight ω * ∏ i, (1-a/8*x i (ω i)) :=
      sum_le_sum_of_subset_of_nonneg (subset_univ E) fun ω _ _ =>
        mul_nonneg (hwgt ω) (prod_nonneg fun i _ => (one_factor ha ha' (hw i) (hx i _)).1.le)
    _ = 1 := unit_mean a p x mass center

omit [Fintype I] in
private theorem survival (t : Finset I) (g : I → ℝ) (lo : ∀ i, 0 ≤ g i)
    (hi : ∀ i, g i ≤ 1) :
    1 - (∑ i ∈ t, g i)/2 ≤ ∏ i ∈ t, (1 - g i/2) := by
  induction t using Finset.induction_on with
  | empty => simp
  | @insert i s hi' ih =>
    rw [prod_insert hi', sum_insert hi']
    have hs : 0 ≤ ∑ j ∈ s, g j := sum_nonneg fun j _ => lo j
    have h := mul_le_mul_of_nonneg_left ih (show 0 ≤ 1 - g i/2 by linarith [hi i])
    linarith [mul_nonneg (lo i) hs]

/-- The sum of independent bounded nonnegative charges is unlikely to be
less than one when the sum of their expectations is large. -/
theorem correlation (p y : ∀ i, Ω i → ℝ)
    (pn : ∀ i j, 0 ≤ p i j) (mass : ∀ i, ∑ j, p i j = 1)
    (yn : ∀ i j, 0 ≤ y i j) (yh : ∀ i j, y i j ≤ 1)
    (E : Finset (∀ i, Ω i)) (bad : ∀ ω ∈ E, (∑ i, y i (ω i)) ≤ 1) :
    (∑ ω ∈ E, ∏ i, p i (ω i)) ≤
      2 * exp (∑ i, -(∑ j, p i j * y i j)/2) := by
  let h (i : I) (j : Ω i) := p i j * (1 - y i j / 2)
  have hn (i : I) (j : Ω i) : 0 ≤ h i j :=
    mul_nonneg (pn i j) (by linarith [yh i j])
  have prod (i : I) : (∑ j, h i j) ≤ exp (-(∑ j, p i j * y i j)/2) := by
    unfold h
    simp_rw [mul_sub, mul_one, ← mul_div_assoc]
    rw [sum_sub_distrib, mass]
    simp_rw [div_eq_mul_inv, ← sum_mul]
    linarith [add_one_le_exp (-(∑ j, p i j * y i j)*(2:ℝ)⁻¹)]
  have upper : (∑ ω : ∀ i, Ω i, ∏ i, h i (ω i)) ≤
      exp (∑ i, -(∑ j, p i j * y i j)/2) := by
    rw [← Fintype.prod_sum, Real.exp_sum]
    exact prod_le_prod (fun i _ => sum_nonneg fun j _ => hn i j) fun i _ => prod i
  have lower : (∑ ω ∈ E, ∏ i, p i (ω i)) * (1/2) ≤
      ∑ ω : ∀ i, Ω i, ∏ i, h i (ω i) := by
    rw [sum_mul]
    refine le_trans (b := ∑ ω ∈ E, ∏ i, h i (ω i)) ?_
      (sum_le_sum_of_subset_of_nonneg (subset_univ E)
        (fun ω _ _ => prod_nonneg fun i _ => hn i _))
    apply sum_le_sum
    intro ω hω
    unfold h
    rw [prod_mul_distrib]
    apply mul_le_mul_of_nonneg_left _ (prod_nonneg fun i _ => pn i _)
    apply le_trans _ (survival univ (fun i => y i (ω i)) (fun i => yn i _) (fun i => yh i _))
    linarith [bad ω hω]
  linarith

#print axioms correlation
#print axioms clip
#print axioms certificate
#print axioms unit_mean
#print axioms failure
end SelectionPrice
