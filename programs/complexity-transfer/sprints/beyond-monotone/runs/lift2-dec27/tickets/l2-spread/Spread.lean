import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Spread
open Finset

/-- A success charged at entry to a strictly higher level can be
counted at most once per listed value. Index zero is a free entry. -/
theorem entrances (R : ℕ) (L : Finset ℕ) (D : ℕ → ℕ) (h : Monotone D) :
    ((range R).filter (fun i => D i ∈ L ∧ (i = 0 ∨ D (i-1) < D i))).card ≤ L.card := by
  apply card_le_card_of_injOn D
  · intro i hi
    exact (mem_filter.mp hi).2.1
  · intro i hi j hj he
    have jumpi := (mem_filter.mp hi).2.2
    have jumpj := (mem_filter.mp hj).2.2
    rcases Nat.lt_trichotomy i j with hij | heq | hji
    · have hle := h (show i ≤ j-1 by omega)
      omega
    · exact heq
    · have hle := h (show j ≤ i-1 by omega)
      omega

/-- Integer masses with common denominator B. At stage i the mass
of charged hits dominates K/B times the mass of all list hits. -/
theorem weighted (R K B budget : ℕ) (charges hits : ℕ → ℕ)
    (at_stage : ∀ i ∈ range R, K * hits i ≤ B * charges i)
    (cap : ∑ i ∈ range R, charges i ≤ budget) :
    K * ∑ i ∈ range R, hits i ≤ B * budget := by
  rw [Finset.mul_sum]
  exact (Finset.sum_le_sum at_stage).trans (by
    rw [← Finset.mul_sum]
    exact Nat.mul_le_mul_left B cap)

/-- A candidate branch (i,j) is exact on the selected sum. -/
theorem recover (q d i j : ℕ) (selected : i+j = q+d) :
    (i ≤ q ∧ j ≤ d) ↔ i = q ∧ j = d := by omega

/-- Substitution in the output when a new monotone rank is added. -/
theorem reuse (q d : ℕ) (active : Finset ℕ) (answers : ℕ → Prop)
    (mem : q ∈ active) :
    (∃ i ∈ active, ∃ j, i+j = q+d ∧ i ≤ q ∧ j ≤ d ∧ answers i) ↔ answers q := by
  constructor
  · rintro ⟨i, _, j, h, hi, hj, hs⟩
    have e := ((recover q d i j h).mp ⟨hi,hj⟩).1
    exact e ▸ hs
  · exact fun h => ⟨q, mem, d, rfl, le_rfl, le_rfl, h⟩

#print axioms entrances
#print axioms weighted
#print axioms recover
#print axioms reuse
end Spread
