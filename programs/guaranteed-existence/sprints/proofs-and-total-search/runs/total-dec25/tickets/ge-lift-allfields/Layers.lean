import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The layer calculation for a single edge monomial. The flag law uses a
set of forced flags, so repeated flags are counted only once. The sites
in the final sum are distinct even when they share a flag.
-/

namespace Layers
open Finset

theorem telescope (m : ℕ) (d : ℕ → ℤ) :
    ∑ i ∈ range m, 2^i * (d i - 2*d (i+1)) = d 0 - 2^m*d m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih, pow_succ]
    ring

variable {X : Type} [Fintype X] [DecidableEq X]

/-- Summing the monomial moment after adjoining each possible flag.
    a is the current value and b its value with one fresh flag. -/
theorem flags (H : Finset X) (a b c : ℝ)
    (step : ((Fintype.card X : ℝ) - H.card)*b = (c-H.card)*a) :
    (∑ x : X, if x ∈ H then a else b) = c*a := by
  have hv : ∀ x : X, (if x ∈ H then a else b) =
      (if x ∈ H then a-b else 0) + b := by
    intro x
    split <;> ring
  simp_rw [hv]
  rw [sum_add_distrib, sum_ite_mem]
  simp only [univ_inter, sum_const, card_univ, nsmul_eq_mul]
  linarith

noncomputable def ratio (c : ℝ) (n : ℕ) : ℕ → ℝ
  | 0 => 1
  | h + 1 => ratio c n h * (c-h) / (n - (h : ℝ))

theorem pool (c : ℝ) (H : Finset X) (room : H.card < Fintype.card X) :
    (∑ x : X, ratio c (Fintype.card X) (insert x H).card)
      = c * ratio c (Fintype.card X) H.card := by
  have hstep : ((Fintype.card X : ℝ) - H.card) *
      ratio c (Fintype.card X) (H.card+1) =
      (c-H.card) * ratio c (Fintype.card X) H.card := by
    have hn : (Fintype.card X : ℝ) - H.card ≠ 0 := by
      have hl : (H.card : ℝ) < Fintype.card X := by exact_mod_cast room
      exact (sub_pos.mpr hl).ne'
    rw [ratio]
    field_simp
    ring
  refine Eq.trans ?_ (flags H _ _ c hstep)
  apply sum_congr rfl
  intro x _
  by_cases h : x ∈ H
  · simp [h, insert_eq_of_mem h]
  · simp [h, card_insert_of_not_mem h]

omit [DecidableEq X] in
/-- In the doubled bank the same flag can occur on both copies. -/
theorem copies (f : X → ℝ) (a c : ℝ) (count : ∑ x, f x = c*a) :
    (∑ u : X × Bool, f u.1) = (2*c)*a := by
  rw [Fintype.sum_prod_type]
  simp only [sum_const, card_univ, Fintype.card_bool, nsmul_eq_mul]
  rw [← mul_sum, count]
  push_cast
  ring

/-- Exact signed discrepancy at an uncovered site. The set used lives
    on the opposite sites, not the underlying shared activity bits. -/
theorem residual (used : Finset X) (g : X → ℝ) (w a s c : ℝ)
    (count : ∑ x, g x = c*a)
    (present : ∀ x ∈ used, g x = a)
    (spare : (used.card : ℝ) < s) :
    w*a - (∑ x ∈ univ \ used, w/(s-used.card)*g x) =
      w*a*(s-c)/(s-used.card) := by
  have h : ∑ x ∈ used, g x = (used.card : ℝ)*a := by
    rw [sum_congr rfl present]
    simp
  rw [← mul_sum, sum_sdiff_eq_sub (subset_univ used), count, h]
  have nz : s - used.card ≠ 0 := (sub_pos.mpr spare).ne'
  field_simp
  ring

/-- Specialize the product in (10) to bounded monomial moments. -/
theorem small (w a s c j δ : ℝ) (hw : |w| ≤ 1) (ha : |a| ≤ 1)
    (hc : |s-c| ≤ δ) (hj : 1 ≤ s-j) :
    |w*a*(s-c)/(s-j)| ≤ δ := by
  have hp : 0 < s-j := by linarith
  have hd : 0 ≤ δ := (abs_nonneg _).trans hc
  rw [abs_div, abs_of_pos hp, abs_mul, abs_mul, div_le_iff₀ hp]
  calc
    |w| * |a| * |s-c| ≤ 1 * 1 * δ :=
      mul_le_mul (mul_le_mul hw ha (abs_nonneg _) zero_le_one) hc (abs_nonneg _) (by norm_num)
    _ ≤ δ * (s-j) := by simpa using (mul_le_mul_of_nonneg_left hj hd)

#print axioms telescope
#print axioms flags
#print axioms pool
#print axioms copies
#print axioms residual
#print axioms small
end Layers
