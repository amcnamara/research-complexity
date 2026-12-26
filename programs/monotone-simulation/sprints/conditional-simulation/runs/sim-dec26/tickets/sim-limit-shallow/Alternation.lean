import Mathlib.Data.Bool.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace ShallowAlternation

/-- The distinguished leaf is in the first child. x summarizes its other
    free variables, y all the (disjoint) sibling variables. -/
theorem andLive {A B : Type} (f : A → Bool → Bool) (g : B → Bool) :
    (∃ x y, (f x false && g y) ≠ (f x true && g y)) ↔
    (∃ x, f x false ≠ f x true) ∧ (∃ y, g y = true) := by
  constructor
  · rintro ⟨x,y,h⟩
    cases hy : g y with
    | false => simp [hy] at h
    | true =>
      simp [hy] at h
      exact ⟨⟨x,h⟩,⟨y,hy⟩⟩
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    exact ⟨x,y,by simp [hy,hx]⟩

theorem orLive {A B : Type} (f : A → Bool → Bool) (g : B → Bool) :
    (∃ x y, (f x false || g y) ≠ (f x true || g y)) ↔
    (∃ x, f x false ≠ f x true) ∧ (∃ y, g y = false) := by
  constructor
  · rintro ⟨x,y,h⟩
    cases hy : g y with
    | true => simp [hy] at h
    | false =>
      simp [hy] at h
      exact ⟨⟨x,h⟩,⟨y,hy⟩⟩
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    exact ⟨x,y,by simp [hy,hx]⟩

/-- The multiplicative recursion for the logarithmic slope,
    cross-multiplied to avoid any nonzero-denominator assumption. -/
theorem slope (q slopeIn : ℝ) (b : ℕ) :
    ((b+1 : ℝ)*(1-q)^b * slopeIn) * (1-q) =
      (1-q)^(b+1) * ((b+1 : ℝ) * slopeIn) := by
  rw [pow_succ]
  ring

#print axioms andLive
#print axioms orLive
#print axioms slope

end ShallowAlternation
