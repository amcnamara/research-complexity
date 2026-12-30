import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
At an exposing price, eliminate strict gates from the directional derivative.
The remaining network consists of a triangular family of tied hinges, plus
independent tied hinges with no incident coefficient in the original matrix.
This file works with that local representation and exact simplex support.
-/
namespace CutSum
open Finset
variable {X ι : Type*} [AddCommGroup X] [Module ℝ X]

/-- Translations with constant increment for the odd difference of a maximum.
The extreme scores can be set jointly, including a third score common to
two tests. In the application the selector-pair coordinates give surjectivity. -/
theorem rigid (p : ι → X →ₗ[ℝ] ℝ) (f : X → ℝ)
    (upper : ∀ x i, p i x ≤ f x) (attain : ∀ x, ∃ i, f x = p i x)
    (onto : ∀ q : ι → ℝ, ∃ x, ∀ i, p i x = q i)
    (third : ∀ i j : ι, i ≠ j → ∃ k, i ≠ k ∧ j ≠ k)
    (v : X) (c : ℝ)
    (shift : ∀ x, f (x + v) - f (-(x + v)) = f x - f (-x) + c) :
    ∀ i j, p i v = p j v := by
  classical
  have readMax (x : X) (a : ι) (h : ∀ i, p i x ≤ p a x) : f x = p a x := by
    obtain ⟨i, hi⟩ := attain x
    exact le_antisymm (hi.trans_le (h i)) (upper x a)
  have readMin (x : X) (a : ι) (h : ∀ i, p a x ≤ p i x) : f (-x) = -p a x := by
    rw [readMax (-x) a (fun i => by simpa only [map_neg, neg_le_neg_iff] using h i),
      map_neg]
  have pair (i k : ι) (hik : i ≠ k) : p i v + p k v = c := by
    let b := f v + f (-v)
    have spread (a d : ι) : p a v - p d v ≤ b := by
      have l := upper (-v) d
      rw [map_neg] at l
      exact sub_eq_add_neg (p a v) (p d v) ▸ add_le_add (upper v a) l
    have hb : 0 ≤ b := by simpa using spread i i
    obtain ⟨x, h⟩ := onto (fun a => if a = i then b else if a = k then -b else 0)
    have hi : p i x = b := by simp [h]
    have hk : p k x = -b := by simp [h, Ne.symm hik]
    have short (a : ι) (ha : a ≠ i) : p a x ≤ 0 := by
      rw [h, if_neg ha]
      split <;> linarith
    have long (a : ι) (ha : a ≠ k) : 0 ≤ p a x := by
      rw [h, if_neg ha]
      split <;> linarith
    have hx := readMax x i (fun a => by
      by_cases e : a = i
      · exact le_of_eq (congrArg (fun j => p j x) e)
      · linarith [short a e])
    have hy := readMin x k (fun a => by
      by_cases e : a = k
      · subst a; exact le_rfl
      · linarith [long a e])
    have hx' := readMax (x+v) i (fun a => by
      by_cases e : a = i
      · subst a; exact le_rfl
      · rw [map_add, map_add]; linarith [short a e, spread a i])
    have hy' := readMin (x+v) k (fun a => by
      by_cases e : a = k
      · subst a; exact le_rfl
      · rw [map_add, map_add]; linarith [long a e, spread k a])
    have eq := shift x
    rw [hx', hy', hx, hy, map_add, map_add] at eq
    linarith
  intro i j
  by_cases e : i = j
  · rw [e]
  obtain ⟨k, hi, hj⟩ := third i j e
  exact add_right_cancel ((pair i k hi).trans (pair j k hj).symm)

/-- A local recurrent sum cannot be supplemented by any number of
independent hinges to recover a missing score difference. The recurrent
inputs A are the gap rows after substituting the strict signs and taking
zero for every tie. J counts the independent hinges. -/
theorem necessary (p : ι → X →ₗ[ℝ] ℝ) (f : X → ℝ)
    (upper : ∀ x i, p i x ≤ f x) (attain : ∀ x, ∃ i, f x = p i x)
    (onto : ∀ q : ι → ℝ, ∃ x, ∀ i, p i x = q i)
    (third : ∀ i j : ι, i ≠ j → ∃ k, i ≠ k ∧ j ≠ k)
    (G J : ℕ) (A R : ℕ → X →ₗ[ℝ] ℝ) (L : X →ₗ[ℝ] ℝ)
    (z : ℕ → X → ℝ) (N : ℕ → ℕ → ℝ) (a b : ℕ → ℝ)
    (eq : ∀ i < G, ∀ x, z i x =
      max (A i x + ∑ j ∈ range i, N i j * z j x) 0)
    (out : ∀ x, f x = L x + (∑ i ∈ range G, a i * z i x) +
      ∑ j ∈ range J, b j * max (R j x) 0)
    (v : X) (kernel : ∀ i < G, A i v = 0) :
    ∀ i j, p i v = p j v := by
  have inv : ∀ i < G, ∀ x, z i (x + v) = z i x := by
    intro i
    induction i using Nat.strong_induction_on with
    | h i ih =>
      intro hi x
      have same : (∑ j ∈ range i, N i j * z j (x + v)) =
          ∑ j ∈ range i, N i j * z j x := by
        apply sum_congr rfl
        intro j hj
        have hji := mem_range.mp hj
        rw [ih j hji (hji.trans hi) x]
      rw [eq i hi, eq i hi, map_add, kernel i hi, add_zero, same]
  let d (x : X) := ∑ i ∈ range G, a i * z i x
  let r (x : X) := ∑ i ∈ range J, b i * R i x
  have keep (x : X) : d (x + v) = d x := by
    apply sum_congr rfl
    intro i hi
    rw [inv i (mem_range.mp hi)]
  have hinge (t : ℝ) : max t 0 - max (-t) 0 = t := by
    rcases le_total 0 t with h | h
    · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), sub_zero]
    · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), zero_sub, neg_neg]
  have odd (x : X) : f x - f (-x) = 2 * L x + (d x - d (-x)) + r x := by
    have rem : (∑ j ∈ range J, b j * max (R j x) 0) -
        (∑ j ∈ range J, b j * max (R j (-x)) 0) = r x := by
      rw [← sum_sub_distrib]
      apply sum_congr rfl
      intro i _
      rw [map_neg, ← mul_sub, hinge]
    rw [out, out, map_neg]
    unfold d
    linarith only [rem]
  apply rigid p f upper attain onto third v (2 * L v + r v)
  intro x
  have hneg := keep (-(x + v))
  rw [neg_add_rev, add_comm (-v), add_assoc, neg_add_cancel, add_zero] at hneg
  have add : r (x + v) = r x + r v := by
    simp only [r, map_add, mul_add, sum_add_distrib]
  rw [odd, odd, map_add, keep, neg_add_rev, add_comm (-v), ← hneg, add]
  ring

