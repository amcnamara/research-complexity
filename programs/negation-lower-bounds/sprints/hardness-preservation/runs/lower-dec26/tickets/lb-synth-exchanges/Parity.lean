import Std

/- Read a binary word through the two-state part of the control.
The special initial branch is omitted from these lists. -/
namespace BinarySwitch

def run (s : Bool) : List Bool → Bool
  | [] => s
  | b :: t => run (s != b) t

theorem opposite (s : Bool) (w : List Bool) : run (!s) w = !(run s w) := by
  induction w generalizing s with
  | nil => rfl
  | cons b t ih =>
    simp only [run]
    have h : ((!s) != b) = (!(s != b)) := by cases s <;> cases b <;> rfl
    rw [h, ih]

theorem flip (s b : Bool) (pre post : List Bool) :
    run s (pre ++ ((!b) :: post)) ≠ run s (pre ++ (b :: post)) := by
  induction pre generalizing s with
  | nil =>
    have h : (s != (!b)) = (!(s != b)) := by cases s <;> cases b <;> rfl
    simp only [List.nil_append,run,h,opposite]
    cases run (s != b) post <;> decide
  | cons x t ih => exact ih (s != x)

/-- An exchange avoiding the right root preserves its assigned predecessor.
If that predecessor records the run, a one-bit data switch must hit the root. -/
theorem hit (s b : Bool) (pre post : List Bool) (touch : Prop)
    (avoids : ¬touch →
      run s (pre ++ ((!b) :: post)) = run s (pre ++ (b :: post))) :
    touch := by
  apply Classical.byContradiction
  exact fun h => flip s b pre post (avoids h)

#print axioms opposite
#print axioms flip
#print axioms hit
end BinarySwitch
