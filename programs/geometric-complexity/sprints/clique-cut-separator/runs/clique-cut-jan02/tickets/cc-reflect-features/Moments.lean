import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedMoments
open Finset
variable {X Y I D : Type*}

theorem expand (s : Finset X) (v : Finset I) (f : X → I → ℝ) (a : I → ℝ) :
    (∑ x ∈ s, (∑ i ∈ v, a i * f x i)^2) =
    ∑ i ∈ v, ∑ j ∈ v, a i * a j * ∑ x ∈ s, f x i * f x j := by
  simp_rw [sq, sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_congr rfl fun x _ => by ring

/-- The two uniform lists have equal cardinalities. Each linear
combination has equal squared mass on them. -/
theorem transport (s : Finset X) (t : Finset Y) (v : Finset I)
    (f : X → I → ℝ) (g : Y → I → ℝ) (a : I → ℝ)
    (mom : ∀ i ∈ v, ∀ j ∈ v,
      ∑ x ∈ s, f x i * f x j = ∑ y ∈ t, g y i * g y j) :
    (∑ x ∈ s, (∑ i ∈ v, a i * f x i)^2) =
    (∑ y ∈ t, (∑ i ∈ v, a i * g y i)^2) := by
  rw [expand, expand]
  refine sum_congr rfl fun i hi => sum_congr rfl fun j hj => ?_
  rw [mom i hi j hj]

theorem vanishing (t : Finset Y) (g : Y → ℝ) (y : Y) (hy : y ∈ t)
    (h : ∑ w ∈ t, (g w)^2 = 0) : g y = 0 := by
  have a : (g y)^2 ≤ ∑ w ∈ t, (g w)^2 :=
    single_le_sum (f := fun w => (g w)^2) (fun w _ => sq_nonneg _) hy
  rw [h] at a
  exact sq_eq_zero_iff.mp (le_antisymm a (sq_nonneg _))

/-- The projection is taken first on required words. On forbidden
words the transferred readings recover each tested self value.
No common column coefficients or positive semidefiniteness assumed. -/
theorem noReserve (s : Finset X) (t : Finset Y) (d : Finset D)
    (u : X → D → ℝ) (v w : Y → D → ℝ)
    (ne : s.Nonempty) (card : s.card = t.card)
    (mx : ∀ i ∈ d, ∑ x ∈ s, (u x i)^2 = ∑ y ∈ t, (v y i)^2)
    (hs : ∀ x ∈ s, ∑ i ∈ d, (u x i)^2 < 1)
    (ht : ∀ y ∈ t, ∑ i ∈ d, (w y i)^2 ≤ 1)
    (test : ∀ y ∈ t, 1 ≤ ∑ i ∈ d, v y i * w y i) : False := by
  have high : ∀ y ∈ t, 1 ≤ ∑ i ∈ d, (v y i)^2 := by
    intro y hy
    have h := sum_nonneg (s := d) (f := fun i => (v y i)^2 + (w y i)^2 -
      2*(v y i * w y i)) (fun i _ => by dsimp only; linarith only [sq_nonneg (v y i-w y i)])
    rw [sum_sub_distrib, sum_add_distrib, ← mul_sum] at h
    linarith [ht y hy, test y hy]
  have small := sum_lt_sum_of_nonempty ne hs
  have large := sum_le_sum high
  rw [sum_comm, sum_congr rfl mx, sum_const, card] at small
  rw [sum_comm (f := fun y i => (v y i)^2), sum_const] at large
  exact (not_le.mpr small) large

#print axioms transport
#print axioms vanishing
#print axioms noReserve
end SharedMoments
