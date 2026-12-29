import Mathlib.Data.Int.Basic

namespace SeamAnchor

-- Transport from the right exterior: the residue uniquely determines
-- a signed step, provided the given numbers are integer lifts.
theorem step (u v : ℤ) (h : -1 ≤ u-v ∧ u-v ≤ 1) :
    v + ((u%3-v%3+1)%3-1) = u := by omega

theorem price (a X n : ℤ) (h : X ≤ 3*a-2) (hn : n ≤ a) :
    2*a + (X-2*a-1) + n ≤ 4*a-3 := by omega

def clip (v y : ℤ) := min (v-3) (max (-v) y)

-- c is the shift for the chosen group. z is the actual height of the
-- pair at a possibly different row in the starting column.
theorem rectangle (a x p c z d : ℤ) (ha : 10 ≤ a)
    (hx : 2*a+1 ≤ x ∧ x ≤ 4*a-2) (hc : c = 0 ∨ c = 3)
    (hz : -a-2 ≤ z ∧ z ≤ a+2)
    (hd : x-(2*a+1) ≤ d)
    (hv : -d ≤ p+c-z ∧ p+c-z ≤ d) :
    let u := clip (4*a-x) p + c
    x-4*a ≤ u ∧ u ≤ 4*a-x ∧ -d ≤ u-z ∧ u-z ≤ d := by
  dsimp only [clip]
  omega

theorem start (a p : ℤ) (ha : 10 ≤ a)
    (hp : -a-3 ≤ p ∧ p ≤ a+2) :
    clip (4*a-(2*a+1)) p = p := by
  unfold clip
  omega

theorem endColumn (u v : ℤ) (hu : -1 ≤ u ∧ u ≤ 1)
    (hv : -1 ≤ v ∧ v ≤ 1) (hc : u%3 = v%3) : u = v := by omega

#print axioms step
#print axioms price
#print axioms rectangle
#print axioms start
#print axioms endColumn

end SeamAnchor
