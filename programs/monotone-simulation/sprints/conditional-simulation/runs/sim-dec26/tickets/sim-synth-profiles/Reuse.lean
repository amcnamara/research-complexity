import Mathlib.Data.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Profiles
open Finset

/-- Hits only need completeness at the single matching count.
    A passing smaller count cannot overshoot the upper rejection margin. -/
theorem routed (width start localWeight outside extra slack : ℕ)
    (lo : start ≤ localWeight + outside)
    (hi : localWeight + outside < start + width) (room : width ≤ slack+1)
    (truth : Prop) (answer : ℕ → Prop)
    (complete : truth → answer localWeight)
    (sound : ∀ i, extra + localWeight ≤ extra + i + slack → answer i → truth) :
    (∃ i, start ≤ outside + i ∧ answer i) ↔ truth := by
  constructor
  · rintro ⟨i, pass, accepts⟩
    exact sound i (by omega) accepts
  · intro h
    exact ⟨localWeight, by omega, complete h⟩

/-- Reuse one bank per piece for all band starts. One output per count
    and the zero count cost at most two per input on nonempty pieces. -/
theorem banks {I : Type} (pieces : Finset I) (m : I → ℕ) (n : ℕ)
    (nonempty : ∀ i ∈ pieces, 1 ≤ m i)
    (budget : ∑ i ∈ pieces, m i ≤ n) :
    ∑ i ∈ pieces, (m i + 1) ≤ 2*n := by
  rw [sum_add_distrib]
  have hc := sum_le_sum nonempty
  omega

#print axioms routed
#print axioms banks
end Profiles
