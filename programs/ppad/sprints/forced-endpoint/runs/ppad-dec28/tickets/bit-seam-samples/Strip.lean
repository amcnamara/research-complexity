import Std

/-! Integer-valued fillers on a vertical strip. Any two vertices joined by
a horizontal, vertical or diagonal edge differ by at most one in each
coordinate. The boundary height and the reference height each change
by at most one along such an edge. -/
namespace SeamStrip

def clamp (u ref t : Int) : Int :=
  min (max u (min ref t)) (max ref (-t))

theorem start (u ref a : Int) (b : -a ≤ u ∧ u ≤ a) :
    clamp u ref (-a) = u := by
  unfold clamp
  omega

theorem finish (u ref t : Int) (b : -t ≤ ref ∧ ref ≤ t) :
    clamp u ref t = ref := by
  unfold clamp
  omega

theorem fixed (u t : Int) : clamp u u t = u := by
  unfold clamp
  omega

theorem edge (u v r s t z : Int)
    (a : u ≤ v+1 ∧ v ≤ u+1) (b : r ≤ s+1 ∧ s ≤ r+1)
    (c : t ≤ z+1 ∧ z ≤ t+1) :
    clamp u r t ≤ clamp v s z + 1 ∧ clamp v s z ≤ clamp u r t + 1 := by
  unfold clamp
  omega

theorem noFull (x y z : Int)
    (a : x ≤ y+1 ∧ y ≤ x+1) (b : y ≤ z+1 ∧ z ≤ y+1)
    (c : z ≤ x+1 ∧ x ≤ z+1) (colour : Int → Nat) :
    colour x = colour y ∨ colour y = colour z ∨ colour z = colour x := by
  have h : x = y ∨ y = z ∨ z = x := by omega
  rcases h with h|h|h <;> simp [h]

-- a is the absolute lift at one of the ends, m the midpoint bound,
-- and z the absolute lift after y steps from that end.
theorem excursion (W n y z a m : Int) (endpt : a ≤ 3*n)
    (mid : m ≤ W-32*n+3*n) (e1 : z ≤ a+y) (e2 : z ≤ m+W-y) :
    z ≤ W-13*n := by omega

theorem room (n W : Int) (hn : n ≥ 1) :
    3*n + (W-13*n) + 2*(3*n) ≤ W-2 := by omega

#print axioms start
#print axioms finish
#print axioms fixed
#print axioms edge
#print axioms noFull
#print axioms excursion
#print axioms room
end SeamStrip
