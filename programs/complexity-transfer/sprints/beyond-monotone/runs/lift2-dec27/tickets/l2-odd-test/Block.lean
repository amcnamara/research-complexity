import Std.Tactic

/-!
The two logical steps of the interval circuit in blocksize.md.
The positive wires and all outside wires are fixed at one input.
Only the wires substituting for the unavailable negative literals vary.
-/
namespace OddBlock

def guard (lo width wt : Nat) (v : Prop) : Prop :=
  lo ≤ wt ∧ (lo + width < wt ∨ v)

/-- After one deletion the lower threshold supplies a missing sign on
    the bottom layer. -/
theorem layer (H wt rem : Nat) (bit : Prop)
    (atLayer : wt = H) (off : ¬ bit → rem = wt)
    (onBit : bit → rem + 1 = wt) :
    H ≤ rem ↔ ¬ bit := by
  constructor
  · intro ok b
    have := onBit b
    omega
  · intro b
    have := off b
    omega

/-- A child is the guarded membership answer after clearing one bit.
    Its value need not be the exact complement on the parent's band. -/
theorem step {ι : Type} (H width wt : Nat) (x : ι → Prop)
    (rem : ι → Nat) (f : Prop) (drop : ι → Prop)
    (off : ∀ j, ¬ x j → rem j = wt ∧ (drop j ↔ f))
    (onBit : ∀ j, x j → rem j + 1 = wt ∧ (drop j → f))
    (child : ι → Prop)
    (smaller : ∀ j, child j ↔ guard H width (rem j) (drop j))
    (test : (ι → Prop) → Prop)
    (mono : ∀ a b, (∀ j, a j → b j) → test a → test b)
    (correct : test (fun j => ¬ x j) ↔ f) :
    guard H (width + 1) wt (test child) ↔ guard H (width + 1) wt f := by
  constructor
  · rintro ⟨low, ov | run⟩
    · exact ⟨low, Or.inl ov⟩
    by_cases ov : H + (width + 1) < wt
    · exact ⟨low, Or.inl ov⟩
    refine ⟨low, Or.inr ?_⟩
    by_cases yes : f
    · exact yes
    apply correct.mp
    refine mono child _ ?_ run
    intro j accept one
    obtain ⟨eq, imp⟩ := onBit j one
    obtain ⟨_, over | accepted⟩ := (smaller j).mp accept
    · omega
    · exact yes (imp accepted)
  · rintro ⟨low, ov | yes⟩
    · exact ⟨low, Or.inl ov⟩
    refine ⟨low, Or.inr (mono (fun j => ¬ x j) child ?_ (correct.mpr yes))⟩
    intro j absent
    obtain ⟨eq, same⟩ := off j absent
    apply (smaller j).mpr
    exact ⟨by omega, Or.inr (same.mpr yes)⟩

#print axioms layer
#print axioms step
end OddBlock
