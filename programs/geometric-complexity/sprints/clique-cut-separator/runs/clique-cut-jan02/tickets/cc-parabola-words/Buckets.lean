import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TripleBuckets

/-- If both endpoint winners miss the same label, it has no strict
majority over its competitors at the new row. -/
theorem chord (t a b u v : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (ha : a ≤ u) (hb : b ≤ v) :
    (1-t)*a+t*b ≤ (1-t)*u+t*v :=
  add_le_add (mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr ht'))
    (mul_le_mul_of_nonneg_left hb ht)

/-- A losing choice can pay even the full incidence used at a label.
Here d is the winner, p the losing incidence and w the assigned mass. -/
theorem spare (d p w : ℝ) (hp : 2*p ≤ d) (hw : w ≤ d) :
    0 ≤ 2*(d-p)-w := by linarith

/-- Each step corrects only one endpoint of a pair. -/
theorem step (r s j : ℝ) (hr : 0 ≤ r) (hs : s ≤ 1)
    (hm : (j = 0 ∧ r = s) ∨ j = 1) :
    0 ≤ (r-s+j)/2 := by
  rcases hm with ⟨hj, h⟩ | hj <;> linarith

/-- Three two-step corrections and the three unused parts. The terms
u,v,w are intermediate cut values. The quantities i,j,k indicate
mismatches at the respective labels. -/
theorem triple (r s t x y z u v w i j k D : ℝ) :
    1-(r+s+t)/2 +
    ((r-u+i)/2 + (u-x+j)/2) +
    ((s-v+i)/2 + (v-y+k)/2) +
    ((t-w+j)/2 + (w-z+k)/2) + (D-i-j-k)
      = 1-(x+y+z)/2+D := by ring

#print axioms chord
#print axioms spare
#print axioms step
#print axioms triple
end TripleBuckets
