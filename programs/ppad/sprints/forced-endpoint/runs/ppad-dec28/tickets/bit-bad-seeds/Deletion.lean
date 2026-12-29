import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Counting joint successes instead of counting endpoints in deletion.md. -/
namespace Deletion
open Finset
open scoped Classical
noncomputable section

variable {R E W : Type}

/-- Fix the coins. Each item is (control, observed vertex), optionally
including one extra item for the decoded label. 'active' records the
directed exchanges which that item hits from its own side. -/
theorem cover (items : Finset W) (active spare : W → Finset E)
    (flip : E → E) (good : Finset E)
    (cost : ∀ w ∈ items, (active w).card + (active w).card + (spare w).card ≤ 4)
    (replay : good ⊆ (items.biUnion active ∪ (items.biUnion active).image flip) ∪
      items.biUnion spare) :
    good.card ≤ items.card * 4 := by
  have one : (items.biUnion active).card ≤ ∑ w ∈ items, (active w).card :=
    card_biUnion_le
  have two : ((items.biUnion active).image flip).card ≤ ∑ w ∈ items, (active w).card :=
    card_image_le.trans one
  have three : (items.biUnion spare).card ≤ ∑ w ∈ items, (spare w).card :=
    card_biUnion_le
  have all := (card_le_card replay).trans ((card_union_le _ _).trans
    (Nat.add_le_add ((card_union_le _ _).trans (Nat.add_le_add one two)) three))
  rw [← sum_add_distrib, ← sum_add_distrib] at all
  have bound := sum_le_sum cost
  rw [sum_const, Nat.nsmul_eq_mul] at bound
  exact all.trans bound

/-- A joint success gives the hit or a contradiction.
'matchRed' is forced by replay and uniqueness on the deletion.
'failsBlue' is replay of the same red name on the completion. -/
theorem twoTests (a b touchedSpare seesCut reportsRed : Prop)
    (matchRed : ¬a → ¬b → reportsRed ∧ ¬seesCut)
    (failsBlue : reportsRed → ¬seesCut → ¬touchedSpare → False) :
    a ∨ b ∨ touchedSpare := by
  by_contra h
  obtain ⟨ha, k⟩ := not_or.mp h
  obtain ⟨hb, hs⟩ := not_or.mp k
  have red := matchRed ha hb
  exact failsBlue red.1 red.2 hs

theorem decoded {V : Type} (a b : Prop) (u t r x y : V)
    (matchRed : ¬a → ¬b → x = y ∧ (x = u ∨ x = t ∨ x = r))
    (markLeft : x = u ∨ x = r → a)
    (markRight : y = u ∨ y = t → b) : a ∨ b := by
  by_contra h
  obtain ⟨ha,hb⟩ := not_or.mp h
  obtain ⟨he, hh | hh | hh⟩ := matchRed ha hb
  · exact ha (markLeft (.inl hh))
  · exact hb (markRight (.inr (he.symm.trans hh)))
  · exact ha (markLeft (.inr hh))

/-- No independence is assumed across cases or between the two success events. -/
theorem average [Fintype E] (seeds : Finset R) (p : R → ℝ)
    (good : R → Finset E) (δ : ℝ) (k : ℕ)
    (pos : ∀ r ∈ seeds, 0 ≤ p r)
    (norm : ∑ r ∈ seeds, p r = 1)
    (cap : ∀ r ∈ seeds, (good r).card ≤ k)
    (joint : ∀ e, δ ≤ ∑ r ∈ seeds, if e ∈ good r then p r else 0) :
    Fintype.card E * δ ≤ k := by
  have lower : ∑ _e : E, δ ≤ ∑ e : E, ∑ r ∈ seeds, if e ∈ good r then p r else 0 :=
    sum_le_sum fun e _ => joint e
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at lower
  have upper : ∑ r ∈ seeds, (k : ℝ) * p r = k := by rw [← mul_sum, norm, mul_one]
  refine lower.trans (le_trans ?_ upper.le)
  refine sum_le_sum fun r hr => ?_
  have eq : (univ.filter fun e => e ∈ good r) = good r := by ext; simp
  rw [← sum_filter, eq, sum_const, nsmul_eq_mul]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (cap r hr)) (pos r hr)

#print axioms cover
#print axioms twoTests
#print axioms decoded
#print axioms average
end
end Deletion
