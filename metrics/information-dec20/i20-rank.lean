import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace IntervalRank

def choi (x y z u v w : ℝ) : ℝ :=
  (x^2 + z^2)*u^2 + (y^2 + x^2)*v^2 + (z^2 + y^2)*w^2 -
    2*(x*y*u*v + y*z*v*w + z*x*w*u)

abbrev Coeff := Fin 3 → Fin 3 → ℝ

def bil (c : Coeff) (x y z u v w : ℝ) : ℝ :=
  x*(c 0 0*u + c 0 1*v + c 0 2*w) +
  y*(c 1 0*u + c 1 1*v + c 1 2*w) +
  z*(c 2 0*u + c 2 1*v + c 2 2*w)

/-- Four sign tests and a missing reverse monomial force every summand
to vanish on a point of positive weight. -/
theorem no_bilinear_sos {ι : Type} [Fintype ι] (c : ι → Coeff)
    (h : ∀ x y z u v w, (∑ i, (bil (c i) x y z u v w)^2) = choi x y z u v w) :
    False := by
  have van (x y z u v w : ℝ) (hz : choi x y z u v w = 0) (i : ι) :
      bil (c i) x y z u v w = 0 := by
    have he := (Finset.sum_eq_zero_iff_of_nonneg
      (fun j (_ : j ∈ (Finset.univ : Finset ι)) => sq_nonneg (bil (c j) x y z u v w))).mp
        ((h x y z u v w).trans hz) i (Finset.mem_univ i)
    exact sq_eq_zero_iff.mp he
  have kill (i : ι) : bil (c i) 1 0 0 0 1 0 = 0 := by
    have a := van 1 1 1 1 1 1 (by norm_num [choi]) i
    have b := van (-1) (-1) 1 (-1) (-1) 1 (by norm_num [choi]) i
    have d := van 1 (-1) 1 1 (-1) 1 (by norm_num [choi]) i
    have e := van (-1) 1 1 (-1) 1 1 (by norm_num [choi]) i
    have f := van 0 1 0 1 0 0 (by norm_num [choi]) i
    unfold bil at a b d e f ⊢
    linarith only [a, b, d, e, f]
  have bad := h 1 0 0 0 1 0
  simp only [kill, zero_pow (by decide : 2 ≠ 0), Finset.sum_const_zero] at bad
  norm_num [choi] at bad

#print axioms no_bilinear_sos
end IntervalRank
