import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic

namespace SharedPrices

/-- If all pairs far in d are close in e, then e has small diameter. -/
theorem simultaneous {X : Type} (d e : X → X → ℝ)
    (dt : ∀ a b c, d a c ≤ d a b + d b c)
    (et : ∀ a b c, e a c ≤ e a b + e b c)
    (es : ∀ a b, e a b = e b a) (r s : ℝ) (hr : 0 ≤ r)
    (x y u v : X) (far : 2*r < d x y) (other : 3*s < e u v) :
    ∃ a b, r < d a b ∧ s < e a b := by
  by_contra h
  have close : ∀ a b, r < d a b → e a b ≤ s := by
    intro a b hab
    exact le_of_not_gt (fun h' => h ⟨a,b,hab,h'⟩)
  have near : ∀ a, e x a ≤ s ∨ e y a ≤ s := by
    intro a
    by_cases left : r < d x a
    · exact Or.inl (close x a left)
    · have ha := close a y (by linarith [dt x a y])
      exact Or.inr (by rw [es]; exact ha)
  have sides := close x y (by linarith)
  have hs : 0 ≤ s := by linarith [et x y x, et x x x, es x y]
  rcases near u with l|l <;> rcases near v with m|m <;>
    linarith [et u x v, et u y v, et x y v, et y x v, es u x, es u y, es x y]

end SharedPrices

#print axioms SharedPrices.simultaneous
