import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

/-! Counting pinnings. Each pair gets a bit indicating the pinned member and
    another bit giving its value. A pattern can omit, require 0 or require 1
    on each member independently. -/

namespace PairBudget
open Finset

abbrev Pin := Bool × Bool
abbrev Pattern := Option Bool × Option Bool

def good (c : Pattern) (p : Pin) : ℕ :=
  let fixed := if p.1 then c.2 else c.1
  let free := if p.1 then c.1 else c.2
  if free.isSome ∧ (fixed = none ∨ fixed = some p.2) then 1 else 0

theorem pair (c : Pattern) : ∑ p : Pin, good c p ≤ 2 := by
  rw [Fintype.sum_prod_type]
  simp only [Fintype.sum_bool]
  rcases c with ⟨_ | (_ | _), _ | (_ | _)⟩ <;> decide

variable {J A : Type} [Fintype J] [DecidableEq J] [Fintype A]

def eligible (c : J → Pattern) (s : Finset J) (p : J → Pin) :=
  ∏ j, if j ∈ s then good (c j) (p j) else 1

theorem fixedSet (c : J → Pattern) (s : Finset J) :
    2^s.card * ∑ p, eligible c s p ≤ Fintype.card (J → Pin) := by
  let f (j : J) (b : Pin) := if j ∈ s then good (c j) b else 1
  have e := Fintype.prod_sum (κ := fun _ : J => Pin) f
  change 2^s.card * (∑ p : J → Pin, ∏ j, f j (p j)) ≤ _
  rw [← e]
  have h2 : (2:ℕ)^s.card = ∏ j : J, if j ∈ s then 2 else 1 := by
    rw [← prod_filter]
    simp
  have card : Fintype.card (J → Pin) = ∏ _ : J, Fintype.card Pin := by
    simp [Fintype.card_fun]
  rw [h2, ← prod_mul_distrib, card]
  apply prod_le_prod (fun _ _ => Nat.zero_le _)
  intro j _
  by_cases h : j ∈ s
  · have b := pair (c j)
    simp only [f, h, if_true]
    have e4 : Fintype.card Pin = 4 := by simp [Pin]
    rw [e4]
    omega
  · simp [f, h]

/-- The left side uses the best active set for each pinning. No independence of
    that choice is needed. The outside assignments do not enter this count. -/
theorem adaptive (c : J → Pattern) (s : A → Finset J) (m : ℕ)
    (sizes : ∀ a, (s a).card = m) (pick : (J → Pin) → A) :
    2^m * (∑ p, eligible c (s (pick p)) p) ≤
      Fintype.card (J → Pin) * Fintype.card A := by
  have h : (∑ p, eligible c (s (pick p)) p) ≤
      ∑ p : J → Pin, ∑ a, eligible c (s a) p := by
    apply sum_le_sum
    intro p _
    exact single_le_sum (f := fun a => eligible c (s a) p)
      (fun _ _ => Nat.zero_le _) (mem_univ (pick p))
  refine (Nat.mul_le_mul_left _ h).trans ?_
  have card : Fintype.card (J → Pin) * Fintype.card A =
      ∑ _ : A, Fintype.card (J → Pin) := by simp [mul_comm]
  rw [sum_comm, mul_sum, card]
  exact sum_le_sum fun a _ => by simpa [sizes] using fixedSet c (s a)

#print axioms pair
#print axioms fixedSet
#print axioms adaptive

end PairBudget
