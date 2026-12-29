import Mathlib.Data.Int.Basic
namespace SeamMiddle

def base (a y : ℤ) := min (4*a-y) (max (-y) (y-2*a-1))
def center (a i : ℤ) := if i ≤ a+2 then -3 else -1
def shift (a j : ℤ) := if j ≤ a then 3 else 0
def pos (a i y : ℤ) := base a y -
  (if y < i then 0 else if y = i then (if i = 3*a then 2 else 1) else 3)
def pair (a i j y : ℤ) := pos a i y +
  (if y < j then 0 else if y = j then (if j ≤ a then 2 else 1) else 3)

-- In the centre there is room to flatten all the left values in a-1 steps.
set_option maxHeartbeats 1200000 in
theorem middle (a i y : ℤ) (ha : 12 ≤ a)
    (hi : a+1 ≤ i ∧ i ≤ 3*a) (hy : a+1 ≤ y ∧ y ≤ 3*a) :
    1-a ≤ pos a i y - center a i ∧ pos a i y - center a i ≤ a-1 := by
  unfold pos base center
  split_ifs <;> omega

-- Below the centre use the extra separation in the upward direction.
set_option maxHeartbeats 1200000 in
theorem below (a i j z : ℤ) (ha : 12 ≤ a)
    (hi : a+1 ≤ i ∧ i ≤ 3*a)
    (_hj : (1 ≤ j ∧ j ≤ a) ∨ (3*a+1 ≤ j ∧ j < 4*a))
    (hz : 0 ≤ z ∧ z ≤ a) :
    z-2*a ≤ pair a i j z - (center a i + shift a j) ∧
    pair a i j z - (center a i + shift a j) ≤ 2*a-z := by
  unfold pair pos base center shift
  split_ifs <;> omega

set_option maxHeartbeats 2000000 in
theorem above (a i j z : ℤ) (ha : 12 ≤ a)
    (hi : a+1 ≤ i ∧ i ≤ 3*a)
    (hj : (1 ≤ j ∧ j ≤ a) ∨ (3*a+1 ≤ j ∧ j < 4*a))
    (hok : i ≤ a+2 → 3*a < j → 3*a+3 ≤ j)
    (hz : 3*a < z ∧ z ≤ 4*a) :
    1-a ≤ pair a i j z - (center a i + shift a j) ∧
    pair a i j z - (center a i + shift a j) ≤ a-1 := by
  unfold pair pos base center shift
  split_ifs <;> omega

-- Changing j=F+3 to F+2 raises the word only at F+2 and F+3.
set_option maxHeartbeats 800000 in
theorem exception (a i z : ℤ) (ha : 12 ≤ a) (_hi : a+1 ≤ i ∧ i ≤ a+2)
    (_hz : 0 ≤ z ∧ z ≤ 4*a) :
    pair a i (3*a+2) z = pair a i (3*a+3) z +
      (if z = 3*a+2 then 1 else if z = 3*a+3 then 2 else 0) := by
  unfold pair
  split_ifs <;> omega

-- For one read the exceptional height change may require adding three.
theorem adjust (a d z y val : ℤ)
    (ha : 12 ≤ a) (hd : 1 ≤ d ∧ d ≤ 2*a-2)
    (hz : z = 3*a+3) (hy : a+1 ≤ y ∧ y ≤ 3*a)
    (hv : a-4-max d (z-2-y) ≤ val)
    (hr : -(2*a-1-d) ≤ val)
    (hl : val < a-3-max d (z-y)) :
    val = a-4-d ∧ d ≥ z-y ∧ 3 ≤ d ∧
    -(2*a-1-d) ≤ val+3 ∧ val+3 ≤ 2*a-1-d ∧
    val+3 ≤ a-3 := by
  omega

#print axioms middle
#print axioms below
#print axioms above
#print axioms exception
#print axioms adjust
end SeamMiddle
