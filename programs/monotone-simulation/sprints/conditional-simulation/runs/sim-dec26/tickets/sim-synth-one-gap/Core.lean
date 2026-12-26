import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

namespace SingleGap
open Finset

/-- Positive lower and complementary cuts are exclusive under the weight cap. -/
theorem exclusive (degree other a gap threshold : ℕ)
    (total : degree + other ≤ a + gap)
    (low : a + gap + 1 ≤ other + threshold) : degree < threshold := by
  omega

/-- Two disjoint certificates with complementary quotas fix the whole partition. -/
theorem pin {α : Type} [DecidableEq α] (high low ground : Finset α) (k : ℕ)
    (disj : Disjoint high low) (included : high ∪ low ⊆ ground)
    (many : k ≤ high.card) (rest : ground.card ≤ k + low.card) :
    high.card = k ∧ high ∪ low = ground := by
  have h := card_le_card included
  rw [card_union_of_disjoint disj] at h
  have h' : high.card = k := by omega
  refine ⟨h', eq_of_subset_of_card_le included ?_⟩
  rw [card_union_of_disjoint disj, h']
  exact rest

/-- Only a small number of panel vertices can pass the internal-degree test. -/
theorem surplus (panel candidates extra bound : ℕ)
    (incidence : candidates * panel ≤ (bound * panel) + 2 * extra)
    (pos : 0 < panel) :
    candidates ≤ bound + 2*extra/panel := by
  have used : (candidates - bound) * panel ≤ 2*extra := by
    rw [Nat.sub_mul]
    omega
  have gap := (Nat.le_div_iff_mul_le pos).mpr used
  omega

/-- The first displacement allowing an extra candidate, with panel = l-1. -/
theorem firstHit (l d : ℕ) (ok : 2 ≤ l) :
    (l-1 ≤ 2*d ↔ l/2 ≤ d) ∧
      (l+1)*l - 2*((l+1)/2) = l*(l-1) + 2*(l/2) := by
  have h : l*(l-1) + l = (l+1)*l - l := by
    rw [Nat.mul_sub, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    have hl : l ≤ l*l := Nat.le_mul_of_pos_right l (by omega)
    omega
  omega

#print axioms exclusive
#print axioms pin
#print axioms surplus
#print axioms firstHit
end SingleGap