open Module
variable {κ : Type*} {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- A subspace avoiding the raw rows can use at most the incoming dimension. -/
theorem imports (W R C : Submodule ℝ V) (avoid : Disjoint R W) :
    finrank ℝ (W ⊓ (R ⊔ C) : Submodule ℝ V) ≤ finrank ℝ C := by
  let U := W ⊓ (R ⊔ C)
  have h : Disjoint R U := avoid.mono_right inf_le_left
  have inc : R ⊔ U ≤ R ⊔ C := sup_le le_sup_left inf_le_right
  have cmp := (Submodule.finrank_mono inc).trans
    (Submodule.finrank_add_le_finrank_add_finrank R C)
  have id := Submodule.finrank_sup_add_finrank_inf_eq R U
  rw [h.eq_bot, finrank_bot, add_zero] at id
  rw [id] at cmp
  exact Nat.le_of_add_le_add_left cmp

/-- Sum the import capacities without requiring the groups to be disjoint. -/
theorem groups (W : Submodule ℝ V) (R C : κ → Submodule ℝ V) (I : Finset κ)
    (avoid : ∀ j ∈ I, Disjoint (R j) W) :
    finrank ℝ (I.sup (fun j => W ⊓ (R j ⊔ C j)) : Submodule ℝ V) ≤ ∑ j ∈ I, finrank ℝ (C j) := by
  classical
  induction I using Finset.induction_on with
  | empty => simp
  | @insert i I hi ih =>
    rw [sup_insert, sum_insert hi]
    apply (Submodule.finrank_add_le_finrank_add_finrank _ _).trans
    exact Nat.add_le_add (imports W (R i) (C i) (avoid i (mem_insert_self _ _)))
      (ih fun j hj => avoid j (mem_insert_of_mem hj))

/-- A dimension budget for either the ordered partition (S = 0) or
the tree partition (S generated by gaps of separator maxima). Each tied
row is either in the separator span or belongs to a group. -/
theorem budget [FiniteDimensional ℝ X] (p : ι → Dual ℝ X)
    (W S : Subspace ℝ (Dual ℝ X)) (R C : κ → Subspace ℝ (Dual ℝ X))
    (I : Finset κ) (A : ℕ → Dual ℝ X) (G : ℕ)
    (diff : W ≤ Submodule.span ℝ (Set.range fun e : ι × ι => p e.1 - p e.2))
    (test : ∀ v, (∀ i < G, A i v = 0) → ∀ i j, p i v = p j v)
    (tie : ∀ i < G, A i ∈ W)
    (cover : ∀ i < G, A i ∈ S ∨ ∃ j ∈ I, A i ∈ R j ⊔ C j)
    (avoid : ∀ j ∈ I, Disjoint (R j) W) :
    finrank ℝ W ≤ finrank ℝ S + ∑ j ∈ I, finrank ℝ (C j) := by
  let U := I.sup fun j => W ⊓ (R j ⊔ C j)
  let T := S ⊔ U
  have incl (i : ℕ) (hi : i < G) : A i ∈ T := by
    rcases cover i hi with hs | ⟨j, hj, hm⟩
    · exact Submodule.mem_sup_left hs
    apply Submodule.mem_sup_right
    have h : W ⊓ (R j ⊔ C j) ≤ U :=
      Finset.le_sup (f := fun j => W ⊓ (R j ⊔ C j)) hj
    exact h (show A i ∈ W ⊓ (R j ⊔ C j) from ⟨tie i hi, hm⟩)
  have allRows : W ≤ T := by
    apply diff.trans
    rw [← Subspace.dualCoannihilator_dualAnnihilator_eq (W := T)]
    apply Submodule.span_le.mpr
    rintro _ ⟨⟨i,j⟩, rfl⟩
    apply (Submodule.mem_dualAnnihilator _).mpr
    intro v hv
    have eqn := test v (fun i hi =>
      (Submodule.mem_dualCoannihilator v).mp hv (A i) (incl i hi)) i j
    exact sub_eq_zero.mpr eqn
  exact (Submodule.finrank_mono allRows).trans
    ((Submodule.finrank_add_le_finrank_add_finrank S U).trans
      (Nat.add_le_add_left (groups W R C I avoid) _))

#print axioms rigid
#print axioms necessary
#print axioms imports
#print axioms groups
#print axioms budget
end CutSum
