import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/- Separation of two literal-prefix patterns, allowing arbitrary incoming
   count differences. Pair opposite gap parities within each block. -/
namespace RepeatOrders
open Finset

theorem separated (a z x y : ℤ) (ha : 0 ≤ a) (odd : x % 2 ≠ y % 2) :
    a ≤ |z + a*x| + |z + a*y| := by
  have neq : x ≠ y := by intro e; exact odd (congrArg (· % 2) e)
  have g : a ≤ |a*(x-y)| := by
    rcases lt_or_gt_of_ne neq with lo|hi
    · have t := mul_le_mul_of_nonneg_left (show x-y ≤ -1 by omega) ha
      rw [mul_neg_one] at t
      exact le_trans (show a ≤ -(a*(x-y)) by omega) (neg_le_abs _)
    · have t := mul_le_mul_of_nonneg_left (show 1 ≤ x-y by omega) ha
      rw [mul_one] at t
      exact le_trans t (le_abs_self _)
  rw [mul_sub, show a*x-a*y = z+a*x - (z+a*y) by omega] at g
  exact g.trans (abs_sub _ _)

theorem block {ι : Type} [DecidableEq ι]
    (S P : Finset ι) (f : ι → ι) (v : ι → ℤ)
    (sub : P ⊆ S) (other : ∀ i ∈ P, f i ∈ S ∧ f i ∉ P)
    (inj : Set.InjOn f P) (opposite : ∀ i ∈ P, v i % 2 ≠ v (f i) % 2)
    (a z : ℤ) (ha : 0 ≤ a) :
    (P.card : ℤ) * a ≤ ∑ i ∈ S, |z+a*v i| := by
  have im : P.image f ⊆ S \ P := by
    intro j hj
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
    exact mem_sdiff.mpr (other i hi)
  have h : (∑ i ∈ P.image f, |z+a*v i|) ≤ ∑ i ∈ S \ P, |z+a*v i| :=
    sum_le_sum_of_subset_of_nonneg im (fun _ _ _ => abs_nonneg _)
  rw [sum_image inj] at h
  calc
    _ = ∑ _i ∈ P, a := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ P, (|z+a*v i| + |z+a*v (f i)|) :=
      sum_le_sum fun i hi => separated a z _ _ ha (opposite i hi)
    _ ≤ _ := by
      rw [sum_add_distrib, add_comm]
      exact le_trans (add_le_add_right h _) (le_of_eq (sum_sdiff sub))

-- With signs +/-1 the set of differing coordinates determines parity.
theorem signs (xs : List ℤ) (unit : ∀ x ∈ xs, x = 1 ∨ x = -1) :
    xs.sum % 2 = (xs.length : ℤ) % 2 := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := unit x (by simp)
    have hs := ih (fun a ha => unit a (by simp [ha]))
    simp only [List.sum_cons, List.length_cons, Nat.cast_add, Nat.cast_one]
    omega

#print axioms separated
#print axioms block
#print axioms signs
end RepeatOrders
