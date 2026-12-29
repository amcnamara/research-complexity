import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Abstract resource accounting only. In particular the reachability
hypothesis is proved for the proposed graph by hand. -/
namespace SwitchedBudget
open Finset
variable {V : Type}

/-- Live stops charge each data leaf to a live incoming edge, the
start of the live paths or a distinct exceptional component. Each dead
stop can be assigned at most one data leaf. -/
theorem capacity (live dead : Finset V) (leaves : V → ℕ)
    (liveExcess deadExcess taps tapsDead wires start skipped exceptions b s a : ℕ)
    (miss : s ≤ skipped + (∑ v ∈ live, leaves v) + ∑ v ∈ dead, leaves v)
    (early : a ≤ skipped + start + dead.card)
    (packet : (∑ v ∈ live, leaves v) ≤ wires + start + exceptions)
    (single : ∀ v ∈ dead, leaves v ≤ 1)
    (supply : wires + 1 ≤ live.card + liveExcess)
    (count : live.card + dead.card ≤ liveExcess + deadExcess + taps + 1)
    (prior : dead.card ≤ deadExcess + tapsDead)
    (sub : tapsDead + exceptions ≤ b) (bound : taps ≤ b) :
    s + a ≤ 2 * (liveExcess + deadExcess + b + start + skipped) := by
  have bd : (∑ v ∈ dead, leaves v) ≤ dead.card := calc
    _ ≤ ∑ _v ∈ dead, (1 : ℕ) := sum_le_sum single
    _ = dead.card := by simp
  omega

/-- One weak component of b discarded binary gates uses at most
b+1 incoming boundary signals. -/
theorem component (b edges inputs : ℕ) (tree : b ≤ edges + 1)
    (slots : inputs + edges ≤ 2*b) : inputs ≤ b + 1 := by omega

/-- Finite gate price including all three possible exits from elimination. -/
theorem price (G n r s a d b u h : ℕ)
    (elim : 3 * (2*n - s) + s + h + b ≤ G)
    (sub : a ≤ s ∧ s ≤ a + n ∧ s ≤ 2*n)
    (slots : s ≤ 1 ∨ h + 1 = s + d + u)
    (stop : s ≤ 1 ∨ (a = 0 ∧ s ≤ 2*d + 2*b + u + 1) ∨
        s + a ≤ 2 * (d + b + 1 + 4*r)) :
    11*n ≤ 2*G + 8*r + 4 := by omega

#print axioms capacity
#print axioms component
#print axioms price
end SwitchedBudget
