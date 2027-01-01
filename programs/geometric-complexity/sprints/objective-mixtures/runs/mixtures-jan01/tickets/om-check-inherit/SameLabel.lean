import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independent checks for the fixed auxiliary addition. -/
namespace SameLabel
open Finset

/-- Correct product for twice the pure word loss. -/
theorem loss (s t j : ℤ) (hs : s * s = s) (ht : t * t = t) :
    2 * (t * (1-s) + (s-t) * j) + j * (j-1) =
      (j+s-t) * (j+s-t-1) := by
  linarith only [hs, ht]

/-- The old score difference vanishes throughout the tied face once it
    vanishes at a relative interior point. The extension condition is
    exactly the short continuation of each segment past this point. -/
theorem whole_face {V : Type*} [AddCommGroup V] [Module ℝ V]
    (K : Set V) (p : V) (f : V →ₗ[ℝ] ℝ)
    (extend : ∀ x ∈ K, ∃ t : ℝ, 0 < t ∧ p + t • (p-x) ∈ K)
    (sign : ∀ x ∈ K, 0 ≤ f x) (tie : f p = 0) :
    ∀ x ∈ K, f x = 0 := by
  intro x hx
  obtain ⟨t, ht, hy⟩ := extend x hx
  have hu := sign _ hy
  rw [map_add, map_smul, map_sub, tie, smul_eq_mul] at hu
  apply le_antisymm _ (sign x hx)
  by_contra! bad
  linarith only [hu, mul_pos ht bad]

/-- Index all choices of label, coordinate and defining inequality
    together. A common step 1/M stays feasible for all moved points.
    Active normals give 'inward', including both signs of any equation. -/
theorem step {J : Type*} [Fintype J] (s a : J → ℝ) (cap : ℝ)
    (nn : ∀ i, 0 ≤ s i) (inward : ∀ i, s i = 0 → 0 ≤ a i) :
    ∃ M : ℝ, 0 < M ∧ cap ≤ M ∧ ∀ i, 0 ≤ s i + a i / M := by
  classical
  let r := fun i => |a i / s i|
  have rn : ∀ i, 0 ≤ r i := fun _ => abs_nonneg _
  have sm : 0 ≤ ∑ i, r i := sum_nonneg (fun i _ => rn i)
  let M := 1 + |cap| + ∑ i, r i
  have mp : 0 < M := by unfold M; linarith [abs_nonneg cap]
  refine ⟨M, mp, ?_, ?_⟩
  · unfold M
    linarith [le_abs_self cap]
  intro i
  rcases (nn i).eq_or_lt with eq | pos
  · exact add_nonneg (nn i) (div_nonneg (inward i eq.symm) mp.le)
  have small : r i ≤ ∑ j, r j := single_le_sum (f := r)
    (fun j _ => rn j) (mem_univ i)
  have hl : -(a i / s i) ≤ M := by
    refine (neg_le_abs _).trans (small.trans ?_)
    unfold M
    linarith [abs_nonneg cap]
  rw [← neg_div] at hl
  have key := (div_le_iff₀ pos).mp hl
  have hm : -s i ≤ a i / M := (le_div_iff₀ mp).mpr (by linarith)
  linarith

/-- The changed auxiliary point is a single deficit column. -/
theorem move {V : Type*} [AddCommGroup V] [Module ℝ V]
    (price : V →ₗ[ℝ] ℝ) (l a : V) (h M : ℝ) (mp : 0 < M) :
    price a + M * (h - price l) = M * (h - price (l - M⁻¹ • a)) := by
  rw [map_sub, map_smul, smul_eq_mul]
  have hm := mul_inv_cancel₀ mp.ne'
  linear_combination price a * hm.symm

/-- One fixed row family suffices simultaneously for all columns.
    For the distinguished coordinate use the word and keep the old
    auxiliary point. For every other coordinate use alpha = 0 and move
    the auxiliary point by 'step'. X may be infinite. -/
theorem share {X C I J : Type*} [Fintype I] [Fintype J]
    (A : X → I → ℝ) (B : X → J → ℝ)
    (word zero : C → I → ℝ) (aux : C → J → ℝ)
    (g u t moved coeff : X → C → ℝ) (α : C → ℝ) (M : ℝ)
    (hA : ∀ x i, 0 ≤ A x i) (hB : ∀ x j, 0 ≤ B x j)
    (hw : ∀ c i, 0 ≤ word c i) (hz : ∀ c i, 0 ≤ zero c i)
    (ht : ∀ c j, 0 ≤ aux c j)
    (bounds : ∀ c, 0 ≤ α c ∧ α c ≤ M) (mp : 0 < M)
    (oldWord : ∀ x c, ∑ i, A x i * word c i = g x c + u x c)
    (oldZero : ∀ x c, ∑ i, A x i * zero c i = u x c)
    (newPoint : ∀ x c, ∑ j, B x j * aux c j = moved x c)
    (identity : ∀ x c, coeff x c + M * t x c =
      α c * g x c + M * moved x c) :
    ∃ D : X → I ⊕ J → ℝ, ∃ F : C → I ⊕ J → ℝ,
      (∀ x i, 0 ≤ D x i) ∧ (∀ c i, 0 ≤ F c i) ∧
      ∀ x c, (∑ i, D x i * F c i) = coeff x c + M * (u x c + t x c) := by
  refine ⟨fun x => Sum.elim (A x) (B x), fun c =>
    Sum.elim (fun i => α c * word c i + (M - α c) * zero c i)
      (fun j => M * aux c j), ?_, ?_, ?_⟩
  · intro x i
    cases i with
    | inl i => exact hA x i
    | inr j => exact hB x j
  · intro c i
    cases i with
    | inl i =>
      exact add_nonneg (mul_nonneg (bounds c).1 (hw c i))
        (mul_nonneg (sub_nonneg.mpr (bounds c).2) (hz c i))
    | inr j => exact mul_nonneg mp.le (ht c j)
  intro x c
  rw [Fintype.sum_sum_type]
  simp only [Sum.elim_inl, Sum.elim_inr]
  calc
    _ = (α c * ∑ i, A x i * word c i) +
        ((M - α c) * ∑ i, A x i * zero c i) +
        M * ∑ j, B x j * aux c j := by
        simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
        apply congrArg₂ (· + ·)
        · apply sum_congr rfl
          intro i _
          ring
        · apply sum_congr rfl
          intro j _
          ring
    _ = _ := by
      rw [oldWord, oldZero, newPoint]
      linarith only [identity x c]

#print axioms loss
#print axioms whole_face
#print axioms step
#print axioms move
#print axioms share

end SameLabel
