import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Finset Module
namespace AccuracyReview
noncomputable section
abbrev V (I : Type*) [Fintype I] := EuclideanSpace ℝ I
variable {I : Type*} [Fintype I]

private lemma coordinates (v : V I) : ∑ i, (v i)^2 = ‖v‖^2 := by
  simp only [PiLp.norm_sq_eq_of_L2, Real.norm_eq_abs, sq_abs]

/-- An asymmetric perturbed identity bound. The diagonal only needs a lower
bound. No estimate on the norm of the full error matrix is assumed. -/
theorem diagonal (S : Submodule ℝ (V I)) (v : I → S) (h ε : ℝ)
    (dim : (finrank ℝ S : ℝ) ≤ h) (pos : 0 < ε)
    (diag : ∀ i, ε ≤ (v i).val i)
    (off : ∀ i j, i ≠ j → (h+1) * ((v i).val j)^2 ≤ ε^2) :
    (Fintype.card I : ℝ) ≤ h^2 := by
  classical
  let B := stdOrthonormalBasis ℝ S
  let M : ℝ := Fintype.card I
  let w (i : I) := ∑ j, ((B j).val i)^2
  have hw (i : I) : 0 ≤ w i := sum_nonneg fun j _ => sq_nonneg _
  have hh : 0 ≤ h := le_trans (Nat.cast_nonneg _) dim
  have total : ∑ i, w i = (finrank ℝ S : ℝ) := by
    unfold w
    rw [sum_comm]
    calc
      _ = ∑ _j : Fin (finrank ℝ S), (1 : ℝ) := by
        apply sum_congr rfl
        intro j _
        have hu : ‖(B j).val‖ = 1 := B.norm_eq_one j
        rw [coordinates, hu, one_pow]
      _ = _ := by simp
  have each (i : I) : h+1 ≤ (h+M) * w i := by
    let d := (v i).val i
    have hd : ε ≤ d := diag i
    have ed : ε^2 ≤ d^2 := by nlinarith
    have upper : (h+1) * ‖v i‖^2 ≤ (h+M) * d^2 := by
      change (h+1) * ‖(v i).val‖^2 ≤ _
      rw [← coordinates, mul_sum]
      calc
        _ ≤ ∑ j, (d^2 + if i = j then h * d^2 else 0) := by
          refine sum_le_sum fun j _ => ?_
          split
          · next eq => subst j; change (h+1) * d^2 ≤ _; exact le_of_eq (by ring)
          · next ne => rw [add_zero]; exact (off i j ne).trans ed
        _ = _ := by simp [sum_add_distrib, M]; ring
    have expand : (∑ j, (B.repr (v i) j) * (B j).val i) = d := by
      let F : S →ₗ[ℝ] ℝ := (EuclideanSpace.projₗ i).comp S.subtype
      have eq := congrArg F (B.sum_repr (v i))
      rw [map_sum] at eq
      simp only [map_smul, smul_eq_mul] at eq
      exact eq
    have lower := sum_mul_sq_le_sq_mul_sq univ (B.repr (v i)) (fun j => (B j).val i)
    rw [expand, coordinates, LinearIsometryEquiv.norm_map] at lower
    apply le_of_mul_le_mul_right _ (pow_pos (pos.trans_le hd) 2)
    calc
      (h+1) * d^2 ≤ (h+1) * (‖v i‖^2 * w i) :=
        mul_le_mul_of_nonneg_left lower (by linarith)
      _ ≤ (h+M) * w i * d^2 := by
        rw [← mul_assoc, mul_right_comm (h+M)]
        exact mul_le_mul_of_nonneg_right upper (hw i)
  have all := sum_le_sum (s := univ) (fun i _ => each i)
  rw [← mul_sum, total, sum_const, card_univ, nsmul_eq_mul] at all
  have hm : 0 ≤ M := Nat.cast_nonneg _
  have result := all.trans (mul_le_mul_of_nonneg_left dim (add_nonneg hh hm))
  change M * (h+1) ≤ _ at result
  change M ≤ _
  linarith

/-- Each residual column uses the same row functions and three fixed
quadratic coordinates. The entries of the factors can be arbitrary reals
provided that each diagonal sum is nonnegative. -/
theorem commonSet {u : ℕ} (a : I → ℝ) (f g : Fin u → I → ℝ) (ε : ℝ)
    (pos : 0 < ε)
    (nn : ∀ i, 0 ≤ ∑ k, f k i * g k i)
    (good : ∀ i j, i ≠ j →
      |(∑ k, f k j * g k i) - (a j - a i)^2 + ε| ≤ ε / Real.sqrt ((u : ℝ)+4)) :
    Fintype.card I ≤ (u+3)^2 := by
  classical
  let h := (u : ℝ)+3
  let lift (x : I → ℝ) : V I := (WithLp.equiv 2 (I → ℝ)).symm x
  let X : Fin u ⊕ Fin 3 → V I :=
    Sum.elim (fun k => lift (f k)) ![lift (fun _ => 1), lift a, lift (fun j => a j ^ 2)]
  let Y (i : I) : Fin u ⊕ Fin 3 → ℝ :=
    Sum.elim (fun k => g k i) ![ε - a i ^ 2, 2 * a i, -1]
  let S := Submodule.span ℝ (Set.range X)
  have dim : (finrank ℝ S : ℝ) ≤ h := by
    have d : finrank ℝ S ≤ Fintype.card (Fin u ⊕ Fin 3) := finrank_range_le_card X
    simp only [Fintype.card_sum, Fintype.card_fin] at d
    unfold h
    exact_mod_cast d
  let v (i : I) : S := ⟨∑ k, Y i k • X k, S.sum_mem fun k _ =>
    S.smul_mem _ (Submodule.subset_span (Set.mem_range_self k))⟩
  have entry (i j : I) : (v i).val j = (∑ k, f k j * g k i) - (a j - a i)^2 + ε := by
    change (EuclideanSpace.projₗ (𝕜 := ℝ) j) (∑ k, Y i k • X k) = _
    rw [map_sum, Fintype.sum_sum_type]
    simp only [map_smul, smul_eq_mul, Fin.sum_univ_succ, Finset.univ_eq_empty,
      sum_empty, X, Y, Sum.elim_inl, Sum.elim_inr]
    change (∑ k, g k i * f k j) + ((ε-a i^2)*1 + (2*a i*a j + (-1*a j^2 + 0))) = _
    simp_rw [mul_comm (g _ i) (f _ j)]
    ring
  have diag (i : I) : ε ≤ (v i).val i := by
    rw [entry, sub_self, zero_pow (by decide : 2 ≠ 0), sub_zero]
    exact le_add_of_nonneg_left (nn i)
  have off (i j : I) (ne : i ≠ j) : (h+1) * ((v i).val j)^2 ≤ ε^2 := by
    have hp : 0 < (u : ℝ) + 4 := by positivity
    have he := good i j ne
    have hs := (sq_le_sq₀ (abs_nonneg _) ((abs_nonneg _).trans he)).mpr he
    rw [sq_abs, div_pow, Real.sq_sqrt hp.le, le_div_iff₀ hp] at hs
    rw [entry, show h+1 = (u : ℝ)+4 by unfold h; ring, mul_comm]
    exact hs
  have final := diagonal S v h ε dim pos diag off
  unfold h at final
  exact_mod_cast final

#print axioms diagonal
#print axioms commonSet
end
end AccuracyReview
