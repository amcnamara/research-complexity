import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.SDiff
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HammingCompletion

open Finset

variable {J : Type} [Fintype J]

/-- Reserving a small positive rectangle costs at most two residual terms. -/
theorem reserve (f g u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hf : u ≤ f) (hg : v ≤ g) :
    0 ≤ (f - u) * g ∧ 0 ≤ u * (g - v) ∧
      f * g - u * v = (f - u) * g + u * (g - v) := by
  exact ⟨mul_nonneg (sub_nonneg.mpr hf) (hv.trans hg),
    mul_nonneg hu (sub_nonneg.mpr hg), by ring⟩

/-- Any feasible base vector must omit all positive diagonal partners. -/
theorem avoids (u g : J → ℝ) (hu : ∀ j, 0 ≤ u j) (hg : ∀ j, 0 ≤ g j)
    (diag : (∑ j, u j * g j) = 0) (j : J) (hj : 0 < g j) : u j = 0 := by
  have h := (sum_eq_zero_iff_of_nonneg (fun i _ =>
    mul_nonneg (hu i) (hg i))).mp diag j (mem_univ _)
  exact (mul_eq_zero.mp h).resolve_right hj.ne'

/-- The same interpolation works against every sign column. -/
theorem mix (f u g : J → ℝ) (a d z : ℝ)
    (old : (∑ j, f j * g j) = d + z) (base : (∑ j, u j * g j) = d) :
    (∑ j, (a * f j + (1 - a) * u j) * g j) = d + a * z := by
  simp only [add_mul, mul_assoc, sum_add_distrib, ← mul_sum, old, base]
  ring

theorem mixSupport (f u a : ℝ) (hf : 0 ≤ f) (hu : 0 ≤ u)
    (ha : 0 < a) (hb : a < 1) :
    0 ≤ a * f + (1 - a) * u ∧
    (0 < a * f + (1 - a) * u ↔ 0 < f ∨ 0 < u) := by
  have h := sub_pos.mpr hb
  have h₁ := mul_nonneg ha.le hf
  have h₂ := mul_nonneg h.le hu
  refine ⟨add_nonneg h₁ h₂, ?_, ?_⟩
  · intro hp
    by_contra hno
    rcases not_or.mp hno with ⟨h₃, h₄⟩
    rw [le_antisymm (not_lt.mp h₃) hf, le_antisymm (not_lt.mp h₄) hu] at hp
    simp at hp
  · rintro (hp | hp)
    · exact add_pos_of_pos_of_nonneg (mul_pos ha hp) h₂
    · exact add_pos_of_nonneg_of_pos h₁ (mul_pos h hp)

variable [DecidableEq J]

/-- Editing a sample R to an actual row I must remove every hit outside
the allowed completion D. The column support supplies a lower bound on
the number of forbidden positions. -/
theorem edits (R I D C : Finset J) (inside : I ⊆ D)
    (away : ∀ j ∈ C, j ∉ D) :
    C.card ≤ (univ \ D).card ∧ (R \ D).card ≤ (R \ I).card := by
  constructor
  · exact card_le_card fun j hj => mem_sdiff.mpr ⟨mem_univ _, away j hj⟩
  · exact card_le_card fun j hj => mem_sdiff.mpr
      ⟨(mem_sdiff.mp hj).1, fun h => (mem_sdiff.mp hj).2 (inside h)⟩

#print axioms reserve
#print axioms avoids
#print axioms mix
#print axioms mixSupport
#print axioms edits

end HammingCompletion
