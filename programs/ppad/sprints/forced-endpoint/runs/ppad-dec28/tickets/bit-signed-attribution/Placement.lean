import Std

/- Checks on the added rows only. The interior of the old square is a premise. -/
namespace Placement

def stripe (l r c x : Int) : Nat :=
  if x < l ∨ r < x then 2 else if x < c then 0 else 1

def plain (a b c : Nat) : Prop := a = b ∨ a = c ∨ b = c

def safe (lower upper : Int → Nat) (x : Int) : Prop :=
  plain (lower x) (lower (x+1)) (upper (x+1)) ∧
  plain (lower x) (upper (x+1)) (upper x)

/-- The thresholds may differ anywhere strictly after the left endpoint. -/
theorem strip (l r a b x : Int) (ha : l < a ∧ a ≤ r) (hb : l < b ∧ b ≤ r) :
    safe (stripe l r a) (stripe l r b) x := by
  unfold safe plain stripe
  repeat' split
  all_goals omega

/-- Only two exterior vertices carry 0 and 1. -/
theorem foot (l r w x : Int) (hw : l < w ∧ w ≤ r) :
    safe (stripe (w-1) w w) (stripe l r w) x := by
  unfold safe plain stripe
  repeat' split
  all_goals omega

/-- The reflected colour order has the desired physical sign. Read the
rotated offsets from (21) in the new colour order 0,1,2. -/
def det (a b c : Int × Int) : Int :=
  (b.1 - a.1)*(c.2 - a.2) - (b.2 - a.2)*(c.1 - a.1)

theorem orientation (s : Int) (hs : s = 1 ∨ s = -1) :
    det (-s, -s) (0, 0) (0, -s) = -1 ∧
    det (-s, -s) (0, 0) (-s, 0) = 1 := by
  rcases hs with rfl | rfl <;> decide

/-- Both left and right extremes fit in the two bottom coarse boxes.
Here v is the old number of vertices, and the new number is 2*v. -/
theorem footprint (v : Int) (hv : 2 ≤ v) :
    let w := 144*v
    let s := 72*v
    let r := w + 9*v
    let l := r - 64*v
    w-s < l ∧ l < w ∧ w ≤ r ∧ r < w+s ∧ 64*v + 2 < s ∧
    l < r-3 ∧ r-3 ≤ r := by
  dsimp
  omega

theorem half (v u j w : Int) (hj : 9*u + 2 ≤ j ∧ j ≤ 9*u + 4) :
    (u < v → w + 5 ≤ w + 9*v - j) ∧ (v ≤ u → w + 9*v - j ≤ w-2) := by
  omega

#print axioms strip
#print axioms foot
#print axioms orientation
#print axioms footprint
#print axioms half

end Placement
