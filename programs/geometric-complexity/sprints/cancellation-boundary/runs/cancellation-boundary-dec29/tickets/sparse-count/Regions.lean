import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseRegions

/-- Each binomial term in the vertex ceiling has top plus bottom at most
    the number of facets. The golden ratio gives this inductive bound. -/
theorem diagonal (rho : ℝ) (hr : 1 ≤ rho) (hsq : rho^2 = 1 + rho) (n j : ℕ) :
    (n.choose j : ℝ) ≤ rho^(n+j) := by
  have base (k : ℕ) : 1 ≤ rho^k := one_le_pow₀ hr
  induction n generalizing j with
  | zero =>
      cases j with
      | zero => simp
      | succ j =>
          have h := base (j+1)
          simp only [Nat.choose_zero_succ, Nat.cast_zero, zero_add]
          linarith
  | succ n ih =>
      cases j with
      | zero => simpa using base (n+1)
      | succ j =>
          rw [Nat.choose_succ_succ, Nat.cast_add]
          have h : rho^(n.succ+j.succ) = rho^(n+j) + rho^(n+j.succ) := by
            rw [show n.succ+j.succ = (n+j)+2 by omega, pow_add, hsq,
                show n+j.succ = (n+j)+1 by omega, pow_succ]
            ring
          exact (add_le_add (ih j) (ih j.succ)).trans_eq h.symm

/-- On a refined normal region, the original candidate is tight on the
    same basis. The objective is a nonnegative combination of those rows. -/
theorem originalValue {I : Type} [Fintype I] (w rhs candidate other : I → ℝ)
    (pos : ∀ i, 0 ≤ w i) (tight : ∀ i, candidate i = rhs i)
    (feasible : ∀ i, other i ≤ rhs i) :
    ∑ i, w i * other i ≤ ∑ i, w i * candidate i := by
  exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left
    ((feasible i).trans_eq (tight i).symm) (pos i)

/-- At an arbitrary nonpositive block of cross prices the excess over
    the empty payload replaces the zero excess at the ordered centers. -/
theorem gridPay (u bad gap p L extra bonus : ℤ)
    (hpp : 0 ≤ L*p) (hl : 0 ≤ L) (he : 0 ≤ extra) (hbad : bad ≤ gap)
    (coarse : bonus ≤ L*p*(u+bad)-L*p*u*(u-1)+L*(p-1))
    (exactCase : bad = gap → u = 1 → bonus ≤ L*p*(1+bad)+extra) :
    bonus - L*(p+1)*gap ≤ L*p+extra-L*gap := by
  by_cases eq : bad = gap ∧ u = 1
  · linarith only [exactCase eq.1 eq.2, congrArg (fun z => L*p*z) eq.1]
  have loss : 1 ≤ gap-bad+(u-1)^2 := by
    by_cases hu : u = 1
    · have : bad < gap := by omega
      linarith [sq_nonneg (u-1)]
    · have hu' : 1 ≤ (u-1)^2 := by
        rcases lt_or_gt_of_ne hu with h | h
        · have : u ≤ 0 := by omega
          nlinarith
        · have : 2 ≤ u := by omega
          nlinarith
      omega
  linarith only [coarse, mul_le_mul_of_nonneg_left loss hpp, hl, he]

#print axioms diagonal
#print axioms originalValue
#print axioms gridPay
end SparseRegions
