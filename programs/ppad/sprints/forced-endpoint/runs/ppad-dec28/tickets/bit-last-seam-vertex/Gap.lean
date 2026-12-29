import Mathlib.Data.Int.Basic

namespace SeamGap

-- Distance from (0,z) to (d,y), where the slope of a diagonal is negative.
def dist (d z y : ℤ) := max d (max (z-y) (d+y-z))

theorem span (d z z' y : ℤ) :
    dist d z y + dist d z' y ≥ d + max (z-z') (z'-z) := by
  unfold dist
  omega

-- Values h(z), h(z'), k(z') for two possible initial columns.
theorem sandwich (d z z' y u v w : ℤ) (hd : 6 ≤ d)
    (hl : u-v ≤ max (z-z') (z'-z)) (hs : v-w ≤ 6) :
    u-dist d z y ≤ w+dist d z' y := by
  have := span d z z' y
  omega

theorem ceiling (d z y : ℤ) (hd : 0 ≤ d) :
    d ≤ dist d z y ∧ 0 ≤ dist d z y := by
  unfold dist
  omega

-- The two profiles that preclude a common continuation any earlier.
def B (a y : ℤ) := min (4*a-y) (max (-y) (y-2*a-1))
def C (a i j y : ℤ) :=
  B a y - (if y < i then 0 else if y = i then (if i = 3*a then 2 else 1)
           else 3) +
    (if y < j then 0 else if y = j then (if j ≤ a then 2 else 1) else 3)

theorem sharp (a d : ℤ) (ha : 10 ≤ a) (hd : 0 ≤ d ∧ d < 6) :
    C a (3*a) 1 (2*a+d) - C a (a+1) (4*a-1) (2*a) >
      dist d (2*a+d) (2*a) + dist d (2*a) (2*a) := by
  unfold C B dist
  split_ifs <;> omega

-- A request in a window of candidate cut positions leaves at worst
-- half the other candidates once the band of five has been deleted.
theorem choose (n l r s : ℕ) (hn : 2*s+4 ≤ n)
    (hp : n ≤ l+r+5) : s ≤ l ∨ s ≤ r := by
  omega

#print axioms span
#print axioms sandwich
#print axioms ceiling
#print axioms sharp
#print axioms choose
end SeamGap
