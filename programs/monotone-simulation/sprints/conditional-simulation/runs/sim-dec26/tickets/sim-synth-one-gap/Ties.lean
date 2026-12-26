import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SingleGap
open Finset

/-- Orient each missing pair once, arbitrarily. -/
theorem dropEnds {α : Type} [DecidableEq α] (host : Finset α)
    (bad : Finset (α × α)) (edge : α → α → Prop) (k : ℕ)
    (complete : ∀ x ∈ host, ∀ y ∈ host, x ≠ y →
      edge x y ∨ (x,y) ∈ bad ∨ (y,x) ∈ bad)
    (budget : k + bad.card ≤ host.card) :
    ∃ good ⊆ host, k ≤ good.card ∧
      ∀ x ∈ good, ∀ y ∈ good, x ≠ y → edge x y := by
  let gone := bad.image Prod.fst
  refine ⟨host \ gone, sdiff_subset, ?_, ?_⟩
  · have count : gone.card ≤ bad.card := card_image_le
    have lower := le_card_sdiff gone host
    omega
  · intro x hx y hy ne
    obtain ⟨a,b⟩ := mem_sdiff.mp hx
    obtain ⟨c,d⟩ := mem_sdiff.mp hy
    rcases complete x a y c ne with ok | xy | yx
    · exact ok
    · exact False.elim (b (mem_image_of_mem Prod.fst xy))
    · exact False.elim (d (mem_image_of_mem Prod.fst yx))

/-- Rounding down scores with less than one unit total error
    preserves exact integer equality cases for acceptance. -/
theorem rounded (low ideal : ℝ) (target actual : ℕ)
    (rounding : low ≤ ideal ∧ ideal < low + 1)
    (bound : ideal ≤ actual) :
    ((target : ℝ) ≤ ideal → (target : ℝ) < low + 1) ∧
    ((target : ℝ) < low + 1 → target ≤ actual) := by
  constructor
  · exact fun h => lt_of_le_of_lt h rounding.2
  · intro h
    have h' : (target : ℝ) < (actual : ℝ) + 1 := by linarith [rounding.1]
    exact Nat.lt_succ_iff.mp (by exact_mod_cast h')

#print axioms dropEnds
#print axioms rounded
end SingleGap
