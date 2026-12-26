import Std

namespace Tight

/-- For each bit, the two required data vertices and two replacements
    fit alongside a common bulk of b-2p vertices. There are also two
    different parts available for each bit in the maximum no graph. -/
theorem room (u p b : Nat) (large : 4*p+4 ≤ u) (six : 6 ≤ u)
    (half : b = (u+1)/2) :
    2*p ≤ b-1 ∧ 4*p+(b-2*p) ≤ u ∧
    2*(b-1) ≤ u ∧ u ≤ 3*(b-1) := by omega

/-- For the yes template, choose the first pair of vertices if the bit
    is on. For no, swap one of that pair into the other part iff on. -/
def chosen (bit : Bool) (x : Nat) : Bool :=
  if bit then decide (x < 2) else decide (2 ≤ x)

def group (bit : Bool) (x : Nat) : Nat :=
  if bit then x % 2 else x / 2

theorem readBit (d : Bool) :
    (chosen d 0 && chosen d 1) = d ∧
    decide (group d 0 ≠ group d 1) = d ∧
    [0,1,2,3].countP (chosen d) = 2 ∧
    [0,1,2,3].countP (fun x => group d x == 0) = 2 ∧
    [0,1,2,3].countP (fun x => group d x == 1) = 2 := by
  cases d <;> decide

/-- Both endpoint certificates can be moved to the desired mixed
    weight a without touching the p specified coordinates. -/
theorem adjust (N W T a p ones : Nat) (ho : ones ≤ p) (small : p ≤ W)
    (large : p+T ≤ N) (lo : W ≤ a) (hi : a ≤ T) :
    a-W ≤ N-W-(p-ones) ∧ T-a ≤ T-ones ∧
      W+(a-W) = a ∧ T-(T-a) = a := by omega

#print axioms room
#print axioms readBit
#print axioms adjust

end Tight
