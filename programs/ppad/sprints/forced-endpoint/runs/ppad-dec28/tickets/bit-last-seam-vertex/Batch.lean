import Mathlib.Data.Int.Basic

namespace SeamBatch

-- d is the number of steps to the right from an anchor.
def step (d y z : ℤ) := max d (max (y-z) (d+z-y))

theorem spread (p q b c t : ℤ)
    (hb : p ≤ b ∧ b ≤ p+3) (hc : q ≤ c ∧ c ≤ q+3)
    (ht : p-q ≤ t ∧ q-p ≤ t) :
    b-c ≤ t+3 ∧ c-b ≤ t+3 := by omega

-- All involved heights are measured in their original rows.
theorem same (d e y x z : ℤ) (hd : 3 ≤ d) (he : 3 ≤ e) :
    max (y-x) (x-y) + 3 ≤ step d y z + step e x z := by
  unfold step
  omega

-- The point y borrows row y+1. If it is only two columns from the
-- shared column, the point x must be at least four columns away.
theorem offset (d e y x z : ℤ) (hd : 2 ≤ d) (he : 4 ≤ e) :
    max (y+1-x) (x-y-1) + 3 ≤ step d y z + step e x z := by
  unfold step
  omega

-- In the intervening column borrow only up to and including the row
-- of the single query. All higher rows keep their original values.
def fold (y x : ℤ) := if x ≤ y then x+1 else x
theorem adaptiveRow (y x z : ℤ) :
    max (y+1-fold y x) (fold y x-y-1) + 3 ≤
      step 2 y z + step 3 x z := by
  unfold step fold
  split_ifs <;> omega

theorem foldWithin (y x z : ℤ) :
    max (fold y x-fold y z) (fold y z-fold y x) ≤ max (x-z) (z-x) := by
  unfold fold
  split_ifs <;> omega

theorem foldEdge (y x : ℤ) :
    max (fold y x-y-1) (y+1-fold y x) ≤ step 1 x y := by
  unfold fold step
  split_ifs <;> omega

theorem earlier (d y x s : ℤ) (hd : 1 ≤ d) (hs : 0 ≤ s ∧ s ≤ 1) :
    max (x-y-s) (y+s-x) ≤ step d x y := by
  unfold step
  omega

theorem cost (n empty occupied q low : ℤ)
    (total : n = empty+occupied) (blocked : empty ≤ 1 + (q-occupied)+low) :
    n-1 ≤ q+low := by omega

theorem pivots (W a b q : ℤ) (hq : a+b ≤ q) :
    2*W-1-q ≤ max 0 (W-a) + max 0 (W-1-b) := by omega

#print axioms spread
#print axioms same
#print axioms offset
#print axioms adaptiveRow
#print axioms foldWithin
#print axioms foldEdge
#print axioms earlier
#print axioms cost
#print axioms pivots
end SeamBatch
