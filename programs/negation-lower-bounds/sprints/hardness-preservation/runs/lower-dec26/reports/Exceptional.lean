import Mathlib.Data.Finset.Union
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Local deletion and union estimates for the ordered site cover. -/
namespace Exceptional
open Finset

variable {E J : Type} [DecidableEq E]

def kept (H X : Finset E) (h : ℕ) :=
  if (X ∩ H).Nonempty then X.card else X.card - h

/-- Once the number of kept edges follows the guarded prefix rule,
    only the unique guard edge can lose more than one. -/
theorem active (H X : Finset E) (h : ℕ) (e : E) (he : e ∈ X)
    (loss : kept H (X.erase e) h + 1 < kept H X h) :
    X ∩ H = {e} := by
  have card := card_erase_of_mem he
  have pos : (X ∩ H).Nonempty := by
    by_contra no
    simp only [kept, if_neg no] at loss
    split at loss <;> omega
  have neg : ¬ ((X.erase e) ∩ H).Nonempty := by
    intro yes
    simp only [kept, if_pos pos, if_pos yes] at loss
    omega
  have uniq : ∀ z ∈ X ∩ H, z = e := by
    intro z hz
    obtain ⟨x, y⟩ := mem_inter.mp hz
    apply Classical.byContradiction
    intro hne
    exact neg ⟨z, mem_inter.mpr ⟨mem_erase.mpr ⟨hne, x⟩, y⟩⟩
  obtain ⟨u, hu⟩ := pos
  have eq := uniq u hu
  subst u
  ext z
  rw [mem_singleton]
  exact ⟨uniq z, fun hze => hze.symm ▸ hu⟩

theorem cap (H X : Finset E) (h : ℕ) (e : E) (he : e ∈ X) :
    kept H X h ≤ kept H (X.erase e) h + h + 1 := by
  have card := card_erase_of_mem he
  unfold kept
  split <;> split <;> omega

/-- Count exceptional directions on one lower input, with multiplicity
    across sites discarded. -/
theorem directions (F : Finset E) (sites : Finset J)
    (bad : J → Finset E) (t : ℕ) (budget : ∀ j ∈ sites, (bad j).card ≤ t)
    (cover : ∀ e ∈ F, ∃ j ∈ sites, e ∈ bad j) :
    F.card ≤ sites.card * t := by
  calc
    _ ≤ (sites.biUnion bad).card := card_le_card fun e he => mem_biUnion.mpr (cover e he)
    _ ≤ ∑ j ∈ sites, (bad j).card := card_biUnion_le
    _ ≤ ∑ _j ∈ sites, t := sum_le_sum budget
    _ = _ := by simp

#print axioms active
#print axioms cap
#print axioms directions
end Exceptional
