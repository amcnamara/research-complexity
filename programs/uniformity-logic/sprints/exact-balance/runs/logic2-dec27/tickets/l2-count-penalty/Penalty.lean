import Std

/- Accounting for the one-isolate cell parse. The inverse hypotheses and
   graph-to-cell statements are supplied by the accompanying proof. -/
namespace Penalty

theorem defects (j a r d t loss : Nat) (pos : 0 < loss) (isolates : 1 ≤ j)
    (missed : t ≤ d)
    (votes : a + r + j + 2*d = 2*loss + (if j = 1 then 2 else 0)) :
    t ≤ loss ∧ a + t ≤ 3*loss ∧ r ≤ 3*loss ∧
      6 + t + (a+t) + (4*t+3*r) ≤ 23*loss := by
  split at votes <;> omega

theorem unit (j a r : Nat) (isolates : 1 ≤ j) (corner : 1 ≤ a)
    (uncovered : r ≠ 1)
    (votes : a + r + j = 2 + (if j = 1 then 2 else 0)) :
    j = 1 ∧ ((a = 1 ∧ r = 2) ∨ (a = 3 ∧ r = 0)) := by
  split at votes <;> omega

variable {α : Type}

def conj (h v w : α → α) (y : α) := v (h (w y))

theorem mismatch (h v w : α → α) (undo : ∀ x, w (v x) = x) (x : α) :
    conj h v w (v x) ≠ h (v x) ↔ v (h x) ≠ h (v x) := by
  simp [conj, undo]

/-- In a fibre of the conjugation map, the relative map commutes with h. -/
theorem fibre (h v w u z : α → α)
    (left : ∀ x, w (v x) = x) (right : ∀ x, v (w x) = x)
    (other : ∀ x, z (u x) = x) (back : ∀ x, u (z x) = x) :
    conj h v w = conj h u z ↔ ∀ x, h (w (u x)) = w (u (h x)) := by
  constructor
  · intro e x
    have f := congrArg w (congrFun e (u x))
    simpa only [conj, other, left] using f
  · intro e
    funext y
    have f := congrArg v (e (z y))
    simpa only [conj, back, right] using f

/-- A report in eighths with absolute error 1/8 on the scalar
    recovers the integer part supplied by balance. Scale all bounds by D. -/
theorem report (a b err D : Nat) (pos : 0 < D)
    (tail : err ≤ D)
    (low : 8*b*D + err ≤ a*D + D) (high : a*D ≤ 8*b*D + err + D) :
    (a+4)/8 = b := by
  have lo : 8*b ≤ a+1 := Nat.le_of_mul_le_mul_right
    (by rw [Nat.add_mul, Nat.one_mul]; omega : 8*b*D ≤ (a+1)*D) pos
  have hi : a ≤ 8*b+2 := Nat.le_of_mul_le_mul_right
    (by rw [Nat.add_mul, Nat.two_mul]; omega : a*D ≤ (8*b+2)*D) pos
  omega

#print axioms defects
#print axioms unit
#print axioms mismatch
#print axioms fibre
#print axioms report
end Penalty
