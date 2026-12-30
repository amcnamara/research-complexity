import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Complementary payments for a complete bipartite graph.
Both shores may have different sizes. -/
namespace VisibleRank
noncomputable section
open Finset
variable {L R : Type*} [Fintype L] [Fintype R] [Nonempty L] [Nonempty R]

def avg (l : L → ℝ) : ℝ := (∑ a, l a) / Fintype.card L

def flow (l : L → ℝ) (r : R → ℝ) (a : L) (j : R) :=
  (l a - avg l) / Fintype.card R - r j / Fintype.card L

theorem leftTotal (l : L → ℝ) (r : R → ℝ) (balanced : (∑ a, l a) + ∑ j, r j = 0)
    (a : L) : ∑ j, flow l r a j = l a := by
  have hL : 0 < (Fintype.card L : ℝ) := by exact_mod_cast Fintype.card_pos
  have hR : 0 < (Fintype.card R : ℝ) := by exact_mod_cast Fintype.card_pos
  have hr : ∑ j, r j = -(∑ i, l i) := by linarith
  simp only [flow, sum_sub_distrib, sum_const, nsmul_eq_mul, card_univ,
    div_eq_mul_inv, ← sum_mul, hr, avg]
  field_simp
  ring

omit [Nonempty R] in
theorem rightTotal (l : L → ℝ) (r : R → ℝ) (j : R) :
    ∑ a, -flow l r a j = r j := by
  have hL : 0 < (Fintype.card L : ℝ) := by exact_mod_cast Fintype.card_pos
  simp only [flow, sum_neg_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul, card_univ,
    div_eq_mul_inv, ← sum_mul, avg]
  field_simp

theorem avgBound (l : L → ℝ) (s : ℝ) (bound : ∀ a, |l a| ≤ s) : |avg l| ≤ s := by
  have h : 0 < (Fintype.card L : ℝ) := by exact_mod_cast Fintype.card_pos
  rw [avg, abs_div, abs_of_pos h, div_le_iff₀ h, mul_comm]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  have e := sum_le_card_nsmul univ (fun a => |l a|) s fun a _ => bound a
  rwa [card_univ, nsmul_eq_mul] at e

/-- Half payments perturbed by the indicated flow remain feasible
whenever each complementary edge has the prescribed minimum capacity. -/
theorem capacity (l : L → ℝ) (r : R → ℝ) (s : ℝ) (x : L → R → ℝ)
    (left : ∀ a, |l a| ≤ s) (right : ∀ j, |r j| ≤ s)
    (cap : ∀ a j, 2*s / Fintype.card R + s / Fintype.card L ≤ x a j/2)
    (a : L) (j : R) :
    0 ≤ x a j/2 + flow l r a j ∧ 0 ≤ x a j/2 - flow l r a j ∧
    (x a j/2 + flow l r a j) + (x a j/2 - flow l r a j) = x a j := by
  have hL : 0 < (Fintype.card L : ℝ) := by exact_mod_cast Fintype.card_pos
  have hR : 0 < (Fintype.card R : ℝ) := by exact_mod_cast Fintype.card_pos
  have h : |flow l r a j| ≤ x a j/2 := by
    refine (abs_sub _ _).trans (le_trans ?_ (cap a j))
    rw [abs_div, abs_div, abs_of_pos hL, abs_of_pos hR]
    refine add_le_add (div_le_div_of_nonneg_right ?_ hR.le)
      (div_le_div_of_nonneg_right (right j) hL.le)
    exact (abs_sub _ _).trans (by linarith [left a, avgBound l s left])
  rcases abs_le.mp h with ⟨lo, hi⟩
  exact ⟨by linarith, by linarith, by ring⟩

/-- Vanishing mixed differences freeze the entire maximizing face. -/
theorem sameFace {W Z : Type*} (value : W → Z → ℝ) (u v : W)
    (zero : ∀ z z', (value u z - value v z) - (value u z' - value v z') = 0)
    (z : Z) : (∀ a, value u a ≤ value u z) ↔ (∀ a, value v a ≤ value v z) := by
  constructor <;> intro h a <;> linarith only [zero a z, h a]

#print axioms leftTotal
#print axioms rightTotal
#print axioms avgBound
#print axioms capacity
#print axioms sameFace
end
end VisibleRank
