import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ApexCaps

-- Every point in a common summand must coincide. A shared exposing
-- vector identifies the point, opposite vectors make it unique.
theorem opposite {X : Type*} (a b p : X) (f g : X → ℝ)
    (hfa : ∀ x, f x ≤ f a) (hfb : ∀ x, f b ≤ f x)
    (hga : ∀ x, g x ≤ g a) (hgb : ∀ x, g x ≤ g b)
    (fg : ∀ x, g x = g a → x = a)
    (ff : ∀ x, f x = f a → x = a) : p = a := by
  have he := fg b (le_antisymm (hga b) (hgb a))
  subst b
  exact ff p (le_antisymm (hfa p) (hfb p))

theorem cap (S x p : ℝ) (hs : 0 < S) (hx : x ≤ 3*S/16)
    (hp : -(3*S/16) ≤ p) : x < p + S := by linarith

theorem newBound (S x : ℝ) (hs : 0 < S) (hx : x ≤ 3*S/16) :
    x + 2*S ≤ 3*S := by linarith

-- u is the value of the horizontal component from one patch at
-- the second price. A different component cannot also attain there.
theorem sameComponent (u v a b : ℝ) (hv : u < v) (hb : a ≤ b)
    (he : u + a = v + b) : False := by linarith

#print axioms opposite
#print axioms cap
#print axioms newBound
#print axioms sameComponent
end ApexCaps
