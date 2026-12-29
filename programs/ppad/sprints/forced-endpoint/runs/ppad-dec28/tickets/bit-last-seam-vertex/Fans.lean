import Mathlib.Data.Int.Basic
namespace SeamFans

def pulse (s k : ℤ) : ℤ := if k < 0 then 0 else if k = 0 then s else 3
def good (x : ℤ) : Prop := -1 ≤ x ∧ x ≤ 1

-- Raw words above the interface have slope minus one except near the path.
theorem vertical (s k : ℤ) (hs : 1 ≤ s ∧ s ≤ 2) :
    good (-1 + pulse s (k+1) - pulse s k) := by
  unfold good pulse
  split_ifs <;> omega

-- The offsets of the two sites on a down-right or horizontal edge
-- differ by the site drop minus the drop of the edge.
theorem upperStep (k e r p : ℤ) (he : 0 ≤ e ∧ e ≤ 1)
    (hr : 0 ≤ r ∧ r ≤ 1) (hp : 0 ≤ p ∧ p ≤ 1) :
    good (r-(1-e) + pulse (2-e) (k-r+p) - pulse (1+e) k) := by
  unfold good pulse
  split_ifs <;> omega

theorem lowerStep (k e r p : ℤ) (he : 0 ≤ e ∧ e ≤ 1)
    (hr : 0 ≤ r ∧ r ≤ 1) (hp : 0 ≤ p ∧ p ≤ 1-e) :
    good (r + pulse (1+e) (k-r+p) - pulse (2-e) k) := by
  unfold good pulse
  split_ifs <;> omega

-- The bottom value of the upper strip and the interface just below it.
theorem upperEdge (a k d e z b : ℤ) (ha : 6 ≤ a) (hd : 0 ≤ d ∧ d ≤ a-2)
    (hk : k = (d+1)/2) (he : e = d%2)
    (hz : z = a-4 ∨ z = a-3) (hb : b = 0 ∨ b = 1+e) :
    let raw := a-4-k+b
    good (raw-min z (a-3-k)) ∧ good (raw-min z (a-3-(k+1-e))) ∧
    1-a ≤ raw := by
  unfold good
  omega

-- At the top of the lower strip its last switch can occur only at d=0.
theorem lowerEdge (a b z : ℤ) (hb : b = 2 ∨ b = 3)
    (hz : z = 2-a ∨ z = 3-a) : good (z - (-a+b)) := by
  unfold good
  omega

-- No clipping on the region where the jump still depends on the path.
theorem lowerRoom (a d y j s : ℤ)
    (hd : 0 ≤ d ∧ d ≤ 2*a-2)
    (hj : 1 ≤ j ∧ j ≤ a-(d+1)/2)
    (hy : 1 ≤ y ∧ y ≤ a-(d+1)/2)
    (hs : 1 ≤ s ∧ s ≤ 2) :
    -(2*a-1-d) ≤ -y+pulse s (y-j) ∧
    -y+pulse s (y-j) ≤ 2*a-1-d := by
  unfold pulse
  split_ifs <;> omega

theorem upperRoom (a d y j s : ℤ) (ha : 6 ≤ a)
    (hd : 0 ≤ d ∧ d ≤ a-2)
    (hj : 3*a+1 ≤ j ∧ j ≤ 4*a-1-d)
    (hy : 3*a+1 ≤ y ∧ y ≤ 4*a-1-d)
    (hs : s = 1+d%2) :
    let v := 4*a-y-3-(d+1)/2+pulse s (y-j)
    y-4*a ≤ v ∧ -(2*a-1-d) ≤ v ∧ v ≤ 2*a-1-d := by
  unfold pulse
  split_ifs <;> omega

#print axioms vertical
#print axioms upperStep
#print axioms lowerStep
#print axioms upperEdge
#print axioms lowerEdge
#print axioms lowerRoom
#print axioms upperRoom
end SeamFans
