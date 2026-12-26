import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Data.Rat.Cast.CharZero
import Mathlib.Data.Rat.Cast.Order
open Polynomial

/-! Recover a nonconstant normalized polynomial from a mean and a group derivative.
The coefficients of Boolean diagonal means are integers, here embedded in ℚ. -/
namespace PinRecovery

noncomputable def residual (M G P : ℚ[X]) := M * derivative P - G * P

variable {M G P Q U V : ℚ[X]}

/-- A ballot contributes its derivative times the common outside multiplier. -/
theorem factor (hm : M = U + P * V) (hg : G = derivative P * V) :
    residual M G P = U * derivative P := by
  unfold residual
  rw [hm, hg]
  ring

/-- The first cancellation already determines the degree. -/
theorem top (hm : 0 < M.natDegree) (hg : G.natDegree < M.natDegree)
    (hp : 0 < P.natDegree)
    (drop : (residual M G P).natDegree < M.natDegree + (P.natDegree - 1)) :
    M.leadingCoeff * (P.natDegree : ℚ) = G.coeff (M.natDegree - 1) := by
  have hz := coeff_eq_zero_of_natDegree_lt drop
  unfold residual at hz
  rw [coeff_sub, coeff_mul_of_natDegree_le le_rfl (natDegree_derivative_le P),
    show M.natDegree + (P.natDegree - 1) = M.natDegree - 1 + P.natDegree by omega,
    coeff_mul_of_natDegree_le (show G.natDegree ≤ M.natDegree - 1 by omega) le_rfl,
    coeff_natDegree, coeff_derivative, ← Nat.cast_add_one,
    Nat.sub_add_cancel hp, coeff_natDegree, sub_eq_zero] at hz
  have ne : P.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr (ne_zero_of_natDegree_gt hp)
  apply mul_right_cancel₀ ne
  rw [← hz]
  ring

theorem sameDegree (hm : 0 < M.natDegree) (hg : G.natDegree < M.natDegree)
    (hp : 0 < P.natDegree) (hq : 0 < Q.natDegree)
    (p : (residual M G P).natDegree < M.natDegree + (P.natDegree - 1))
    (q : (residual M G Q).natDegree < M.natDegree + (Q.natDegree - 1)) :
    P.natDegree = Q.natDegree := by
  have ne : M.leadingCoeff ≠ 0 := leadingCoeff_ne_zero.mpr (ne_zero_of_natDegree_gt hm)
  have eq := mul_left_cancel₀ ne ((top hm hg hp p).trans (top hm hg hq q).symm)
  exact_mod_cast eq

/-- Among polynomials with a large enough cancellation there is only one
taking zero and one to themselves. -/
theorem recover (hm : 0 < M.natDegree) (hg : G.natDegree < M.natDegree)
    (p0 : P.eval 0 = 0) (p1 : P.eval 1 = 1) (q0 : Q.eval 0 = 0) (q1 : Q.eval 1 = 1)
    (p : (residual M G P).natDegree < M.natDegree)
    (q : (residual M G Q).natDegree < M.natDegree) : P = Q := by
  have nonconst (F : ℚ[X]) (f0 : F.eval 0 = 0) (f1 : F.eval 1 = 1) : 0 < F.natDegree := by
    by_contra! h
    obtain ⟨c, hc⟩ := natDegree_eq_zero.mp (Nat.eq_zero_of_le_zero h)
    rw [← hc, eval_C] at f0 f1
    exact zero_ne_one (f0.symm.trans f1)
  have hp := nonconst P p0 p1
  have hq := nonconst Q q0 q1
  have hd := sameDegree hm hg hp hq (by omega) (by omega)
  let a := P.leadingCoeff
  let b := Q.leadingCoeff
  let W := C b * P - C a * Q
  have small : W.natDegree < P.natDegree := by
    have le : W.natDegree ≤ P.natDegree :=
      (natDegree_sub_le _ _).trans (max_le (natDegree_C_mul_le _ _)
        ((natDegree_C_mul_le _ _).trans hd.ge))
    by_contra! h
    have eq := le.antisymm h
    have z : W.coeff P.natDegree = 0 := by
      unfold W
      rw [coeff_sub, coeff_C_mul, coeff_C_mul, coeff_natDegree, hd, coeff_natDegree]
      exact sub_eq_zero.mpr (mul_comm b a)
    rw [← eq, coeff_natDegree, leadingCoeff_eq_zero] at z
    rw [z, natDegree_zero] at h
    omega
  have w : (residual M G W).natDegree < M.natDegree := by
    have lin : residual M G W = C b * residual M G P - C a * residual M G Q := by
      unfold residual W
      rw [derivative_sub, derivative_C_mul, derivative_C_mul]
      ring
    rw [lin]
    exact lt_of_le_of_lt (natDegree_sub_le _ _) (max_lt
      ((natDegree_C_mul_le _ _).trans_lt p) ((natDegree_C_mul_le _ _).trans_lt q))
  have cw : W.natDegree = 0 := by
    by_contra nz
    have eq := sameDegree hm hg hp (Nat.pos_of_ne_zero nz) (by omega) (by omega)
    omega
  obtain ⟨c, hc⟩ := natDegree_eq_zero.mp cw
  have cz := congrArg (eval (0 : ℚ)) hc
  simp only [W, eval_C, eval_sub, eval_mul, p0, q0, mul_zero, sub_zero] at cz
  have ba := congrArg (eval (1 : ℚ)) hc
  simp only [W, eval_C, eval_sub, eval_mul, p1, q1, mul_one, cz] at ba
  have eq := sub_eq_zero.mp ba.symm
  unfold W at hc
  rw [cz, map_zero, eq] at hc
  have ne : C a ≠ 0 := C_ne_zero.mpr (leadingCoeff_ne_zero.mpr (ne_zero_of_natDegree_gt hp))
  exact mul_left_cancel₀ ne (sub_eq_zero.mp hc.symm)

/-- Any other context with the same observables and an upper bound on
the degree left when the ballot is zero must contain the same ballot mean. -/
theorem moduleRecovery (hm : 0 < M.natDegree) (hg : G.natDegree < M.natDegree)
    (hp : 0 < P.natDegree) (hq : 0 < Q.natDegree)
    (p0 : P.eval 0 = 0) (p1 : P.eval 1 = 1) (q0 : Q.eval 0 = 0) (q1 : Q.eval 1 = 1)
    (p : (residual M G P).natDegree < M.natDegree)
    (mq : M = U + Q * V) (gq : G = derivative Q * V)
    (bound : U.natDegree + P.natDegree ≤ M.natDegree) : P = Q := by
  have d : (residual M G Q).natDegree ≤ U.natDegree + (Q.natDegree - 1) := by
    rw [factor mq gq]
    exact natDegree_mul_le.trans (Nat.add_le_add_left (natDegree_derivative_le Q) _)
  have eq := sameDegree hm hg hp hq (by omega) (by omega)
  exact recover hm hg p0 p1 q0 q1 p (by omega)

#print axioms factor
#print axioms top
#print axioms recover
#print axioms moduleRecovery
end PinRecovery
