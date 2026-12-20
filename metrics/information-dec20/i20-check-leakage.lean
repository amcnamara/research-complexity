import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace LeakageCheck

/-- The coordinatewise bound used after the weighted local coloring. -/
theorem schur (a b x y : ℝ) (ha : 0 < a) (hb : 0 < b) :
    2*x*y ≤ (b/a)*x^2+(a/b)*y^2 := by
  field_simp
  rw [le_div_iff₀ (mul_pos ha hb)]
  nlinarith only [sq_nonneg (b*x-a*y)]

/-- A selected field is positive, and its mean square costs at most
    four times its alphabet size, uniformly in the evaluated word. -/
theorem smooth {ι : Type} [Fintype ι] (p c : ι → ℝ) (k : ℝ)
    (pos : ∀ i, 0 < p i) (mass : ∑ i, p i = 1)
    (small : ∀ i, |c i| ≤ 2/3) (size : 0 < k) :
    (∀ i, 0 < k * (1+c i) * p i) ∧
    (∑ i, (k * (1+c i) * p i)^2) ≤ 4*k^2 := by
  have upper : ∀ i, p i ≤ 1 := by
    intro i
    exact (Finset.single_le_sum (f := p) (fun j _ => (pos j).le)
      (Finset.mem_univ i)).trans mass.le
  have lo : ∀ i, 0 < 1 + c i := by
    intro i
    linarith [(abs_le.mp (small i)).1]
  refine ⟨fun i => mul_pos (mul_pos size (lo i)) (pos i), ?_⟩
  calc
    _ ≤ ∑ i, 4*k^2*p i := by
      refine Finset.sum_le_sum fun i _ => ?_
      have one : (1+c i)^2 ≤ 4 := by
        nlinarith only [(abs_le.mp (small i)).2, lo i]
      have two : p i^2 ≤ p i := by nlinarith [upper i, pos i]
      rw [mul_pow, mul_pow, mul_comm 4]
      exact mul_le_mul (mul_le_mul_of_nonneg_left one (sq_nonneg k))
        two (sq_nonneg _) (mul_nonneg (sq_nonneg _) (by norm_num))
    _ = _ := by rw [← Finset.mul_sum, mass, mul_one]

#print axioms schur
#print axioms smooth
end LeakageCheck
