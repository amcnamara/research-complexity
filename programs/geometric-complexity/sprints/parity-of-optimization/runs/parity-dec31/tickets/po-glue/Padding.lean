import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GridPadding

/-- Strict margin for the homogeneous comparison. The threshold test is
    "strictly positive" on integral samples, even at an exact zero. -/
theorem strict (t m z : ℤ) (ht : 0 < t) (hm : t ≤ m) :
    (z ≤ 0 → 4*m*z - t < 0) ∧ (0 < z → t < 4*m*z - t) := by
  constructor
  · intro hn
    nlinarith [mul_nonpos_of_nonneg_of_nonpos (by omega : 0 ≤ m) hn]
  · intro hp
    nlinarith [mul_le_mul_of_nonneg_left (show 1 ≤ z by omega) (by omega : 0 ≤ m)]

/-- Strictly saturated selections pass the variable itself or zero. -/
theorem select (v t k : ℤ) (lt : -k*t < v) (gt : v < k*t) :
    min (k*t) (max (-(k*t)) v) = v ∧ min (k*0) (max (-(k*0)) v) = 0 := by
  rw [max_eq_right (show -(k*t) ≤ v by linarith), min_eq_right gt.le]
  simp

/-- An outer product and every variation of either factor are orthogonal
    to its nonzero cofactor normal in the two by two case. -/
theorem tangent (a b c d e f g h : ℤ) :
    b*d*(a*c + e*c + a*g) - b*c*(a*d + e*d + a*h)
      - a*d*(b*c + f*c + b*g) + a*c*(b*d + f*d + b*h) = 0 := by
  ring

/-- If the opposite block spans all columns then orthogonality against
    that block forces the actual dependence. Stated using bilinear forms. -/
theorem detect {T I : Type*} [Fintype T] [Fintype I]
    (cols : I → T → ℤ) (v : T → ℤ)
    (test : ∀ i, ∑ j, v j * cols i j = 0)
    (span : ∃ (c : I → ℤ) (m : ℤ), m ≠ 0 ∧ ∀ j, m * v j = ∑ i, c i * cols i j) :
    ∀ j, v j = 0 := by
  obtain ⟨c, m, hm, rep⟩ := span
  have hs : m * (∑ j, v j * v j) = 0 := by
    calc
      _ = ∑ j, ∑ i, c i * (v j * cols i j) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun j _ => ?_)
        rw [show m * (v j * v j) = v j * (m * v j) by ring, rep j, Finset.mul_sum]
        exact Finset.sum_congr rfl (fun i _ => by ring)
      _ = 0 := by
        rw [Finset.sum_comm]
        simp_rw [← Finset.mul_sum, test]
        simp
  have hz := (mul_eq_zero.mp hs).resolve_left hm
  intro j
  have le : v j * v j ≤ ∑ k, v k * v k :=
    Finset.single_le_sum (f := fun k => v k * v k)
      (fun k _ => mul_self_nonneg (v k)) (Finset.mem_univ j)
  nlinarith

#print axioms strict
#print axioms select
#print axioms tangent
#print axioms detect
end GridPadding
