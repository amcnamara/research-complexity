import Init

namespace DenseOrders

def digit (b : Bool) : Int := if b then 1 else 0

/-- i is array usage. y is the own exit. h is the third flag on the
    same copy. The first port is bound to the complement of the bit. -/
def localCost (i y x h : Bool) : Int :=
  (1 - digit i - digit y) +
  (1 - digit x - digit y + 2 * digit x * digit y) +
  digit x + digit h

theorem oldZero (i y x h : Bool) (ok : (i && y) = false) :
    0 ≤ localCost i y x h ∧
    (localCost i y x h = 0 ↔
      i = false ∧ y = true ∧ x = false ∧ h = false) := by
  revert ok
  cases i <;> cases y <;> cases x <;> cases h <;> decide

theorem newZero (i y x h : Bool) (ok : (i && y) = false) :
    0 ≤ localCost i y x h - 2 * digit x * digit h ∧
    (localCost i y x h - 2 * digit x * digit h = 0 ↔
      y = !i ∧ x = i ∧ h = i) := by
  revert ok
  cases i <;> cases y <;> cases x <;> cases h <;> decide

/-- Lattice coefficient gap for three lexicographic levels.
    v and g may have either sign away from the intended inputs.
    d, g and v are penalties and j is the final reward. -/
theorem hierarchy (L d g v j : Int) (hL : 1 < L)
    (hb : -L < g ∧ -L < v ∧ j < L)
    (hd : 0 < d ∨ d = 0 ∧ (0 < g ∨ g = 0 ∧ 0 < v)) :
    j - L * (v + L * (g + L * d)) < 0 := by
  have step : ∀ a b : Int, 0 < a → -L < b → 0 < b + L * a := by
    intro a b ha h
    have m : L * 1 ≤ L * a := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    rw [Int.mul_one] at m
    omega
  have t : 0 < v + L * (g + L * d) := by
    cases hd with
    | inl h => exact step _ _ (step _ _ h hb.1) hb.2.1
    | inr h =>
      rw [h.1, Int.mul_zero, Int.add_zero]
      cases h.2 with
      | inl k => exact step _ _ k hb.2.1
      | inr k => rw [k.1, Int.mul_zero, Int.add_zero]; exact k.2
  have m := Int.mul_le_mul_of_nonneg_left (show 1 ≤ v + L * (g + L * d) by omega)
    (show 0 ≤ L by omega)
  rw [Int.mul_one] at m
  omega

/-- Any nonempty diagonal competitor loses after one unit of price
    is removed. Its reward above the central test is at most t. -/
theorem unitDrop (t u reward : Int) (ht : 0 < t) (hu : 2*t ≤ u)
    (hr : reward ≤ t) : reward - u < 0 := by
  omega

#print axioms oldZero
#print axioms newZero
#print axioms hierarchy
#print axioms unitDrop

end DenseOrders
