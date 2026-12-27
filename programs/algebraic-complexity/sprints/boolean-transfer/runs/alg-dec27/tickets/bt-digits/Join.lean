import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Basic

/- The one-coordinate carry, and the two finite contractions used in radix.md. -/
namespace RadixJoin
open Finset

theorem forced {a b r q : ℕ} (ha : a < q) (hb : b < q)
    (hs : (a + b) % q = r) :
    a + b = r + q * (if a > r then 1 else 0) ∧
    b = (if a > r then q + r - a else r - a) := by
  have hmod : (a + b) % q = if a + b < q then a + b else a + b - q := by
    split
    · exact Nat.mod_eq_of_lt (by omega)
    · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
  rw [hmod] at hs
  split at hs
  · simp only [if_neg (show ¬ a > r by omega), mul_zero]
    omega
  · simp only [if_pos (show a > r by omega), mul_one]
    omega

variable {I R U V : Type} [Fintype I] [Fintype U] [Fintype V] [CommSemiring R]

/-- Assemble a selected output row by products of actual child basis rows.
The index i ranges over the first residues. The second lookup already
includes the forced permutation, and w carries the overflow monomial. -/
theorem join (w : I → R) (a : I → U → R) (b : I → V → R)
    (x : U → R) (y : V → R) :
    (∑ i, w i * (∑ j, a i j * x j) * (∑ k, b i k * y k)) =
      ∑ j, ∑ k, (∑ i, w i * a i j * b i k) * x j * y k := by
  calc
    _ = ∑ i, ∑ j, ∑ k, w i * a i j * b i k * x j * y k := by
      apply sum_congr rfl
      intro i _
      rw [mul_sum _ _ (w i), sum_mul]
      apply sum_congr rfl
      intro j _
      rw [mul_sum]
      apply sum_congr rfl
      intro k _
      ac_rfl
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      rw [sum_comm]
      simp only [sum_mul]

/-- The independent local summations in a carry computation,
after fixing the intermediate indices of the matrix chains. -/
theorem local_contract [DecidableEq I] {A : I → Type} [∀ i, Fintype (A i)]
    (u v w : ∀ i, A i → R) :
    (∑ a : ∀ i, A i,
      (∏ i, u i (a i)) * (∏ i, v i (a i)) * (∏ i, w i (a i))) =
    ∏ i, ∑ b, u i b * v i b * w i b := by
  classical
  simp only [Fintype.prod_sum, prod_mul_distrib]

#print axioms RadixJoin.forced
#print axioms RadixJoin.join
#print axioms RadixJoin.local_contract
end RadixJoin
