import Mathlib.Data.Nat.Basic

namespace MovingBin

/-- A demand with two possible values always has a local mate if the
outside can carry either value. The observation can discard coordinates. -/
theorem freeDemand {S T I : Type} (active : S → Prop) (outside : T → Prop)
    (req : S → Bool) (bit : T → Bool) (obs : S → I)
    (zero : ∃ y, outside y ∧ bit y = false)
    (one : ∃ y, outside y ∧ bit y = true) (i : I) :
    (∃ x, active x ∧ obs x = i ∧ ∃ y, outside y ∧ bit y = req x) ↔
    (∃ x, active x ∧ obs x = i) := by
  constructor
  · rintro ⟨x,hx,hi,_⟩
    exact ⟨x,hx,hi⟩
  · rintro ⟨x,hx,hi⟩
    refine ⟨x,hx,hi,?_⟩
    cases req x
    · exact zero
    · exact one

/-- The lower endpoint only has to survive on witnessed positives.
Upper saturation and lower saturation have different justifications. -/
theorem tails (r d c N a z A Z : ℕ)
    (span : a + Z = A + z) (room : r+c ≤ A)
    (start : A ≤ Z) (stop : Z ≤ N) :
    let j := min N (d + A - (a+c))
    (a ≤ r+d → A ≤ r+c+j) ∧ (r+d ≤ z → r+c+j ≤ Z) := by
  dsimp only
  omega

/-- A conjunct need not be classified on dormant positive branches. -/
theorem mask (pass active yes no test : Prop)
    (unit : yes → active) (needed : yes → pass)
    (accept : active → yes → pass → test)
    (reject : active → no → ¬ test) :
    (yes → active ∧ test) ∧ (no → ¬ (active ∧ test)) := by
  exact ⟨fun y => ⟨unit y,accept (unit y) y (needed y)⟩,
    fun n h => reject h.1 n h.2⟩

#print axioms freeDemand
#print axioms tails
#print axioms mask
end MovingBin
