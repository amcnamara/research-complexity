import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Logic.Equiv.Defs

namespace ScanReview

variable {V : Type}

/-- Reached by at most n edges, including the centre itself. -/
def inside (G : V → V → Prop) (root : V) : ℕ → V → Prop
  | 0, v => root = v
  | n+1, v => inside G root n v ∨ ∃ u, inside G root n u ∧ G u v

/-- The two graphs are already restricted to the component's columns.
Only edges touching a target row can change. A new edge into such a row
has a former edge into one of these rows at the same starting vertex. -/
theorem induced (G H : V → V → Prop) (gate : V → Prop)
    (fixed : ∀ x y, ¬ gate x → ¬ gate y → (G x y ↔ H x y))
    (oldExit : ∀ x y, ¬ gate x → gate y → H x y → ∃ z, G x z ∧ gate z)
    (root : V) (R : ℕ) (far : ∀ y, inside G root R y → ¬ gate y) :
    (∀ y, inside G root R y ↔ inside H root R y) ∧
    (∀ x y, inside G root R x → inside G root R y → (G x y ↔ H x y)) := by
  refine ⟨?_, fun x y hx hy => fixed x y (far x hx) (far y hy)⟩
  induction R with
  | zero => exact fun _ => Iff.rfl
  | succ n ih =>
    have smaller : ∀ v, inside G root n v → ¬ gate v :=
      fun v hv => far v (Or.inl hv)
    have same := ih smaller
    intro y
    simp only [inside]
    constructor
    · rintro (prev | ⟨x,hx,e⟩)
      · exact Or.inl ((same y).mp prev)
      · have gy := far y (Or.inr ⟨x,hx,e⟩)
        exact Or.inr ⟨x, (same x).mp hx, (fixed x y (smaller x hx) gy).mp e⟩
    · rintro (prev | ⟨x,hx,e⟩)
      · exact Or.inl ((same y).mpr prev)
      · have gx := (same x).mpr hx
        have gy : ¬ gate y := by
          intro bad
          obtain ⟨z,ez,gz⟩ := oldExit x y (smaller x gx) bad e
          exact far z (Or.inr ⟨x,gx,ez⟩) gz
        exact Or.inr ⟨x,gx,(fixed x y (smaller x gx) gy).mpr e⟩

/-- The chosen cut depends on the placement. An invariant choice means
it also specifies the inverse map, without conditioning on any answers. -/
theorem coupling {P D A : Type} [Fintype P] (pick : P → D) (act : D → P → P)
    (cancel : ∀ p, act (pick p) (act (pick p) p) = p)
    (stable : ∀ p, pick (act (pick p) p) = pick p)
    (left right : P → A) (preserve : ∀ p, left p = right (act (pick p) p))
    (f : A → ℕ) :
    (∑ p, f (left p)) = ∑ p, f (right p) := by
  let step := fun p => act (pick p) p
  have inverse : Function.Involutive step := by
    intro p
    unfold step
    rw [stable, cancel]
  let e : P ≃ P := ⟨step, step, inverse, inverse⟩
  exact Fintype.sum_equiv e _ _ (fun p => congrArg f (preserve p))

#print axioms induced
#print axioms coupling
end ScanReview
