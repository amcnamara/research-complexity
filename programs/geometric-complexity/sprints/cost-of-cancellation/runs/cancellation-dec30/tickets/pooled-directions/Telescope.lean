import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The cancellation in (29) and the real charge after release in (27). -/

namespace Pooled

def alternating : List Bool → ℤ
  | [] => 0
  | false :: t => alternating t
  | true :: t => 1 - alternating t

def parity : List Bool → Bool
  | [] => false
  | b :: t => xor b (parity t)

theorem alternating_eq (l : List Bool) :
    alternating l = if parity l then 1 else 0 := by
  induction l with
  | nil => rfl
  | cons b l ih =>
    cases b <;> simp [alternating, parity, ih, Bool.xor]
    cases parity l <;> decide

theorem parity_append (l t : List Bool) :
    parity (l ++ t) = xor (parity l) (parity t) := by
  induction l with
  | nil => simp [parity]
  | cons b l ih =>
    simp only [List.cons_append, parity, ih]
    cases b <;> cases parity l <;> cases parity t <;> decide

theorem parity_reverse (l : List Bool) : parity l.reverse = parity l := by
  induction l with
  | nil => rfl
  | cons b l ih =>
    rw [List.reverse_cons, parity_append, ih]
    cases b <;> simp only [parity] <;> cases parity l <;> decide

theorem opposite_orders (l : List Bool) (scale : ℝ) :
    ((alternating l : ℝ) - alternating l.reverse) * scale = 0 := by
  rw [alternating_eq, alternating_eq, parity_reverse, sub_self, zero_mul]

def pref (b : Bool) : ℤ := if b then -1 else 1

theorem single_cell (l t : List Bool) (b : Bool) :
    ((if b then pref (parity l) - pref (parity t) else 0) ≠ 0) ↔
      (b = true ∧ parity (l ++ b :: t) = false) := by
  rw [parity_append]
  simp only [parity]
  cases b <;> cases parity l <;> cases parity t <;> decide

/-- Algebra after taking expectations. R is expected joint rank, E is the
    exceptional dimension allowance, U the sum of single charges and W the
    sum of ordered partner charges. -/
theorem release_charge (m N k a r R E p U W : ℝ) (hm : 0 < m) (hp : 0 < p)
    (size : k = p*m)
    (loss : m*(k*m-3*a) ≤ k*(E+R)+p*r)
    (cover : R ≤ p*U+p^2*W)
    (square : N = m*m) :
    N-3*a/p ≤ r/m+E+p*U+p^2*W := by
  subst k
  subst N
  have hx : 0 < p*m := mul_pos hp hm
  have etc : (m*m-3*a/p) * (p*m) ≤ (r/m+E+R)*(p*m) := by
    calc
      _ = m*(p*m*m-3*a) := by field_simp; ring
      _ ≤ p*m*(E+R)+p*r := loss
      _ = _ := by field_simp; ring
  have h := le_of_mul_le_mul_right etc hx
  linarith

#print axioms opposite_orders
#print axioms single_cell
#print axioms release_charge

end Pooled
