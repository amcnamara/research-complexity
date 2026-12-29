import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Parity

/-- If both signs of reach and, on a hit, the exact bit are
available, transmitting a new hit and its complement is positive
in these input wires. -/
theorem transmit (r nr use skip : Prop)
    (reach : nr ↔ ¬r) (pair : r → (skip ↔ ¬use)) :
    nr ∨ (r ∧ skip) ↔ ¬(r ∧ use) := by tauto

/-- The paired signs of reachability survive taking unions
over all old ways to reach a new vertex. -/
theorem unionStep {I : Type} (hit miss : I → Prop)
    (both : ∀ i, miss i ↔ ¬hit i) :
    (∀ i, miss i) ↔ ¬∃ i, hit i := by simp [both]

/-- A single-site defect in a connected parity system corrects
an odd required total. -/
theorem defect (s t : Bool) (h : (s ^^ t) = true) : (!s ^^ t) = false := by
  cases s <;> cases t <;> simp_all

/-- Charge small hanging parts to their roots with a bounded multiplier.
Removing a small exceptional set can only consume a bounded total. -/
theorem balance (n missing small large region d : ℕ)
    (sizes : n = missing + small + large)
    (loss : 2*large ≤ n) (bound : small ≤ d*region)
    (deleted : 4*missing ≤ n) : n ≤ 4*(d*region) := by omega

/-- A unique surviving equation reports the correct bit. -/
theorem uniqueEquation {X : Type} (P : X → Prop)
    (h : ∀ i j, P i → P j → i = j)
    (i : X) (hit : P i) (f : X → Bool) :
    (∃ j, P j ∧ f j = true) ↔ f i = true := by
  constructor
  · rintro ⟨j,hj,eq⟩
    exact h j i hj hit ▸ eq
  · intro hi
    exact ⟨i,hit,hi⟩

#print axioms transmit
#print axioms unionStep
#print axioms defect
#print axioms balance
#print axioms uniqueEquation
end Parity
