import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! The pair identities apply to each coordinate of an array separately.
The walk proof also applies to the two signs used by the payment. -/
namespace ReflectCycle

theorem pinned (c p i j pi pj ij : ℝ) :
    (c+p+i+j+pi+pj+ij) - (c+p+i+pi) - (c+p+j+pj) + (c+p) = ij := by
  ring

noncomputable def potential (c l a b : ℝ) : ℝ := c + 2*l + 2*a + 4*b

theorem incident (c i a ia : ℝ) :
    (c+i+a+ia) + ia = (potential c i a ia + c)/2 := by
  unfold potential
  ring

theorem separate (c i j a ia ja ij : ℝ) :
    2*(c+i+j+a+ij+ia+ja) - (c+i+j+ij) - ij =
      (potential c i a ia + potential c j a ja)/2 := by
  unfold potential
  ring

/-- Twice the alternating edge sum on a walk, including the terminal vertex. -/
theorem walk (f : ℕ → ℝ) (m : ℕ) :
    2 * (∑ i ∈ Finset.range m, (-1:ℝ)^i * ((f i + f (i+1))/2)) =
      f 0 - (-1:ℝ)^m * f m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ]
    ring

theorem odd (f : ℕ → ℝ) (n : ℕ) (h : f (2*n+1) = f 0) :
    (∑ i ∈ Finset.range (2*n+1), (-1:ℝ)^i * ((f i + f (i+1))/2)) = f 0 := by
  have hw := walk f (2*n+1)
  rw [h, pow_add, pow_mul, show (-1:ℝ)^2 = 1 by ring, one_pow, pow_one] at hw
  apply mul_left_cancel₀ (show (2:ℝ) ≠ 0 by norm_num)
  rw [hw]
  ring

/-- Pair of rank-one terms on one mismatch rectangle, at any admissible scale. -/
theorem split (a b u v e : ℝ) :
    (a+u)*(b-e*v)/2 + (a-u)*(b+e*v)/2 = a*b-e*u*v := by
  ring

#print axioms pinned
#print axioms incident
#print axioms separate
#print axioms odd
#print axioms split
end ReflectCycle
