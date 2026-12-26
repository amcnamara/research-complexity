import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! A signed count of d unmatched terminal rows. The denominator a
is the formal number of ports left after s required edges. It loses
one when the last row is matched. -/

namespace Discrepancy
open Finset

noncomputable def fall (x : ℝ) (d : ℕ) : ℝ := ∏ j ∈ range d, (x - j)

noncomputable def ratio (δ a : ℝ) (d : ℕ) := fall δ d / fall a d

theorem last (x : ℝ) (d : ℕ) : fall x (d+1) = fall x d * (x-d) :=
  prod_range_succ _ _

theorem first (x : ℝ) (d : ℕ) : fall x (d+1) = x * fall (x-1) d := by
  unfold fall
  rw [prod_range_succ', mul_comm]
  simp only [Nat.cast_zero, sub_zero, Nat.cast_add, Nat.cast_one]
  congr 1
  exact prod_congr rfl fun i _ => by ring

theorem pos {a : ℝ} {d : ℕ} (h : (d:ℝ) ≤ a) : 0 < fall a d := by
  apply prod_pos
  intro i hi
  apply sub_pos.mpr
  exact lt_of_lt_of_le (by exact_mod_cast mem_range.mp hi) h

theorem advance (δ a : ℝ) (d : ℕ) :
    ratio δ a (d+1) = ((δ-d)/a) * ratio δ (a-1) d := by
  unfold ratio
  rw [last δ, first a, div_mul_div_comm, mul_comm (fall δ d)]

theorem split (δ a : ℝ) (d : ℕ) (ha : (d:ℝ)+1 ≤ a) :
    ratio δ a d - ((a-δ)/a) * ratio δ (a-1) d = ratio δ a (d+1) := by
  have hp : 0 < a := by linarith [(Nat.cast_nonneg (α := ℝ) d)]
  have h₀ := pos (show (d:ℝ) ≤ a by linarith)
  have h₁ := pos (show (d:ℝ) ≤ a-1 by linarith)
  have e : (a-d)*fall a d = a*fall (a-1) d := by
    rw [mul_comm, ← last, first]
  rw [advance, sub_eq_iff_eq_add, ← add_mul, ← add_div,
    show δ - (d:ℝ) + (a-δ) = a-d by ring]
  unfold ratio
  rw [div_mul_div_comm, div_eq_div_iff h₀.ne' (mul_pos hp h₁).ne', ← e]
  ring

theorem small (δ : ℝ) (hδ : 0 ≤ δ) (h1 : δ ≤ 1) (d : ℕ) (a : ℝ)
    (ha : (d:ℝ)+1 ≤ a) : |ratio δ a (d+1)| * (d+1 : ℝ) ≤ δ := by
  induction d generalizing a with
  | zero =>
    rw [advance]
    have h : 1 ≤ a := by simpa using ha
    simp [ratio, fall, abs_div, abs_of_nonneg hδ, abs_of_nonneg (zero_le_one.trans h)]
    exact div_le_self hδ h
  | succ d ih =>
    rw [advance, abs_mul, abs_div]
    push_cast at ha ⊢
    have hp : 0 < a := by linarith [(Nat.cast_nonneg (α := ℝ) d)]
    rw [abs_of_pos hp, abs_of_nonpos (show δ-((d:ℝ)+1) ≤ 0 by
      linarith [(Nat.cast_nonneg (α := ℝ) d)])]
    have prev := ih (a-1) (by linarith)
    refine le_trans ?_ prev
    rw [mul_comm _ |ratio δ (a-1) (d+1)|, mul_assoc]
    refine mul_le_mul_of_nonneg_left ?_ (abs_nonneg _)
    rw [div_mul_eq_mul_div, div_le_iff₀ hp]
    exact mul_le_mul (by linarith) ha (by positivity) (by positivity)

#print axioms last
#print axioms first
#print axioms pos
#print axioms advance
#print axioms split
#print axioms small

end Discrepancy
