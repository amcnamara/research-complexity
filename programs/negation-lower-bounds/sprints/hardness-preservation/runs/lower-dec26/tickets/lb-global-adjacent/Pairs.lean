import Mathlib.Data.Finset.Card

namespace AdjacentPairs
open Finset

/-- A reserved pair of units covers one complete component of order
    four. An odd number of doubled units cannot be covered that way. -/
theorem parity (h tiles : ℕ) (even : h%2 = 0) :
    4*tiles ≠ 2*(3*h+1) := by omega

/-- Two upper copies of the doubled graph and the four-cycle side. -/
theorem difference (h links : ℕ) (pos : 0 < h) (base : 2*links = 3*h) :
    8*(3*(h-1)+6+links) + h = 4*(3*h+1) + (25*h+20) := by omega

/-- An edge choice at one base location controls only its own
    unpaired parity. Toggling an incident link changes this parity. -/
theorem toggle (size used next : ℕ) (old : used ≤ size) (new : next ≤ size)
    (flip : next = used+1 ∨ used = next+1) :
    (size-used)%2 + (size-next)%2 = 1 := by omega

/-- Two partial matchings agreeing outside a free region give the
    same choices at reserved endpoints. -/
theorem preserve {V : Type} [DecidableEq V]
    (old new reserved changed : Finset V) (holds : reserved ⊆ old)
    (save : old \ changed ⊆ new)
    (safe : Disjoint reserved changed) : reserved ⊆ new := by
  intro v hv
  exact save (mem_sdiff.mpr ⟨holds hv, disjoint_left.mp safe hv⟩)

#print axioms parity
#print axioms difference
#print axioms toggle
#print axioms preserve
end AdjacentPairs
