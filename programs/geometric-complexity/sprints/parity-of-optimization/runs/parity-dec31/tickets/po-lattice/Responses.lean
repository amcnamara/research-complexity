import Mathlib.LinearAlgebra.Alternating.Basic
import Mathlib.LinearAlgebra.Multilinear.Basis
import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card

/- The ambient space has a basis with some distinguished axes.
   The i-th family consists of rays of a simplex through the origin.
   A row of order k is the exterior product of k different rays
   in one family. We work on the dual side with alternating forms. -/

namespace FaceResponses

open Function Finset

abbrev K := ZMod 2

variable {V I J T : Type*} [AddCommGroup V] [Module K V]
  [Fintype T] {k : ℕ}

/-- From tests on actual simplex rows to every tuple in their linear span. -/
theorem vanish_on_expansions
    (f : AlternatingMap K V K (Fin k)) (r : T → V)
    (tested : ∀ t : Fin k → T, Injective t → f (r ∘ t) = 0)
    (v : Fin k → V) (expanded : ∀ j, ∃ c : T → K, v j = ∑ a, c a • r a) :
    f v = 0 := by
  classical
  choose c hc using expanded
  have sub : v = fun j => ∑ a, c j a • r a := funext hc
  rw [sub]
  change f.toMultilinearMap (fun j => ∑ a, c j a • r a) = 0
  rw [MultilinearMap.map_sum (α := fun _ => T) _ (fun j a => c j a • r a)]
  apply sum_eq_zero
  intro t _
  rw [f.toMultilinearMap.map_smul_univ (fun j => c j (t j)) (fun i => r (t i))]
  have ht : f (r ∘ t) = 0 := by
    by_cases hinj : Injective t
    · exact tested t hinj
    · exact f.map_eq_zero_of_not_injective _ (fun h => hinj (Injective.of_comp h))
  change (∏ j, c j (t j)) • f (r ∘ t) = 0
  rw [ht, smul_zero]

variable (b : Basis J K V) (d : I → J) (rays : I → T → V)

/-- Basis vectors other than d i lie in the span of the i-th family. -/
def Covers : Prop := ∀ i j, j ≠ d i → ∃ c : T → K, b j = ∑ t, c t • rays i t

theorem missing_axis (covers : Covers b d rays)
    (f : AlternatingMap K V K (Fin k))
    (tested : ∀ i (t : Fin k → T), Injective t → f (rays i ∘ t) = 0)
    (v : Fin k → J) (i : I) (miss : ∀ j, v j ≠ d i) : f (b ∘ v) = 0 :=
  vanish_on_expansions f (rays i) (tested i) _ fun j => covers i (v j) (miss j)

/-- When there are more distinct distinguished axes than slots, no
nonzero alternating form annihilates all the actual simplex tests. -/
theorem full_response [Fintype I] (hd : Injective d) (few : k < Fintype.card I)
    (covers : Covers b d rays)
    (f : AlternatingMap K V K (Fin k))
    (tested : ∀ i (t : Fin k → T), Injective t → f (rays i ∘ t) = 0) :
    f = 0 := by
  classical
  have hz : f.toMultilinearMap = 0 := by
    apply Basis.ext_multilinear b
    intro v
    have hm : ∃ i, ∀ j, v j ≠ d i := by
      by_contra! hall
      choose t ht using hall
      have inj : Injective t := fun x y h =>
        hd ((ht x).symm.trans ((congrArg v h).trans (ht y)))
      have hc := Fintype.card_le_of_injective _ inj
      rw [Fintype.card_fin] at hc
      exact (Nat.not_le_of_gt few) hc
    obtain ⟨i, hi⟩ := hm
    exact missing_axis b d rays covers f tested v i hi
  ext v
  change f.toMultilinearMap v = 0
  rw [hz]
  rfl

/-- Diagonal term and terms containing one or more copies of a doubled body.
The hypothesis of integral normalized mixed volumes is encoded by m. -/
theorem even_tail (c m : ℕ → K) (k : ℕ) (hc : c 0 = 1) :
    (∑ i ∈ range (k+1), c i * (2 : K)^i * m i) = m 0 := by
  rw [sum_eq_single_of_mem 0 (mem_range.mpr (Nat.zero_lt_succ k))]
  · simp [hc]
  · intro i _ hi
    have h2 : (2 : K) = 0 := by decide
    rw [h2, zero_pow hi, mul_zero, zero_mul]

#print axioms even_tail
#print axioms missing_axis
#print axioms full_response
end FaceResponses
