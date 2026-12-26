import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Finite comparisons used in (1) and (6).
    This file has no statistical oracle or imported ticket lemmas. -/

namespace Steering
open Finset Real

noncomputable def mass (s : ℝ) (r : ℕ) : ℝ :=
  s / ((s + r) * (s + r + 1))

theorem pos {s : ℝ} (hs : 0 < s) (r : ℕ) : 0 < mass s r := by
  unfold mass
  positivity

/-- Exact mass through the first D radii plus the remaining tail. -/
theorem total (s : ℝ) (hs : 0 < s) (D : ℕ) :
    (∑ r ∈ range D, mass s r) + s / (s + D) = 1 := by
  induction D with
  | zero => simp [hs.ne']
  | succ d ih =>
    have h : mass s d + s / (s + (↑(d + 1 : ℕ) : ℝ)) = s / (s + d) := by
      unfold mass
      push_cast
      rw [← add_assoc]
      have ha : 0 < s + d := by positivity
      have hb : 0 < s + d + 1 := by positivity
      field_simp
      ring
    rw [sum_range_succ, add_assoc, h, ih]

/-- A nonzero plus or minus correction occurs precisely at the indicated
radii. The positivity guard is needed for natural subtraction at zero. -/
theorem radii (b m y r : ℕ) (hb : b ≤ m) :
    ((b + r + 1 ≤ m ∧ b + r + 1 ≤ y) ↔ r < min y m - b) ∧
    ((0 < b - r ∧ b - r ≤ m ∧ y < b - r) ↔ r < b - min y m) := by
  omega

/-- Expected absolute correction for the contributing sign. -/
theorem first (s : ℝ) (hs : 0 < s) (D : ℕ) :
    (∑ r ∈ range D, mass s r / 2 * (2 / mass s r)) = (D : ℝ) := by
  induction D with
  | zero => simp
  | succ d ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    have hp := pos hs d
    congr 1
    field_simp

theorem centered (s : ℝ) (hs : 0 < s) (b a : ℕ) :
    (b : ℝ) + (∑ r ∈ range (a-b), mass s r / 2 * (2 / mass s r)) -
      (∑ r ∈ range (b-a), mass s r / 2 * (2 / mass s r)) = (a : ℝ) := by
  rw [first s hs, first s hs]
  rcases le_total b a with h | h
  · rw [Nat.cast_sub h, Nat.sub_eq_zero_of_le h, Nat.cast_zero]
    ring
  · rw [Nat.cast_sub h, Nat.sub_eq_zero_of_le h, Nat.cast_zero]
    ring

/-- Exact second moment around the pilot, for either contributing sign. -/
theorem second (s : ℝ) (hs : 0 < s) (D : ℕ) :
    (∑ r ∈ range D, mass s r / 2 * (2 / mass s r)^2) =
      2*s*D + 2*(D : ℝ)^2 + 2*((D : ℝ)^3-D)/(3*s) := by
  induction D with
  | zero => simp
  | succ d ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    have hp := pos hs d
    have term : mass s d / 2 * (2 / mass s d)^2 =
        2 * (s+d) * (s+d+1) / s := by
      have h : mass s d / 2 * (2 / mass s d)^2 = 2 / mass s d := by
        field_simp
        ring
      rw [h]
      unfold mass
      field_simp
      ring
    rw [term]
    field_simp
    ring

/-- Multiplying out the lower tail bound avoids dividing by a tiny
probability. Use exp(z/8) = exp(z/16)^2. -/
theorem tail (z p : ℝ) (hz : 0 < z) (hp : p ≤ exp (-z/8)) :
    z^2 * p ≤ 256 * (1-p) := by
  have e : 1 + z/16 ≤ exp (z/16) := by linarith [add_one_le_exp (z/16)]
  have e' : 1 + z^2/256 ≤ exp (z/8) := by
    rw [show z/8 = z/16 + z/16 by ring, exp_add]
    nlinarith only [hz, mul_self_le_mul_self (by linarith only [hz] : 0 ≤ 1 + z/16) e]
  rw [neg_div, exp_neg] at hp
  have hpp : (1 + z^2/256) * p ≤ 1 := calc
    _ ≤ (1 + z^2/256) * (exp (z/8))⁻¹ :=
      mul_le_mul_of_nonneg_left hp (by positivity)
    _ ≤ exp (z/8) * (exp (z/8))⁻¹ := mul_le_mul_of_nonneg_right e' (by positivity)
    _ = 1 := mul_inv_cancel₀ (exp_pos _).ne'
  linarith

/-- Projected score numerator in the saturated case. Below the cutoff
the deficit z-N lies between zero and z, and the remaining category
has the opposite total centered score by the mean identity.
The Poisson tail hypothesis is supplied by hand. -/
theorem saturated (m : ℕ) (w : ℕ → ℝ) (z : ℝ) (hz : 0 < z)
    (hm : (m : ℝ) ≤ z) (hw : ∀ i, 0 ≤ w i)
    (hp : (∑ i ∈ range m, w i) ≤ exp (-z/8)) :
    (∑ i ∈ range m, w i * (z-i)^2) +
      (∑ i ∈ range m, w i * (z-i))^2 / (1 - ∑ i ∈ range m, w i) ≤ 256 := by
  let p := ∑ i ∈ range m, w i
  have h1 : 0 < 1 - p := sub_pos.mpr (hp.trans_lt (exp_lt_one_iff.mpr (by linarith)))
  have hd : ∀ i ∈ range m, 0 ≤ z - (i : ℝ) := by
    intro i hi
    have hi' : (i : ℝ) < m := by exact_mod_cast mem_range.mp hi
    linarith
  have h2 : (∑ i ∈ range m, w i * (z-i)^2) ≤ p * z^2 := by
    unfold p
    rw [sum_mul]
    refine sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (hw i)
    have hi' : z - (i : ℝ) ≤ z := sub_le_self _ (Nat.cast_nonneg _)
    rw [sq, sq]
    exact mul_self_le_mul_self (hd i hi) hi'
  have h3 : (∑ i ∈ range m, w i * (z-i))^2 ≤ (p * z)^2 := by
    rw [sq, sq]
    apply mul_self_le_mul_self (sum_nonneg fun i hi => mul_nonneg (hw i) (hd i hi))
    unfold p
    rw [sum_mul]
    exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (sub_le_self _ (Nat.cast_nonneg i)) (hw i)
  rw [← le_sub_iff_add_le', div_le_iff₀ h1]
  nlinarith only [tail z p hz hp, h3, mul_le_mul_of_nonneg_right h2 h1.le]

#print axioms total
#print axioms radii
#print axioms centered
#print axioms second
#print axioms saturated
end Steering
