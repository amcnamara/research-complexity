import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace SharedColumns

/-- The padding plane is parity xor the active plane. -/
def bit (a b : Bool) : ℕ := if a = b then 0 else 1
def dist (a b p q : Bool) := bit a b + bit (xor a p) (xor b q)
theorem consecutive (a b p : Bool) : dist a b p (!p) = 1 := by
  cases a <;> cases b <;> cases p <;> decide
theorem plane_parity (a b p q : Bool) :
    dist a b p q % 2 = bit p q := by
  cases a <;> cases b <;> cases p <;> cases q <;> decide

/-- Recovery after fixing the exterior uses consecutive integers for
    the changing share. -/
theorem residual (total exterior digit : ℤ) (h : total + exterior = digit) :
    (0 - exterior, 1 - exterior) =
      (total - digit, total - digit + 1) := by
  ext <;> omega

/-- Moving the hidden offset by the original bit makes the exterior
    independent of that bit, even on the two boundary values. -/
theorem absorb (other chosen digit bound : ℤ)
    (hu : 0 ≤ chosen) (hv : chosen < bound) (hd : digit = 0 ∨ digit = 1) :
    -1 ≤ chosen - digit ∧ chosen - digit < bound ∧
    digit - (other + chosen) = -(other + (chosen - digit)) := by
  omega

/-- Density comparison for the enlarged offset box. -/
theorem dilution (n : ℕ) (p : ℝ) (hp' : p ≤ 1) :
    1 - n*p ≤ (1-p)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hp')
    rw [pow_succ]
    push_cast
    nlinarith [mul_nonneg (Nat.cast_nonneg (α := ℝ) n) (sq_nonneg p)]

/-- Average exposure: missing one of the group tests with probability
    d forces at least d/(2b) charged probability in a fixed law. -/
theorem expose {ι : Type} (I : Finset ι) (actual fixed : ι → ℝ) (d : ℝ)
    (failure : d ≤ ∑ i ∈ I, actual i)
    (h : ∀ i ∈ I, actual i ≤ 2 * fixed i) :
    d ≤ 2 * ∑ i ∈ I, fixed i := by
  rw [mul_sum]
  exact failure.trans (sum_le_sum h)

/-- Midpoint of the two shifted values has the same decoding as
    the original but differs in both low digits. -/
theorem carry :
    ((1:ℝ) + 3)/2 = 2 ∧
    ((1:ℝ) + 1)/2 = 1 ∧
    ((0:ℝ) + 1)/2 = 1/2 ∧
    1 + 2 * ((1:ℝ)/2) = 2 := by
  norm_num

noncomputable def copy (base up down : ℝ) := base / 2 + (up + down) / 4

/-- This equality holds on every lifted coordinate, including
    every original slack. -/
theorem glue (base up down : ℝ) :
    2 * copy base up down - (up + down)/2 = base := by
  unfold copy
  ring

theorem feasible (base up down : ℝ) (a : 0 ≤ base) (b : 0 ≤ up) (c : 0 ≤ down) :
    0 ≤ copy base up down ∧ 0 ≤ 2 * copy base up down - (up + down)/2 := by
  rw [glue]
  unfold copy
  constructor <;> linarith

/-- For arbitrary mixture weights, every group returns to its own
    base preimage, while sharing one signed target word. -/
theorem simultaneous {ι : Type} (I : Finset ι) (w base up down : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i)
    (hb : ∀ i ∈ I, 0 ≤ base i) :
    0 ≤ ∑ i ∈ I, w i * (2 * copy (base i) (up i) (down i) - (up i + down i)/2) := by
  simp only [glue]
  exact sum_nonneg (fun i hi => mul_nonneg (hw i hi) (hb i hi))

#print axioms consecutive
#print axioms plane_parity
#print axioms residual
#print axioms absorb
#print axioms dilution
#print axioms expose
#print axioms carry
#print axioms glue
#print axioms feasible
#print axioms simultaneous
end SharedColumns
