import Std

/-! Increasing the pulse height changes its lift pointwise upwards.
The two interiors in a strip of width three can carry that change over
any vertical distance. The other filler is for independent signed pairs. -/
namespace VertexRoute

def lane (a y : Int) : Int := min 0 (max (-3) (a-y))
def rise (u v x : Int) : Int := max u (min v (x-3))
def fall (u v x : Int) : Int := min u (max v (3-x))

theorem laneBounds (a b y : Int) (hab : a ≤ b) :
    -3 ≤ lane a y ∧ lane a y ≤ lane b y ∧ lane b y ≤ 0 := by
  unfold lane
  omega

theorem laneEdge (a y : Int) :
    lane a (y+1) ≤ lane a y ∧ lane a y ≤ lane a (y+1)+1 := by
  unfold lane
  omega

theorem endpoints (u v : Int) (hu : -3 ≤ u) (huv : u ≤ v) (hv : v ≤ 0) :
    rise u v 0 = u ∧ rise u v 3 = v := by
  unfold rise
  omega

theorem pairEnds (u v : Int) (hu : u ≤ 3) (huv : v ≤ u) (hv : -3 ≤ v) :
    fall u v 0 = u ∧ fall u v 6 = v := by
  unfold fall
  omega

-- All future transports keep past replies on the abandoned lane.
theorem below (a b y x : Int) (hy : y ≤ a) (hab : a ≤ b) :
    rise (lane a y) (lane b y) x = 0 := by
  unfold lane rise
  omega

theorem edge (u v x r s z : Int)
    (a : u ≤ r+1 ∧ r ≤ u+1) (b : v ≤ s+1 ∧ s ≤ v+1)
    (c : x ≤ z+1 ∧ z ≤ x+1) :
    rise u v x ≤ rise r s z + 1 ∧ rise r s z ≤ rise u v x + 1 ∧
    fall u v x ≤ fall r s z + 1 ∧ fall r s z ≤ fall u v x + 1 := by
  unfold rise fall
  omega

-- A trigger uses width three. Every ordinary read can block at
-- most one guard search (cost at most two) and one height (cost two).
theorem room (r n H changes other x y : Nat)
    (limit : r+n+2 ≤ H/6) (account : changes+other ≤ r)
    (hx : x ≤ 1+3*changes+2*other) (hy : y ≤ 2+2*(changes+other)) :
    x+5 ≤ H/2 ∧ y+4 ≤ H ∧ n ≤ H/6-r-2 := by omega

-- The two selected signs may be on either side independently.
theorem pairOrder (a b : Int) (ha : 0 ≤ a) (hb : b ≤ a) (cap : a ≤ 3)
    (lo : 0 ≤ b) (i j : Int) (hi : i = 0 ∨ i = 1) (hj : j = 0 ∨ j = 1) :
    let u := i*a-j*b
    let v := -(1-i)*a+(1-j)*b
    (-3 : Int) ≤ v ∧ v ≤ u ∧ u ≤ 3 ∧ u-v = a-b := by
  rcases hi with hi|hi <;> rcases hj with hj|hj <;> subst i <;> subst j <;>
    simp <;> omega

#print axioms laneBounds
#print axioms laneEdge
#print axioms endpoints
#print axioms pairEnds
#print axioms below
#print axioms edge
#print axioms room
#print axioms pairOrder
end VertexRoute
