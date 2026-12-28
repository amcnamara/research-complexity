import Pools
import Mathlib.InformationTheory.Hamming

namespace CensusCode
open Finset Polynomial

/- A permutation toggles agreement in the repeated Hadamard columns. -/
theorem half {I : Type*} [Fintype I] (f g : I → Bool)
    (flip : Equiv.Perm I)
    (toggle : ∀ i, f (flip i) = g (flip i) ↔ f i ≠ g i) :
    2 * hammingDist f g = Fintype.card I := by
  classical
  have eq : (univ.filter (fun i => f i ≠ g i)).card =
      (univ.filter (fun i => f i = g i)).card := by
    apply card_bij (fun i _ => flip i)
    · intro i hi
      exact mem_filter.mpr ⟨mem_univ _, (toggle i).mpr (mem_filter.mp hi).2⟩
    · intro i _ j _ e
      exact flip.injective e
    · intro i hi
      refine ⟨flip.symm i, mem_filter.mpr ⟨mem_univ _, ?_⟩, flip.apply_symm_apply i⟩
      exact (toggle _).mp (by simpa using (mem_filter.mp hi).2)
  let A := univ.filter (fun i => f i ≠ g i)
  let B := univ.filter (fun i => f i = g i)
  have dis : Disjoint A B := by
    refine disjoint_left.mpr ?_
    intro i ha hb
    exact (mem_filter.mp ha).2 (mem_filter.mp hb).2
  have all : A ∪ B = univ := by
    ext i
    simp only [A, B, mem_union, mem_filter, mem_univ, true_and, iff_true]
    exact ne_or_eq _ _
  change 2 * A.card = _
  change A.card = B.card at eq
  rw [two_mul]
  calc
    _ = A.card + B.card := congrArg (A.card + ·) eq
    _ = _ := by rw [← card_union_of_disjoint dis, all, card_univ]

theorem wrongSymbol {I : Type*} [Fintype I] (f g y : I → Bool)
    (halfway : 2 * hammingDist f g = Fintype.card I)
    (nearest : hammingDist y g ≤ hammingDist y f) :
    Fintype.card I ≤ 4 * hammingDist y f := by
  have tri := hammingDist_triangle_left f g y
  omega

/- a = total bits per evaluation point including repetitions. -/
theorem badSymbols (q a W wrong E : ℕ) (ha : 0 < a)
    (coverage : W ≤ 4*q*a) (edits : 128*E ≤ W)
    (charge : wrong*a ≤ 4*E) : 8*wrong ≤ q := by
  apply Nat.le_of_mul_le_mul_right _ ha
  linarith

/- Every solution of the interpolation equations agrees with the
   correct product, using only the uncorrupted points. -/
theorem forceProduct {F : Type*} [Field F] (A P E : F[X]) (m e : ℕ)
    (s : Finset F) (degA : A.natDegree ≤ m+e) (degP : P.natDegree ≤ m)
    (degE : E.natDegree ≤ e) (many : m+e < s.card)
    (good : ∀ x ∈ s, A.eval x = P.eval x * E.eval x) :
    A = P*E := by
  by_contra ne
  have deg : (P*E).natDegree ≤ m+e :=
    natDegree_mul_le.trans (Nat.add_le_add degP degE)
  exact (Nat.not_le_of_lt many) (SparseBatch.agreements A (P*E) (m+e) ne degA deg s
    (fun x hx => by rw [eval_mul, good x hx]))

#print axioms half
#print axioms wrongSymbol
#print axioms badSymbols
#print axioms forceProduct
end CensusCode
