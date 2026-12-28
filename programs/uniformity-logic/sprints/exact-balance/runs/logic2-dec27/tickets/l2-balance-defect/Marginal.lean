import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! An explicit signed extension for compatible low-order probability laws.
For a given observation, f U is its expected value after filling the
unmeasured coordinates outside U with zero. -/
namespace Defect
open Finset
variable {α : Type} [DecidableEq α]

def diff (f : Finset α → ℝ) (S : Finset α) : ℝ :=
  ∑ U ∈ S.powerset, (-1 : ℝ)^(S.card - U.card) * f U

theorem addCoord (f : Finset α → ℝ) {S : Finset α} {a : α} (ha : a ∉ S) :
    diff f (insert a S) = diff (fun U => f (insert a U)) S - diff f S := by
  unfold diff
  rw [sum_powerset_insert ha, sub_eq_add_neg, ← sum_neg_distrib, add_comm, ← sum_add_distrib,
    ← sum_add_distrib]
  refine sum_congr rfl fun U hU => ?_
  have sub := mem_powerset.mp hU
  have hn : a ∉ U := fun h => ha (sub h)
  have c := card_le_card sub
  rw [card_insert_of_not_mem ha, card_insert_of_not_mem hn, Nat.add_sub_add_right,
    show S.card + 1 - U.card = S.card - U.card + 1 by omega, pow_succ]
  ring

theorem invert (f : Finset α → ℝ) (S : Finset α) :
    ∑ V ∈ S.powerset, diff f V = f S := by
  induction S using Finset.induction_on generalizing f with
  | empty => simp [diff]
  | @insert a S ha ih =>
    rw [sum_powerset_insert ha, sum_congr (s₂ := S.powerset) (f := fun V => diff f (insert a V))
      (g := fun V => diff (fun U => f (insert a U)) V - diff f V) rfl
      (fun V hv => addCoord f (fun e => ha (mem_powerset.mp hv e))),
      sum_sub_distrib, ih, ih]
    ring

theorem cancels (f : Finset α → ℝ) (D V : Finset α)
    (bad : ¬ V ⊆ D)
    (depends : ∀ U ⊆ V, f U = f (U ∩ D)) : diff f V = 0 := by
  obtain ⟨a,hv,hd⟩ := not_subset.mp bad
  have aux : ∀ U ∈ (V.erase a).powerset, f (insert a U) = f U := by
    intro U hu
    have sub := (mem_powerset.mp hu).trans (erase_subset _ _)
    rw [depends _ (insert_subset hv sub), depends U sub]
    congr 1
    ext i
    simp only [mem_inter, mem_insert]
    constructor
    · rintro ⟨(rfl|hi),h⟩
      · exact False.elim (hd h)
      · exact ⟨hi,h⟩
    · exact fun h => ⟨Or.inr h.1,h.2⟩
  conv_lhs => rw [← insert_erase hv]
  rw [addCoord f (show a ∉ V.erase a by simp)]
  apply sub_eq_zero.mpr
  exact sum_congr rfl fun U hu => congrArg (fun z => (-1 : ℝ)^((V.erase a).card - U.card) * z) (aux U hu)

theorem recover (f : Finset α → ℝ) (all D : Finset α) (h : ℕ)
    (sub : D ⊆ all) (budget : D.card ≤ h)
    (depends : ∀ U : Finset α, U.card ≤ h → f U = f (U ∩ D)) :
    ∑ V ∈ all.powerset.filter (fun V => V.card ≤ h), diff f V = f D := by
  rw [← invert f D]
  apply Eq.symm
  apply sum_subset
  · intro V hv
    have vd := mem_powerset.mp hv
    exact mem_filter.mpr ⟨mem_powerset.mpr (vd.trans sub), (card_le_card vd).trans budget⟩
  · intro V hv hn
    exact cancels f D V (mt mem_powerset.mpr hn)
      (fun U hu => depends U ((card_le_card hu).trans (mem_filter.mp hv).2))

#print axioms addCoord
#print axioms invert
#print axioms cancels
#print axioms recover
end Defect
