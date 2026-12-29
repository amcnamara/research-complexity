import Std

namespace UnionBudget.Refine

-- Projection size n and center size u before splitting an isolated group.
-- If the next center departs on the other axis, n' ≤ u. At an inexpensive
-- departure the new center size v lies in a middle range on this axis.
-- With no intervening split it is a half of u. Otherwise the last
-- intervening split was of a group of size at least n'/2.
theorem middle (n u n' v : Nat)
    (proper : u < n) (cheap : 9*n < 10*n')
    (inside : n' ≤ u) (upper : 2*v ≤ u+1)
    (lower : u ≤ 2*v+1 ∨ n' ≤ 4*v+2) :
    10*v < 9*n' ∧ n' < 10*v := by
  omega

-- If a center stays inside a previous one, its next size is at most a
-- rounded-up half, including the case of an old singleton.
theorem nested (n u n' v : Nat)
    (proper : u < n) (three : 3 ≤ n') (cheap : 9*n < 10*n')
    (upper : 2*v ≤ u+1) :
    10*v < 9*n' := by
  omega

-- Across a departure, the old center on the departing axis is lost
-- and at most the opposite center survives on the other axis.
theorem departure (m n u v m' n' : Nat)
    (lost : m' + u ≤ m) (kept : n' ≤ v)
    (cm : 9*m < 10*m') (cn : 9*n < 10*n') :
    10*u < m ∧ 9*n < 10*v := by
  omega

theorem shrink (u v : Nat) (two : 2 ≤ u) (half : 2*v ≤ u+1) :
    3*v ≤ 2*u := by
  omega

-- It is impossible for even the smaller child of a split of a largest
-- group to disappear while the projection loses at most a tenth.
theorem persist (n x y n' : Nat)
    (large : n ≤ 2*x) (two : 2 ≤ x) (half : x ≤ 2*y+1)
    (drop : n'+y ≤ n) : 10*n' ≤ 9*n := by
  omega

#print axioms middle
#print axioms nested
#print axioms departure
#print axioms shrink
#print axioms persist

end UnionBudget.Refine
