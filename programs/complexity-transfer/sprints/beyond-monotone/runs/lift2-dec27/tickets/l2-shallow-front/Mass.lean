import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators

namespace ShallowFront
open Finset

/- For theta = 1/(2*b) in (7), multiply each group's weight by
   (2*b)^N to eliminate denominators. The two inputs count newly
   fixed ones and zeros in that group. -/
def wt (b o z : ℕ) := b ^ (o+z) * 4 ^ min o z

theorem scale (b o z : ℕ) :
    wt b o z * 2 ^ (max o z - min o z) = (2*b) ^ (o+z) := by
  unfold wt
  rw [show (4 : ℕ) = 2^2 by decide, ← pow_mul, Nat.mul_assoc, ← pow_add,
      show 2 * min o z + (max o z - min o z) = o + z by omega, mul_pow, Nat.mul_comm]

theorem fixMore (b o z i j : ℕ) :
    wt b o z * b ^ (i+j) ≤ wt b (o+i) (z+j) := by
  unfold wt
  rw [Nat.mul_right_comm, ← pow_add,
    show o + z + (i+j) = o + i + (z+j) by omega]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))

variable {G : Type*} [Fintype G]
def mass (b : ℕ) (o z : G → ℕ) := ∏ g, wt b (o g) (z g)

theorem extend (b : ℕ) (o z i j : G → ℕ) :
    mass b o z * b ^ (∑ g, (i g+j g)) ≤ mass b (o+i) (z+j) := by
  unfold mass
  rw [← prod_pow_eq_pow_sum, ← prod_mul_distrib]
  exact Finset.prod_le_prod (fun _ _ => Nat.zero_le _) fun g _ =>
    fixMore b (o g) (z g) (i g) (j g)

/-- Fixed record length in the decoding argument. The hypotheses isolate
    the combinatorial decoder and the per-group changes of its image. -/
theorem encoded {Ω R : Type*} [Fintype Ω] [Fintype R]
    (b r : ℕ) (bad : Finset Ω) (o z : Ω → G → ℕ)
    (f : Ω → Ω × R) (decode : Set.InjOn f bad)
    (changes : ∀ x ∈ bad, ∃ i j : G → ℕ, o (f x).1 = o x + i ∧
        z (f x).1 = z x + j ∧ ∑ g, (i g + j g) = r) :
    (∑ x ∈ bad, mass b (o x) (z x)) * b ^ r ≤
      (∑ x, mass b (o x) (z x)) * Fintype.card R := by
  classical
  let m := fun y : Ω × R => mass b (o y.1) (z y.1)
  rw [sum_mul]
  calc
    _ ≤ ∑ x ∈ bad, m (f x) := by
      apply sum_le_sum
      intro x hx
      obtain ⟨i, j, hi, hj, hr⟩ := changes x hx
      unfold m
      rw [hi, hj, ← hr]
      exact extend b _ _ i j
    _ = ∑ y ∈ bad.image f, m y := (sum_image decode).symm
    _ ≤ ∑ y, m y := sum_le_sum_of_subset_of_nonneg (subset_univ _) (by intros; omega)
    _ = _ := by
      rw [Fintype.sum_prod_type]
      simp [m, ← mul_sum, Nat.mul_comm]

#print axioms scale
#print axioms fixMore
#print axioms extend
#print axioms encoded

end ShallowFront
