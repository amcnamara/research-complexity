import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A gate directly from row coefficients. D labels signed coordinates,
   T labels nonnegative coordinates. The gate has two caps for each D,
   one sign for each T, and no additional equations. -/
namespace Shrink
open Finset Module

variable {F I Z : Type} [Fintype F] [Fintype I]

/-- Finitely many points with the same nonzero image are nonnegative
    combinations of at most as many new points as ambient coordinates.
    Each new point has the same image. -/
theorem enclose (P : (I → ℝ) →ₗ[ℝ] (Z → ℝ)) (a : F → I → ℝ)
    (z₀ : Z) (pay : ∀ f, P (a f) = 1) :
    ∃ (K : Type) (_ : Fintype K) (v : K → I → ℝ),
      Fintype.card K ≤ Fintype.card I ∧ (∀ k, P (v k) = 1) ∧
      ∀ f, ∃ w : K → ℝ, (∀ k, 0 ≤ w k) ∧ (∑ k, w k) = 1 ∧
        (∑ k, w k • v k) = a f := by
  classical
  obtain ⟨K, j, inj, span, ind⟩ := exists_linearIndependent' ℝ a
  letI : Fintype K := Fintype.ofInjective j inj
  let b : K → I → ℝ := a ∘ j
  have pb (k : K) : P (b k) = 1 := pay (j k)
  have coord (f : F) : ∃ c : K → ℝ, ∑ k, c k • b k = a f := by
    apply (Submodule.mem_span_range_iff_exists_fun ℝ).mp
    rw [show b = a ∘ j from rfl, span]
    exact Submodule.subset_span (Set.mem_range_self f)
  choose c rep using coord
  have total (f : F) : ∑ k, c f k = 1 := by
    have h := congrArg P (rep f)
    rw [map_sum, pay] at h
    simpa only [map_smul, pb, sum_apply, Pi.smul_apply, Pi.one_apply,
      smul_eq_mul, mul_one] using congrFun h z₀
  let h (k : K) := ∑ f, |c f k|
  let L := (∑ k, h k) + 1
  have lp : 0 < L := add_pos_of_nonneg_of_pos
    (sum_nonneg fun _ _ => sum_nonneg fun _ _ => abs_nonneg _) zero_lt_one
  let H := ∑ k, h k • b k
  let v (k : K) := L • b k - H
  refine ⟨K, inferInstance, v, ?_, ?_, ?_⟩
  · simpa only [finrank_pi] using ind.fintype_card_le_finrank
  · intro k
    unfold v H
    rw [map_sub, map_smul, pb, map_sum]
    simp only [map_smul, pb, ← sum_smul, L, add_smul, one_smul, add_sub_cancel_left]
  · intro f
    let w (k : K) := L⁻¹ * (c f k + h k)
    have norm : ∑ k, w k = 1 := by
      unfold w
      rw [← mul_sum, sum_add_distrib, total, add_comm, inv_mul_cancel₀ lp.ne']
    refine ⟨w, ?_, norm, ?_⟩
    · intro k
      have hle : |c f k| ≤ h k := single_le_sum
        (s := univ) (f := fun f => |c f k|) (fun _ _ => abs_nonneg _) (mem_univ f)
      exact mul_nonneg (inv_pos.mpr lp).le (by linarith [neg_le_abs (c f k)])
    · have prod (k : K) : w k * L = c f k + h k := by
        unfold w
        rw [mul_right_comm, inv_mul_cancel₀ lp.ne', one_mul]
      unfold v
      simp only [smul_sub, smul_smul, prod, add_smul, sum_sub_distrib, sum_add_distrib,
        ← sum_smul, norm, one_smul, rep, H, add_sub_cancel_right]

variable {D T B K : Type} [Fintype D] [Fintype T] [Fintype K]

/-- Feasibility for the ordinary max-right gate. Variables w are nonnegative.
    The absolute values denote two separately charged linear rows. -/
def feasible (v : K → D ⊕ T → ℝ) (label : D → B) (M : ℝ)
    (x : B → ℝ) (w : K → ℝ) : Prop :=
  let a := ∑ k, w k • v k
  (∀ k, 0 ≤ w k) ∧ (∀ i, |a (.inl i)| ≤ M * x (label i)) ∧
    (∀ j, 0 ≤ a (.inr j))

omit [Fintype I] in
theorem image (P : (I → ℝ) →ₗ[ℝ] (Z → ℝ)) (v : K → I → ℝ)
    (unit : ∀ k, P (v k) = 1) (z : Z) (w : K → ℝ) :
    P (∑ k, w k • v k) z = ∑ k, w k := by
  rw [map_sum]
  simp only [map_smul, unit, sum_apply, Pi.smul_apply, Pi.one_apply, smul_eq_mul, mul_one]

/-- On the cube zero is feasible, and one fixed reading supplies a finite bound.
    Any specified reject has objective zero throughout its feasible fiber. -/
theorem gate (P : (D ⊕ T → ℝ) →ₗ[ℝ] (Z → ℝ)) (a : F → D ⊕ T → ℝ)
    (label : D → B) (x : F → B → ℝ) (y : Z → B → ℝ) (z₀ : Z)
    (pay : ∀ f, P (a f) = 1) (pos : ∀ f j, 0 ≤ a f (.inr j))
    (bits : ∀ f i, x f i = 0 ∨ x f i = 1)
    (supp : ∀ f i, x f (label i) = 0 → a f (.inl i) = 0)
    (col : Z → D → ℝ)
    (major : ∀ z u, (∀ j, 0 ≤ u (Sum.inr j)) →
      P u z ≤ ∑ i, col z i * u (.inl i))
    (miss : ∀ z i, y z (label i) = 0 ∨ col z i = 0) :
    ∃ (L : Type) (_ : Fintype L) (v : L → D ⊕ T → ℝ) (M : ℝ),
      0 < M ∧ Fintype.card L + 2*Fintype.card D + Fintype.card T ≤
        3*(Fintype.card D + Fintype.card T) ∧
      (∀ f, ∃ w, feasible v label M (x f) w ∧ (∑ k, w k) = 1) ∧
      (∀ z w, feasible v label M (y z) w → (∑ k, w k) = 0) ∧
      (∀ b : B → ℝ, (∀ i, 0 ≤ b i ∧ b i ≤ 1) →
        feasible v label M b 0 ∧
        ∀ w, feasible v label M b w → (∑ k, w k) ≤ ∑ i, |col z₀ i| * M) := by
  obtain ⟨L, fi, v, hcard, unit, useA⟩ := enclose P a z₀ pay
  let M := 1 + ∑ f, ∑ i, |a f (.inl i)|
  have ge (f : F) (i : D) : |a f (.inl i)| ≤ M := by
    have h₁ : |a f (.inl i)| ≤ ∑ i, |a f (.inl i)| :=
      single_le_sum (f := fun i => |a f (.inl i)|) (fun _ _ => abs_nonneg _) (mem_univ _)
    have h₂ : (∑ i, |a f (.inl i)|) ≤ ∑ f, ∑ i, |a f (.inl i)| :=
      single_le_sum (f := fun f => ∑ i, |a f (.inl i)|)
        (fun _ _ => sum_nonneg fun _ _ => abs_nonneg _) (mem_univ _)
    exact h₁.trans (h₂.trans (le_add_of_nonneg_left zero_le_one))
  have mp : 0 < M := add_pos_of_pos_of_nonneg zero_lt_one
    (sum_nonneg fun _ _ => sum_nonneg fun _ _ => abs_nonneg _)
  refine ⟨L, fi, v, M, mp, ?_, ?_, ?_, ?_⟩
  · rw [Fintype.card_sum] at hcard
    omega
  · intro f
    obtain ⟨w, nn, total, rep⟩ := useA f
    refine ⟨w, ?_, total⟩
    unfold feasible
    rw [rep]
    refine ⟨nn, fun i => ?_, pos f⟩
    rcases bits f (label i) with e | e
    · simp [e, supp f i e]
    · simpa [e] using ge f i
  · intro z w hw
    obtain ⟨hn, hi, hj⟩ := hw
    apply le_antisymm _ (sum_nonneg fun k _ => hn k)
    rw [← image P v unit z w]
    apply (major z _ hj).trans
    exact sum_nonpos fun i _ => by
      rcases miss z i with e|e
      · have cap := hi i
        rw [e, mul_zero, abs_nonpos_iff] at cap
        rw [cap, mul_zero]
      · rw [e, zero_mul]
  · intro b box
    constructor
    · simp only [feasible, Pi.zero_apply, zero_smul, sum_const_zero]
      exact ⟨fun _ => le_rfl, fun i => by
        simpa using mul_nonneg mp.le (box (label i)).1, fun _ => le_rfl⟩
    · intro w hw
      obtain ⟨_, hi, hj⟩ := hw
      rw [← image P v unit z₀ w]
      apply (major z₀ _ hj).trans
      apply sum_le_sum
      intro i _
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left
        ((hi i).trans (mul_le_of_le_one_right mp.le (box (label i)).2)) (abs_nonneg _)

#print axioms enclose
#print axioms gate
end Shrink
