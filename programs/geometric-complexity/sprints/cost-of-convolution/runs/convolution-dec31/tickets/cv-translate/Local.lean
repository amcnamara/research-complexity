import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- The integral face test for the common fiber of prescribed words.
   The real affine span, matrix rank, and passage to ambient facets
   are hand arguments. -/
namespace LocalRows
open Finset

/-- Every subset sum of the selected binary columns is distinct. -/
theorem count {d m : ℕ} (a : Fin d → Fin m → ℕ) (bits : ∀ i j, a i j ≤ 1)
    (unique : Function.Injective (fun I : Finset (Fin d) =>
        fun j => ∑ i ∈ I, a i j)) :
    2 ^ d ≤ (d + 1) ^ m := by
  have bound (I : Finset (Fin d)) (j : Fin m) : (∑ i ∈ I, a i j) < d + 1 := by
    have h := sum_le_sum (s := I) (fun i _ => bits i j)
    rw [sum_const] at h
    change (∑ i ∈ I, a i j) ≤ I.card * 1 at h
    rw [mul_one] at h
    exact Nat.lt_succ_of_le (h.trans (card_finset_fin_le I))
  let f (I : Finset (Fin d)) (j : Fin m) : Fin (d+1) :=
    ⟨∑ i ∈ I, a i j, bound I j⟩
  have inj : Function.Injective f := by
    intro I J eq
    apply unique
    funext j
    exact congrArg Fin.val (congrFun eq j)
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective f inj

theorem nonnegative (t : ℤ) : 0 ≤ t * (t - 1) := by
  by_cases h : t ≤ 0
  · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact mul_nonneg (by omega) (by omega)

variable {d s : ℕ}

def residual (a : Fin s → Fin d → ℤ) (x : Fin d → ℤ) (y : Fin s → ℤ) (i : Fin s) :=
  y i - ∑ j, a i j * x j

def cost (a : Fin s → Fin d → ℤ) (x : Fin d → ℤ) (y : Fin s → ℤ) :=
  ∑ i, residual a x y i * (residual a x y i - 1)

theorem zero (a : Fin s → Fin d → ℤ) (x : Fin d → ℤ) (y : Fin s → ℤ) :
    cost a x y = 0 ↔ ∀ i, residual a x y i = 0 ∨ residual a x y i = 1 := by
  unfold cost
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => nonnegative (residual a x y i))]
  simp [mul_eq_zero, sub_eq_zero]

theorem fiber (a : Fin s → Fin d → ℤ) (x : Fin d → ℤ) (y : Fin s → ℤ)
    (relation : ∀ i, y i = ∑ j, a i j * x j) :
    cost a x y = 0 ∧ ∀ i, residual a x y i = 0 := by
  have h (i) : residual a x y i = 0 := sub_eq_zero.mpr (relation i)
  exact ⟨(zero a x y).mpr (fun i => Or.inl (h i)), h⟩

theorem free (a : Fin s → Fin d → ℤ) (y : Fin s → ℤ) (bits : ∀ i, y i = 0 ∨ y i = 1) :
    cost a (fun _ => 0) y = 0 ∧ residual a (fun _ => 0) y = y := by
  have h : residual a (fun _ => 0) y = y := by funext i; simp [residual]
  exact ⟨(zero a _ y).mpr (by rw [h]; exact bits), h⟩

#print axioms count
#print axioms nonnegative
#print axioms zero
#print axioms fiber
#print axioms free

end LocalRows
