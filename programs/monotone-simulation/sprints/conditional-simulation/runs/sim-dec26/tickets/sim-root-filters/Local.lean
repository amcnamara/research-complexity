import Std

namespace LocalPromise

/- A projected string z is fixed.  The positive rows that realize z can
   have several labels.  A negative row may be in many of the upper classes.
   A small circuit for a class pair rejects the whole corresponding class. -/
variable {I J R : Type}
variable (low : I → R → Prop) (high : J → R → Prop)
variable (small : I → J → Prop) (selected : I → J → R → Prop)

def test (x : R) : Prop := ∃ i, ∀ j, selected i j x

theorem keeps (complete : ∀ i j x, low i x → selected i j x)
    (x : R) (mem : ∃ i, low i x) : test selected x := by
  obtain ⟨i, ok⟩ := mem
  exact ⟨i, fun j => complete i j x ok⟩

theorem forces (sound : ∀ i j x, small i j → high j x → ¬ selected i j x)
    (y : R) (pass : test selected y) :
    ∃ i, ∀ j, high j y → ¬ small i j := by
  obtain ⟨i, all⟩ := pass
  exact ⟨i, fun j mem cheap => sound i j y cheap mem (all j)⟩

theorem forcingProperty (sound : ∀ i j x, small i j → high j x → ¬ selected i j x)
    (property : I → J → Prop) (suff : ∀ i j, ¬ property i j → small i j)
    (y : R) (pass : test selected y) :
    ∃ i, ∀ j, high j y → property i j := by
  obtain ⟨i, hi⟩ := forces high small selected sound y pass
  exact ⟨i, fun j hy => Classical.byContradiction fun no => hi j hy (suff i j no)⟩

/- Pinning a projection leaves correct truth on positives and under-approximates
   negatives, even if the omitted high bits are arbitrary. -/
theorem pin {W : Type} (h : W → Prop) (le : W → W → Prop)
    (mono : ∀ x y, le x y → h x → h y) (p n p' n' : W)
    (win : h p) (lose : ¬h n) (exactLow : p' = p) (below : le n' n) :
    h p' ∧ ¬h n' := by
  exact ⟨exactLow.symm ▸ win, fun ok => lose (mono _ _ below ok)⟩

theorem residual (d g b lo hi : Nat)
    (tailSum : lo + g = hi + b) (cannotSeparate : lo + d < hi) :
    b + d < g := by omega

#print axioms keeps
#print axioms forces
#print axioms forcingProperty
#print axioms pin
#print axioms residual
end LocalPromise
