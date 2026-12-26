import Std

/-! Interval extension via duals of positive predicates.
The graph application supplies the decision and support hypotheses.
Only deletion of coordinates in a positive support needs to lower rank. -/
namespace Deletion

def clip {X : Type} (ρ : X → Nat) (P : X → Prop) (a b : Nat) (x : X) :=
  b < ρ x ∨ (a ≤ ρ x ∧ P x)

variable {X E I : Type}

structure Model (X E I : Type) where
  ρ : X → Nat
  P : X → Prop
  raw : X → E → Prop
  erase : X → E → X
  absent : ∀ x e, ¬raw x e → erase x e = x
  keepNo : ∀ x e, P (erase x e) → P x
  signal : (E → Prop) → I → Prop
  positive : ∀ u v, (∀ e, u e → v e) → ∀ i, signal u i → signal v i
  support : ∀ x i, signal (raw x) i →
    signal (fun e => ρ (erase x e) < ρ x) i
  decideWith : X → (I → Prop) → Prop
  increasing : ∀ x u v, (∀ i, u i → v i) → decideWith x u → decideWith x v
  exactSigns : ∀ x, decideWith x (fun i => ¬signal (raw x) i) ↔ P x

variable (M : Model X E I) (a b : Nat) (short : X → Prop)

/-- Semantics of the dual positive circuit supplied with deletion answers. -/
def negSignal (x : X) (i : I) : Prop :=
  ¬M.signal (fun e => ¬short (M.erase x e)) i

theorem yesBound (spec : ∀ x, short x ↔ clip M.ρ M.P a b x)
    {x : X} (low : a ≤ M.ρ x) (yes : M.P x) :
    M.decideWith x (negSignal M short x) := by
  apply M.increasing x _ _ _ ((M.exactSigns x).mpr yes)
  intro i off signal
  apply off
  refine M.positive _ _ ?_ i signal
  intro e notShort
  exact Classical.byContradiction fun missing => notShort (by
    rw [M.absent x e missing]
    exact (spec x).mpr (.inr ⟨low, yes⟩))

theorem noBound (spec : ∀ x, short x ↔ clip M.ρ M.P a b x)
    {x : X} (high : M.ρ x ≤ b+1) (no : ¬M.P x) :
    ¬M.decideWith x (negSignal M short x) := by
  intro accepts
  apply no
  apply (M.exactSigns x).mp
  refine M.increasing x _ _ ?_ accepts
  intro i negative positive
  apply negative
  refine M.positive _ _ ?_ i (M.support x i positive)
  intro e drop test
  rcases (spec _).mp test with above | ⟨_, hit⟩
  · omega
  · exact no (M.keepNo x e hit)

theorem extend
    (spec : ∀ x, short x ↔ clip M.ρ M.P a b x)
    (x : X) :
    (b+1 < M.ρ x ∨ (a ≤ M.ρ x ∧ M.decideWith x (negSignal M short x))) ↔
      clip M.ρ M.P a (b+1) x := by
  constructor
  · rintro (above | ⟨low, accept⟩)
    · exact .inl above
    · by_cases high : M.ρ x ≤ b+1
      · exact .inr ⟨low, Classical.byContradiction fun no =>
          noBound M a b short spec high no accept⟩
      · exact .inl (by omega)
  · rintro (above | ⟨low, yes⟩)
    · exact .inl above
    · exact .inr ⟨low, yesBound M a b short spec low yes⟩

end Deletion

#print axioms Deletion.yesBound
#print axioms Deletion.noBound
#print axioms Deletion.extend
