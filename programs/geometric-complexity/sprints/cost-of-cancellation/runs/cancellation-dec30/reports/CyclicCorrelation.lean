import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union

namespace CyclicCorrelation
open Finset

/-- Earlier full positions leave one free label, so two distinct new
    labels cannot both enter the same chosen shore. -/
theorem no_common {α : Type*} [DecidableEq α]
    (S Y : Finset α) (a b : α) (hab : a ≠ b)
    (ha : a ∉ S) (hb : b ∉ S) (hsize : Y.card = S.card + 1)
    (hsub : S ⊆ Y) (hay : a ∈ Y) (hby : b ∈ Y) : False := by
  have sub : insert a (insert b S) ⊆ Y :=
    insert_subset hay (insert_subset hby hsub)
  have h := card_le_card sub
  rw [card_insert_of_not_mem (show a ∉ insert b S by simp [hab, ha]),
    card_insert_of_not_mem hb, hsize] at h
  omega

/-- A tie in a descending lexicographic optimum under the first price
    would yield optimality for the adjacent swap as well. -/
theorem swap_tie (u v x y p q : ℝ) (h : x = y)
    (hopt : u * x + v * y ≥ u * q + v * p) :
    v * x + u * y ≥ v * p + u * q := by
  subst y
  linarith

/-- A common optimum on the sum gives a common optimum on its
    first summand, using the same second component both times. -/
theorem pass_to_summand (x₁ x₂ h₁ h₂ u₁ u₂ : ℝ)
    (h : x₁ + h₁ ≥ u₁ + h₁) (h' : x₂ + h₂ ≥ u₂ + h₂) :
    x₁ ≥ u₁ ∧ x₂ ≥ u₂ := by
  constructor <;> linarith

/-- The endpoints are on distinct sides of the gap of unselected labels. -/
theorem free_ends (h l : ℕ) (hh : 2 ≤ h) (lo : h ≤ l) (hi : l ≤ 2*h-2) :
    1 ≤ 2*h-1-l ∧ 2*h-1-l ≤ l ∧ 4*h-(2*h-1) ≥ 2 ∧
      l+1 < 2*h ∧ l+2 < 4*h := by
  omega

#print axioms no_common
#print axioms swap_tie
#print axioms pass_to_summand
#print axioms free_ends
end CyclicCorrelation
