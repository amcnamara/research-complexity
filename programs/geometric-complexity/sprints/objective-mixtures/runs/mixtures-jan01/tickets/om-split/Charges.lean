import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions

/- Physical charges at different mixtures. The geometric choice of tests
   and the passage to bases of coordinate restrictions are by hand. -/
namespace SplitCharges
open Finset Module

/-- Missing predecessors are exactly the bad comparisons.
    The last bit indicates that i is later than j. -/
theorem mismatch (i j late : Bool) :
    (let h := i.toNat + (!j).toNat + late.toNat
     h = 0 ∨ h = 3) ↔
      (late = true ∧ i = true ∧ j = false) ∨
      (late = false ∧ i = false ∧ j = true) := by
  cases i <;> cases j <;> cases late <;> decide

variable {P E : Type*} [Fintype P] [Fintype E]

/-- A factorization of a matrix with nonzero diagonal and at least one
    zero in each transposed pair. Multiply by the transpose entrywise. -/
theorem square (u v : P → E → ℝ)
    (diag : ∀ i, ∑ k, u i k * v i k = 1)
    (off : ∀ i j, i ≠ j →
      (∑ k, u i k * v j k) = 0 ∨ (∑ k, u j k * v i k) = 0) :
    Fintype.card P ≤ Fintype.card E ^ 2 := by
  classical
  let a (i : P) (k : E × E) := u i k.1 * v i k.2
  let z (i : P) (k : E × E) := v i k.1 * u i k.2
  have read (i j : P) :
      ∑ k, a i k * z j k = if i = j then 1 else 0 := by
    rw [Fintype.sum_prod_type]
    have entry (k l : E) :
        a i (k,l) * z j (k,l) = (u i k * v j k) * (u j l * v i l) := by
      simp only [a, z]
      ac_rfl
    simp_rw [entry, ← mul_sum, ← sum_mul]
    split
    · subst j
      rw [diag, one_mul]
    · rename_i h
      exact mul_eq_zero.mpr (off i j h)
  have lin : LinearIndependent ℝ a := by
    rw [Fintype.linearIndependent_iff]
    intro w hw i
    have hh : ∑ j, w j * (∑ k, a j k * z i k) = 0 := by
      simp_rw [mul_sum, ← mul_assoc]
      rw [sum_comm]
      refine sum_eq_zero fun k _ => ?_
      rw [← sum_mul]
      have e := congrFun hw k
      simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at e
      rw [e, zero_mul]
    simpa only [read, mul_ite, mul_one, mul_zero, sum_ite_eq', mem_univ, if_true] using hh
  simpa only [finrank_pi, Fintype.card_prod, sq] using lin.fintype_card_le_finrank

variable [DecidableEq E]

/-- The dictionary of all sets up to a specified size. -/
def small (s : ℕ) : Finset (Finset E) := univ.powerset.filter (fun e => e.card ≤ s)

theorem truncate (s : ℕ) (A B : Finset E) (h : (A ∩ B).card ≤ s) :
    (∑ e : ↥(small (E := E) s),
      (if e.val ⊆ A then (-1 : ℝ)^e.val.card else 0) *
      (if e.val ⊆ B then (1 : ℝ) else 0)) =
      if A ∩ B = ∅ then 1 else 0 := by
  classical
  have eq : (small s).filter (fun e => e ⊆ A ∧ e ⊆ B) = (A ∩ B).powerset := by
    ext e
    simp only [small, mem_filter, mem_powerset, subset_inter_iff]
    exact ⟨fun he => he.2, fun he =>
      ⟨⟨subset_univ _, (card_le_card (subset_inter he.1 he.2)).trans h⟩, he⟩⟩
  have alt : (∑ e ∈ (A ∩ B).powerset, (-1 : ℝ)^e.card) =
      if A ∩ B = ∅ then 1 else 0 := by
    exact_mod_cast (sum_powerset_neg_one_pow_card (x := A ∩ B))
  rw [← alt, ← eq, sum_filter]
  conv_rhs => rw [← sum_attach]
  change (∑ e ∈ (small (E := E) s).attach, (if e.val ⊆ A then (-1 : ℝ)^e.val.card else 0) * (if e.val ⊆ B then (1 : ℝ) else 0)) = _
  refine sum_congr rfl fun e _ => ?_
  by_cases ha : e.val ⊆ A <;> by_cases hb : e.val ⊆ B <;> simp [ha, hb]

theorem opposite (s : ℕ) (A B : P → Finset E)
    (diag : ∀ i, A i ∩ B i = ∅)
    (off : ∀ i j, i ≠ j → A i ∩ B j ≠ ∅)
    (many : (small (E := E) s).card ^ 2 < Fintype.card P) :
    ∃ i j, i ≠ j ∧ s < (A i ∩ B j).card ∧ s < (A j ∩ B i).card := by
  classical
  by_contra! bad
  let u (i : P) (e : ↥(small (E := E) s)) :=
    if e.val ⊆ A i then (-1 : ℝ)^e.val.card else 0
  let v (j : P) (e : ↥(small (E := E) s)) :=
    if e.val ⊆ B j then (1 : ℝ) else 0
  apply not_le.mpr many
  rw [← Fintype.card_coe]
  apply square u v
  · intro i
    exact (truncate s (A i) (B i) (by simp [diag])).trans (if_pos (diag i))
  · intro i j hij
    by_cases h : (A i ∩ B j).card ≤ s
    · exact Or.inl ((truncate s _ _ h).trans (if_neg (off i j hij)))
    · exact Or.inr ((truncate s _ _ (bad i j hij (not_le.mp h))).trans (if_neg (off j i hij.symm)))

#print axioms mismatch
#print axioms square
#print axioms truncate
#print axioms opposite
end SplitCharges
