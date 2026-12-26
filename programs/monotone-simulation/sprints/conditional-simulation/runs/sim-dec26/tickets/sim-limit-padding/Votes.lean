import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! A finite action averaging identity and the arithmetic of the positive score cuts. -/
namespace LayerVotes
open Finset

/-- A transitive family of relabellings need not act freely on the positions.
Right composition by an element carrying i to j supplies the permutation of G. -/
theorem averaging {G E : Type*} [Fintype G] [Fintype E] (p : G → Equiv.Perm E)
    (shift : ∀ i j, ∃ t : Equiv.Perm G, ∀ g, p (t g) i = p g j)
    (x : E → ℝ) (i : E) :
    (Fintype.card E : ℝ) * (∑ g, x (p g i)) =
      (Fintype.card G : ℝ) * ∑ e, x e := by
  have same (j : E) : (∑ g, x (p g j)) = ∑ g, x (p g i) := by
    obtain ⟨t, ht⟩ := shift i j
    simp_rw [← ht]
    exact Equiv.sum_comp t (fun g => x (p g i))
  calc
    _ = ∑ _ : E, ∑ g, x (p g i) := by simp
    _ = ∑ e : E, ∑ g, x (p g e) := by
      exact sum_congr rfl (fun j _ => (same j).symm)
    _ = ∑ g, ∑ e, x (p g e) := sum_comm
    _ = _ := by
      have per (g : G) : (∑ e, x (p g e)) = ∑ e, x e := Equiv.sum_comp (p g) x
      simp_rw [per]
      simp

/-- At exactly j ones, the other coordinates have at least j ones
if and only if the excluded coordinate is zero. -/
theorem literal (j bit others : ℕ) (sum : bit + others = j) :
    j ≤ others ↔ bit = 0 := by omega

/-- Only the branch at weight j must agree with the draw. -/
theorem scoreCut (v y j : ℕ) (branch : Prop) (bit : y ≤ 1)
    (agree : v = j → (branch ↔ y = 1)) :
    v + y ≥ j + 1 ↔ v ≥ j + 1 ∨ (v ≥ j ∧ branch) := by
  by_cases h : v = j
  · rw [agree h]
    omega
  · by_cases h' : branch <;> simp [h'] <;> omega

/-- A balanced pair of an internal guard and its complement changes the
corrected gap by a quarter of the difference in guard acceptance. -/
theorem reversed (v gap yesGuard noGuard : ℝ) (positive : 0 < v)
    (small : 2 * gap * v < 1) (loss : v * (noGuard - yesGuard) ≥ 1) :
    gap/2 + (yesGuard - noGuard)/4 < 0 := by
  by_contra! h
  have prod := mul_nonneg positive.le h
  nlinarith

#print axioms averaging
#print axioms literal
#print axioms scoreCut
#print axioms reversed
end LayerVotes
