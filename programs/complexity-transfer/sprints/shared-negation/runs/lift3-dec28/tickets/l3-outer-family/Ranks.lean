import Mathlib.Tactic

namespace LiftThree.Guard.Ranks

/-- Lower bounds for the attainable rank at the first midpoint. -/
theorem midpoint (z s a ρ L U : ℕ) (left : min z (ρ-s) ≤ L+a)
    (right : min (z+4*s) (ρ-s) ≤ U+a) (late : ρ+s ≤ z+4*s → ρ ≤ U+a) :
    min (z+2*s) ρ ≤ min (L+2*s) U + a := by omega

/-- Interpolate the midpoint or exterior bounds through a second block. -/
theorem inside (z x len a ρ L U r : ℕ) (pos : x ≤ len)
    (left : min z ρ ≤ L+2*a) (right : min (z+len) ρ ≤ U+2*a)
    (mix : min (L+x) U ≤ r+a) : min (z+x) ρ ≤ r+3*a := by omega

/-- A list still has at least a quarter of its width in reserve. -/
theorem reserve (d a b : ℕ) (loss : d ≤ 3*a) (budget : 4*a ≤ b) :
    b ≤ 4*(b-d) := by omega

/-- A terminal test based only on the projected target accepts a genuine
    zero witness incorrectly if the projection kills an exterior target. -/
theorem collision {F V Y : Type} [Field F] [AddCommGroup V] [Module F V]
    [AddCommGroup Y] [Module F Y] (W : Submodule F V) (C : V →ₗ[F] Y)
    (t : V) (out : t ∉ W) (killed : C t = 0) :
    (∃ w ∈ W, C w = C t) ∧ ¬ (∃ w ∈ W, w = t) := by
  refine ⟨⟨0, W.zero_mem, by simp [killed]⟩, ?_⟩
  rintro ⟨w, hw, eq⟩
  exact out (eq ▸ hw)

#print axioms midpoint
#print axioms inside
#print axioms reserve
#print axioms collision

end LiftThree.Guard.Ranks
