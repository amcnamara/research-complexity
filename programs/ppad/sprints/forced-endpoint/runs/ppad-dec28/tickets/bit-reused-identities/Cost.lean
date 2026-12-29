import Std

namespace Reused.Price

/-- Per parent A counts slots with one payment, B the other
    assigned triple slots, V assigned heavier slots and r the
    reserved width. W counts the width of all weak fields. -/
def row (W A B V r U Z : Nat) : Prop :=
  3*A + 6*r + 11*(A+B) + 8*V ≤ 22*W + 6*Z + 3*U

theorem normal (W A B V r U : Nat)
    (fit : A+B+V+r ≤ 2*W) (combined : 2*A+B ≤ 2*W+U) :
    row W A B V r U 0 := by unfold row; omega

theorem lowerRow (w A B V : Nat) (fit : A+B+V ≤ 2*w) :
    row w A B V 0 0 w := by unfold row; omega

theorem premium (w A B V own Z : Nat)
    (fit : A+B+V ≤ 2*w)
    (localCount : w ≤ own+Z)
    (distinct : A+B+own ≤ 2*w) :
    row w A B V 0 0 Z := by unfold row; omega

theorem short (w A B V : Nat) (fit : A+B+V ≤ w) :
    row w A B V w 0 0 := by unfold row; omega

theorem skipped (w A B V : Nat) (fit : A+B+V ≤ 3*w) :
    row (2*w) A B V 0 0 0 := by unfold row; omega

theorem split (w A B V : Nat) (width : 8 ≤ w)
    (fit : 2*(A+B+V) ≤ 5*w+1) :
    row (2*w) A B V w 0 0 := by unfold row; omega

theorem twice (w A B V : Nat) (fit : A+B+V ≤ 2*w) :
    row (2*w) A B V (2*w) 0 0 := by unfold row; omega

def price (Y T D X V U Z err : Nat) : Prop :=
  3*U + 6*Z ≤ 8*Y + 19*T + 8*D + 22*X + 8*V + err

/-- No visit to a designated child. -/
theorem none (Y T D X V U Z : Nat)
    (adj : U ≤ 2*Y+3*T) (slots : 6*Z ≤ 8*D+22*X) :
    price Y T D X V U Z 0 := by unfold price; omega

/-- Only heavy positions. B counts hit locations where the child
    is visited. Every other heavy slot at issue fits the allowance. -/
theorem heavy (D X V U Z B round : Nat) (no : U = 0)
    (hits : B ≤ V+round) (slots : 6*Z ≤ 6*D+22*X+6*B) :
    price 0 0 D X V U Z (6*round) := by unfold price; omega

/-- If only one unpaid destination is reached, either no triple
    claims a local slot, or all twice-paid triples use one mixed
    record of width w. -/
theorem one (k w loss Y T D X V U Z z : Nat)
    (inventory : 2*k ≤ Y+T+D+loss)
    (adj : U ≤ 2*Y+3*T) (taps : z ≤ Y)
    (mix : z = 0 ∨ Y ≤ w)
    (slots : 6*Z ≤ 6*z+12*D+22*X)
    (paid : 2*D ≤ V) (width : k ≤ w) :
    price Y T D X V U Z (10*loss+14*(w-k)) := by
  unfold price
  rcases mix with h|h <;> omega

/-- With two unpaid destinations and one visit to a child,
    all claimed single- and double-payment slots share one parent. -/
theorem two (k w loss A Y T D X V U Z : Nat)
    (inventory : 2*k ≤ A+Y+T+D+loss) (few : A ≤ w)
    (adj : U ≤ 3*T) (slots : 6*Z ≤ 6*w+6*D+22*X)
    (paid : D ≤ V) (width : k ≤ w) :
    price Y T D X V U Z (8*loss+14*(w-k)) := by
  unfold price
  omega

/-- When no triple claims the parent, the width condition on
    single-payment triples is unnecessary. -/
theorem twoUnused (Y T D X V U Z : Nat) (adj : U ≤ 2*Y+3*T)
    (slots : 6*Z ≤ 12*D+22*X) (paid : D ≤ V) :
    price Y T D X V U Z 0 := by unfold price; omega

/-- Sum after rounding, deleted positions and the difference
    between source and argument lengths are separated. -/
theorem finalBound (L N W A Y T D X V U Z rowErr gateErr loss : Nat)
    (source : L ≤ A+Y+T+D+loss)
    (printed : W+3*(A+Y+T)+4*D+X ≤ N)
    (rows : 3*A+11*(A+2*Y+3*T)+8*V ≤ 22*W+6*Z+3*U+rowErr)
    (gates : price Y T D X V U Z gateErr) :
    80*L ≤ 22*N + 80*loss + rowErr + gateErr := by
  unfold price at gates
  omega

#print axioms normal
#print axioms lowerRow
#print axioms premium
#print axioms short
#print axioms skipped
#print axioms split
#print axioms twice
#print axioms none
#print axioms heavy
#print axioms one
#print axioms two
#print axioms twoUnused
#print axioms finalBound
end Reused.Price
