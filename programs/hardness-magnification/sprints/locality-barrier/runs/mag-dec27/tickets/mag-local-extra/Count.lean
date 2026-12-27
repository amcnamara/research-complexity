import Mathlib.FieldTheory.Finiteness
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The cover-to-output step in result.md. The rank loss lemma and
the extraction of the marked affine leaves are separate hand arguments. -/
namespace ExtraQuery
open Module LinearMap
abbrev K := ZMod 2
variable {V : Type} [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- A prefix of 2h+1 independent forms shared by two continuations of
rank at most b+h cannot lead to different forced pair spaces. -/
theorem prefix_unique {P : Type} (U : P → Submodule K V)
    (sep : ∀ i j, i ≠ j → Disjoint (U i) (U j))
    (b h : ℕ) (dim : ∀ i, finrank K (U i) = b)
    (W : Submodule K V) (size : finrank K W = 2*h+1)
    (i j : P) (left : finrank K (W ⊔ U i : Submodule K V) ≤ b+h)
    (right : finrank K (W ⊔ U j : Submodule K V) ≤ b+h) : i = j := by
  by_contra ne
  have one := W.finrank_sup_add_finrank_inf_eq (U i)
  have two := W.finrank_sup_add_finrank_inf_eq (U j)
  rw [dim] at one two
  have dis : Disjoint (W ⊓ U i) (W ⊓ U j) :=
    (sep i j ne).mono inf_le_right inf_le_right
  have dimSum := Submodule.finrank_sup_add_finrank_inf_eq (W ⊓ U i) (W ⊓ U j)
  rw [dis.eq_bot, finrank_bot] at dimSum
  have contained : (W ⊓ U i) ⊔ (W ⊓ U j) ≤ W := sup_le inf_le_left inf_le_left
  have := Submodule.finrank_mono contained
  omega

/-- Every subspace of codimension strictly below b meets the target.
In the application the target consists of clean distinct lists after
merging the equal slots of a single pair. -/
def Hits (b : ℕ) (S : V → Prop) :=
  ∀ W : Submodule K V, finrank K V < finrank K W + b → ∃ z : V, z ∈ W ∧ S z

/-- Any collection of off-origin halves covering S has size at least b. -/
theorem off_origin {b n : ℕ} (S : V → Prop) (hits : Hits b S)
    (rows : Fin n → V →ₗ[K] K) (covers : ∀ z, S z → ∃ i, rows i z ≠ 0) :
    b ≤ n := by
  let g : V →ₗ[K] (Fin n → K) := LinearMap.pi rows
  have rank : finrank K (range g) ≤ n := by
    simpa only [finrank_fintype_fun_eq_card, Fintype.card_fin] using (range g).finrank_le
  by_contra! h
  have eq := g.finrank_range_add_finrank_ker
  obtain ⟨z, hz, good⟩ := hits (ker g) (by omega)
  obtain ⟨i, hi⟩ := covers z good
  exact hi (congrFun (mem_ker.mp hz) i)

/-- The pointed covering bound combined with four leaves per tree.
No multiplicities are available for repeats of an output or its complement. -/
theorem output_bound {P : Type} [Fintype P] {b trees : ℕ} (hb : 2 ≤ b)
    (S : P → V → Prop) (hits : ∀ p, Hits b (S p))
    (marks : P → ℕ) (capacity : ∑ p, marks p ≤ 4 * trees)
    (anchored : Finset P) (budget : anchored.card ≤ trees)
    (two : ∀ p ∈ anchored, 2 ≤ marks p)
    (away : ∀ p ∉ anchored, ∃ rows : Fin (marks p) → V →ₗ[K] K,
      ∀ z, S p z → ∃ i, rows i z ≠ 0) :
    b * Fintype.card P ≤ (b + 2) * trees := by
  classical
  have pay (p : P) :
      b ≤ marks p + if p ∈ anchored then b - 2 else 0 := by
    by_cases h : p ∈ anchored
    · rw [if_pos h]
      have := two p h
      omega
    · rw [if_neg h, Nat.add_zero]
      obtain ⟨rows, cover⟩ := away p h
      exact off_origin (S p) (hits p) rows cover
  have s := Finset.sum_le_sum (s := Finset.univ) (fun p _ => pay p)
  rw [Finset.sum_add_distrib, ← Finset.sum_filter] at s
  simp only [Finset.sum_const, Finset.card_univ, smul_eq_mul,
    Finset.filter_mem_eq_inter, Finset.univ_inter] at s
  have cap := Nat.mul_le_mul_right (b - 2) budget
  rw [Nat.mul_sub trees b 2, Nat.mul_comm trees b] at cap
  rw [Nat.add_mul, Nat.mul_comm b (Fintype.card P)]
  have := Nat.mul_le_mul_right trees hb
  omega

end ExtraQuery

#print axioms ExtraQuery.prefix_unique
#print axioms ExtraQuery.off_origin
#print axioms ExtraQuery.output_bound
