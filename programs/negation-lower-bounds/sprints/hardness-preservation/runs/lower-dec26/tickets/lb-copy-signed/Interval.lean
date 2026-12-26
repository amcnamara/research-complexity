import Std

namespace Interval

/-- The rise on each losing assignment is at least the whole search interval. -/
def bad : Nat → Nat → List Nat → Prop
  | _, _, [] => True
  | width, a, r :: rest => a + width ≤ r ∧ bad width r rest

theorem rise (width a : Nat) (rs : List Nat) (h : bad width a rs) :
    a + rs.length * width ≤ rs.getLast?.getD a := by
  induction rs generalizing a with
  | nil => simp
  | cons b tail ih =>
    rw [bad] at h
    have low := ih b h.2
    have high := h.1
    have e : (b :: tail).getLast?.getD a = tail.getLast?.getD b := by
      rw [List.getLast?_cons]
      rfl
    rw [e, List.length_cons, Nat.add_mul, Nat.one_mul]
    omega

theorem select (width a Q : Nat) (rs : List Nat)
    (range : rs.getLast?.getD a < 2^Q) (fit : 2^Q ≤ rs.length * width) :
    ¬ bad width a rs := by
  intro h
  have upper := rise width a rs h
  omega

/-- Truncated offset from the fixed rank. -/
def offset (a r width : Nat) : Nat := min (r-a) (width-1)

theorem evenCut (a r width j bit : Nat) (binary : bit ≤ 1)
    (le : a ≤ r) (inside : j < width) :
    j ≤ offset a r width ↔ 2*(a+j) ≤ 2*r + bit := by
  unfold offset
  omega

/-- True words may overshoot the interval. False words may hit its final rank. -/
theorem oddCut (a r width bit : Nat) (binary : bit ≤ 1)
    (le : a ≤ r) (lose : bit = 0 → r < a+width) :
    2*(a + offset a r width) + 1 ≤ 2*r + bit ↔ bit = 1 := by
  unfold offset
  omega

#print axioms rise
#print axioms select
#print axioms evenCut
#print axioms oddCut

end Interval
