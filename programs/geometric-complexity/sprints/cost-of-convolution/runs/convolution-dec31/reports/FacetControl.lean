import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/- The mixed and negative tests use the same counting principle.
An arbitrary key may be used on many tuples, with correlated coordinates.
The geometric bounds on each projected family are hypotheses. -/
namespace FacetControl
open Finset

theorem small_product {U V : Type} [Fintype U]
    (S : Finset (U → V)) (A : U → Finset V)
    (contained : ∀ x ∈ S, ∀ i, x i ∈ A i) (q r : ℕ)
    (one : ∀ i, (A i).card * r ≤ q) :
    S.card * r ^ Fintype.card U ≤ q ^ Fintype.card U := by
  classical
  let pair : S → (∀ i, ↥(A i)) :=
    fun x i => ⟨x.val i, contained _ x.property i⟩
  have hi : Function.Injective pair := by
    intro x y eq
    apply Subtype.ext
    funext i
    exact congrArg Subtype.val (congrFun eq i)
  have b := Fintype.card_le_of_injective pair hi
  rw [Fintype.card_coe, Fintype.card_pi] at b
  simp only [Fintype.card_coe] at b
  calc
    S.card * r ^ Fintype.card U ≤ (∏ i, (A i).card) * ∏ _i : U, r := by
      simpa using Nat.mul_le_mul_right (r ^ Fintype.card U) b
    _ = ∏ i, (A i).card * r := by rw [prod_mul_distrib]
    _ ≤ ∏ _i : U, q := prod_le_prod' (fun i _ => one i)
    _ = _ := by simp

theorem paid_union {U V K : Type} [Fintype U] [DecidableEq (U → V)]
    (keys : Finset K) (S : K → Finset (U → V)) (A : K → U → Finset V)
    (covers : ∀ k ∈ keys, ∀ x ∈ S k, ∀ i, x i ∈ A k i) (q r : ℕ)
    (one : ∀ k ∈ keys, ∀ i, (A k i).card * r ≤ q) :
    (keys.biUnion S).card * r ^ Fintype.card U ≤
      keys.card * q ^ Fintype.card U := by
  calc
    _ ≤ (∑ k ∈ keys, (S k).card) * r ^ Fintype.card U :=
      Nat.mul_le_mul_right _ card_biUnion_le
    _ = ∑ k ∈ keys, (S k).card * r ^ Fintype.card U := by rw [sum_mul]
    _ ≤ ∑ _k ∈ keys, q ^ Fintype.card U :=
      sum_le_sum fun k hk => small_product (S k) (A k) (covers k hk) q r (one k hk)
    _ = _ := by simp

/-- A finite resource estimate for a common Minkowski summand. Here
    u is the total negative count, p the sum of the positive counts.
    The two extra constraints per disjunct budget mixing and padding. -/
theorem hull_ledger {m u p positive : ℕ}
    (bound : positive + u ≤ p + m * u + m * 2) :
    positive + u ≤ (m+1)*(p+u+2) := by
  apply bound.trans
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add]
  omega

#print axioms small_product
#print axioms paid_union
#print axioms hull_ledger
end FacetControl
