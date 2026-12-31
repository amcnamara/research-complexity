import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Rat.Lemmas

/- Local rank and counting steps for the signed face test. -/
namespace SharedFace
open Finset
variable {K E B I J : Type} [Field K] [AddCommGroup E] [Module K E]
  [AddCommGroup B] [Module K B] [Fintype I]

/-- If the sign words are independent, so are nonzero witnesses whose
    separate coordinate projections are multiples of their own words. -/
theorem witnesses (s : I → B) (ind : LinearIndependent K s)
    (f : J → E →ₗ[K] B) (x : I → E) (a : J → I → K)
    (view : ∀ j i, f j (x i) = a j i • s i)
    (nz : ∀ i, ∃ j, a j i ≠ 0) : LinearIndependent K x := by
  apply Fintype.linearIndependent_iff.mpr
  intro c vanish i
  obtain ⟨j, hj⟩ := nz i
  have eq := congrArg (f j) vanish
  simp only [map_sum, map_smul, view, smul_smul, map_zero] at eq
  have small := Fintype.linearIndependent_iff.mp ind (fun k => c k * a j k) eq i
  exact (mul_eq_zero.mp small).resolve_right hj

/-- Count binary sign patterns in an affine space. Slice on one
    varying coordinate. Either side loses at least one dimension. -/
theorem cube [Fintype J] (n : ℕ) :
    ∀ {L : Type} [Fintype L] (x : L → J → K) (A : Submodule K (J → K)),
    Module.finrank K A ≤ n → Function.Injective x →
    (∀ i j, x i j = 1 ∨ x i j = -1) →
    (∀ i k, x i - x k ∈ A) → Fintype.card L ≤ 2^n := by
  classical
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro L inst x A dim inj bits aff
    by_cases diff : ∃ i k j, x i j ≠ x k j
    · obtain ⟨i,k,j,hjk⟩ := diff
      let f : (J → K) →ₗ[K] K := LinearMap.proj j
      let S := A ⊓ LinearMap.ker f
      have smaller : S < A := by
        refine lt_iff_le_not_le.mpr ⟨inf_le_left, ?_⟩
        intro e
        have hz := LinearMap.mem_ker.mp (show x i - x k ∈ LinearMap.ker f from
          (e (aff i k)).2)
        exact hjk (sub_eq_zero.mp hz)
      have step := (Submodule.finrank_lt_finrank_of_lt smaller).trans_le dim
      have sub (P : L → Prop) [Fintype {i // P i}]
          (fixed : ∀ i k, P i → P k → x i j = x k j) :
          Fintype.card {i // P i} ≤ 2^(n-1) := by
        apply ih (n-1) (by omega) (fun i : {i // P i} => x i.val) S (by omega)
          (inj.comp Subtype.val_injective) (fun i => bits i.val)
        intro a b
        exact ⟨aff _ _, LinearMap.mem_ker.mpr (sub_eq_zero.mpr
          (fixed _ _ a.property b.property))⟩
      let P := fun a => x a j = 1
      have yes := sub P fun _ _ ha hb => ha.trans hb.symm
      have no := sub (fun a => ¬ P a) fun a b ha hb =>
        ((bits a j).resolve_left ha).trans ((bits b j).resolve_left hb).symm
      rw [Fintype.card_subtype_compl P] at no
      rw [show n = n-1+1 by omega, pow_succ]
      omega
    · apply le_trans _ (Nat.one_le_two_pow (n := n))
      apply Fintype.card_le_one_iff.mpr
      intro i k
      apply inj
      funext j
      exact by_contradiction fun e => diff ⟨i,k,j,e⟩

/-- Index a bad sign word by the chosen p+1 dictionary entries and the
    pivot bits in their span. -/
theorem unionCap {L : Type} [Fintype L] {m p a : ℕ}
    (label : L → (Fin (p+1) → Fin m) × (Fin a → Bool))
    (inj : Function.Injective label) :
    Fintype.card L ≤ m^(p+1)*2^a := by
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, Fintype.card_bool]
    using Fintype.card_le_of_injective label inj

/-- Independence forces any corrections to be independent whenever
    the direct parts all belong to one avoided sum of subspaces. -/
theorem cancel (W A U : Submodule K E) (x : I → E) (z : I → U)
    (joint : ∀ v, v ∈ W → v ∈ A → v = 0)
    (trueRow : ∀ i, x i ∈ W) (direct : ∀ i, x i - (z i : E) ∈ A)
    (ind : LinearIndependent K x) : LinearIndependent K z := by
  apply Fintype.linearIndependent_iff.mpr
  intro c hz i
  have zero : (∑ j, c j • (z j : E)) = 0 := by
    simpa only [map_sum, map_smul, map_zero] using congrArg U.subtype hz
  have inA : (∑ j, c j • (x j - (z j : E))) ∈ A :=
    A.sum_mem fun j _ => A.smul_mem _ (direct j)
  simp only [smul_sub, sum_sub_distrib, zero, sub_zero] at inA
  have inW : (∑ j, c j • x j) ∈ W :=
    W.sum_mem fun j _ => W.smul_mem _ (trueRow j)
  exact Fintype.linearIndependent_iff.mp ind c (joint _ inW inA) i

theorem rankCap (U : Submodule K E) [Module.Finite K U]
    (z : I → U) (ind : LinearIndependent K z) :
    Fintype.card I ≤ Module.finrank K U :=
  ind.fintype_card_le_finrank

/-- Local comparisons in the invisible control, over rational prices. -/
theorem inside (l r w : ℚ) (a : r < l) (b : r < l+w) :
    max (l+w) r - max l r = w := by
  rw [max_eq_left b.le, max_eq_left a.le]
  ring

theorem outside (l r w : ℚ) (a : l < r) (b : l+w < r) :
    max (l+w) r - max l r = 0 := by
  rw [max_eq_right b.le, max_eq_right a.le, sub_self]

/-- Each of two paths must pay for the flipped spoke. -/
theorem detour (e a b c d : ℚ) (he : 0 < e) (h₁ : e ≤ a+b)
    (h₂ : e ≤ c+d) : 0 < a+b+c+d-e := by linarith

#print axioms witnesses
#print axioms cube
#print axioms unionCap
#print axioms cancel
#print axioms rankCap
#print axioms inside
#print axioms outside
#print axioms detour
end SharedFace
