import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalCuts

/-- Split a direction into a normal-span direction with data t,u and a
    chart direction. s is a free single, f the contribution of the retained
    pair fields, z one free bit (or a sum pairing for u and s). -/
theorem split {K : Type*} [CommRing K] (a e t u s z f : K) :
    a-(e*t+(s+e*u)*z+f) = (a-e*t)-((s+e*u)*z+f) ∧
    a = e*t+(a-e*t) ∧ s = -e*u+(s+e*u) := by
  constructor
  · ring
  constructor <;> ring

/-- A single common normal value cancels across the two output supports. -/
theorem common {K : Type*} [AddCommGroup K] (h u v : K) :
    h+u=h+v ↔ u=v := add_right_inj h

theorem slope {K : Type*} [CommRing K] [IsDomain K] (c u v t : K) (ht : t≠0) :
    c+t*u=c+t*v ↔ u=v := by
  constructor
  · intro e
    exact mul_left_cancel₀ ht (add_left_cancel e)
  · intro e
    rw [e]

/-- Once a set of max slots is selected jointly, count nodes only once.
    No premise requires identical values at other prices. -/
theorem noFactor (s bypass other kept minPrev : ℕ)
    (part : s=bypass+other+kept) (valid : minPrev ≤ kept) :
    minPrev+bypass+other ≤ s := by omega

#print axioms split
#print axioms common
#print axioms slope
#print axioms noFactor
end LocalCuts
