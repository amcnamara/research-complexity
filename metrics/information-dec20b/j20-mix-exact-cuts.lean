import Mathlib.RingTheory.RootsOfUnity.PrimitiveRoots
import Mathlib.Algebra.GeomSum
import Mathlib.Tactic.Ring

namespace ExactCuts
open Finset

variable {F : Type*} [Field F] {q : ℕ} {z : F}

/-- Equality of the shifted frequency indices is the only surviving term. -/
theorem mode (h : IsPrimitiveRoot z q) {i j : ℕ} (hi : i < q) (hj : j < q) :
    ∑ t ∈ range q, (z^i / z^j)^t = if i = j then (q : F) else 0 := by
  have hz := (h.isUnit (Nat.zero_le i |>.trans_lt hi)).ne_zero
  split
  · next he =>
      subst j
      simp [div_self (pow_ne_zero i hz)]
  · next he =>
      have hne : z^i / z^j ≠ 1 := by
        intro e
        exact he (h.pow_inj hi hj ((div_eq_one_iff_eq (pow_ne_zero j hz)).mp e))
      apply (mul_eq_zero.mp _).resolve_right (sub_ne_zero.mpr hne)
      rw [geom_sum_mul, div_pow, pow_right_comm z i q, pow_right_comm z j q,
          h.pow_eq_one, one_pow, one_pow, div_one, sub_self]

/-- After shifting both frequency lists by the same index, the two
    shift factors cancel. This sum needs no approximation or positivity. -/
theorem convolve (h : IsPrimitiveRoot z q) (I : Finset ℕ)
    (hi : ∀ i ∈ I, i < q) (a b : ℕ → F) :
    (∑ t ∈ range q, (∑ i ∈ I, a i * (z^i)^t) *
        (∑ j ∈ I, b j / (z^j)^t)) = (q:F) * ∑ i ∈ I, a i * b i := by
  simp only [sum_mul_sum]
  rw [sum_comm, mul_sum]
  apply sum_congr rfl
  intro i hi'
  rw [sum_comm]
  calc
    _ = ∑ j ∈ I, a i * b j * (if i=j then (q : F) else 0) := by
        apply sum_congr rfl
        intro j hj
        rw [← mode h (hi i hi') (hi j hj), mul_sum]
        apply sum_congr rfl
        intro t _
        rw [div_pow, div_eq_mul_inv, div_eq_mul_inv]
        ring
    _ = _ := by
      simp [mul_ite, hi', mul_comm]

#print axioms mode
#print axioms convolve
end ExactCuts
