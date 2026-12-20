import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace ReverseTransfer

/-- One discarded matrix, tested on the true leading suffix space
and its complement. -/
theorem discard (mass head other err tail cap : ℝ) (split : mass = head+other^2)
    (hh : head ≤ cap) (lo : 0 ≤ other) (hi : other ≤ err+tail) :
    mass ≤ cap + 2*err^2 + 2*tail^2 := by
  nlinarith [sq_nonneg (err-tail)]

/-- The same threshold suffices after approximating the Gram matrix. -/
theorem budget (n D R eta eps : ℝ) (hr : 0 < R)
    (width : 16*n*D ≤ R*eps^2) (prec : 32*n*D*eta ≤ eps^2) :
    n*D*(1/R+2*eta) ≤ eps^2/8 := by
  have h : n*D/R ≤ eps^2/16 := by
    rw [div_le_iff₀ hr]
    linarith
  rw [mul_add, ← div_eq_mul_one_div]
  linarith

#print axioms discard
#print axioms budget
end ReverseTransfer
