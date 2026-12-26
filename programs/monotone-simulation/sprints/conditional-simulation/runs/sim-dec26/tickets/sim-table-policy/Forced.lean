import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A forced set of high-price labels and a simultaneous limit on omissions.
   R can be the set of negative labels of any one accepting proof. -/
namespace Policy
open Finset
variable {E : Type} [DecidableEq E]

theorem omitted (A X R : Finset E) (l : ℕ) (disj : Disjoint A X)
    (all : A ∪ X = (A ∪ X ∪ R))
    (paid : (A ∪ X).card ≤ (X ∪ R).card + l) :
    (A \ R).card ≤ l := by
  have eq : (A ∪ X) \ (X ∪ R) = A \ R := by
    ext i
    have h : i ∈ A → i ∉ X := fun a b => disjoint_left.mp disj a b
    simp only [mem_sdiff, mem_union]
    tauto
  have sub : X ∪ R ⊆ A ∪ X := by
    intro i hi
    rw [all]
    rcases mem_union.mp hi with h|h
    · exact mem_union_left _ (mem_union_right _ h)
    · exact mem_union_right _ h
  rw [← eq, card_sdiff sub]
  omega

theorem forcedMass (p : E → ℝ) (A R B : Finset E) (l : ℕ)
    (price : (3:ℝ)/10 ≤ ∑ i ∈ A, p i)
    (few : (A \ R).card ≤ l) (forced : B ⊆ R) (inside : R ⊆ A)
    (cap : ∀ i ∈ A, i ∉ B → (12:ℝ) * l * p i ≤ 1) :
    (1:ℝ)/5 ≤ ∑ i ∈ R, p i := by
  have mass := sum_sdiff inside (f := p)
  by_cases hl : l = 0
  · have z : A \ R = ∅ := card_eq_zero.mp (by omega)
    rw [z, sum_empty] at mass
    linarith
  have hl' : 0 < (l : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hl
  have tail : 12 * (l : ℝ) * (∑ i ∈ A \ R, p i) ≤ l := by
    rw [mul_sum]
    calc
      _ ≤ ∑ _i ∈ A \ R, (1:ℝ) := by
        refine sum_le_sum fun i hi => ?_
        have h := mem_sdiff.mp hi
        exact cap i h.1 (fun b => h.2 (forced b))
      _ = ((A \ R).card : ℝ) := by simp
      _ ≤ _ := by exact_mod_cast few
  have cut : 12 * (∑ i ∈ A \ R, p i) ≤ 1 := by
    apply le_of_mul_le_mul_left _ hl'
    linarith
  linarith

#print axioms omitted
#print axioms forcedMass
end Policy
