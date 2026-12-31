import Mathlib.Algebra.MvPolynomial.CommRing
import Mathlib.RingTheory.MvPolynomial.Basic
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Real.Basic

/-! Count the grid points in a quadratic image, with arbitrary real parameters. -/
open MvPolynomial Finset
noncomputable section
namespace SimultaneousQueries

variable {u d K : ℕ}

def separator (P : Fin u → MvPolynomial (Fin d) ℝ) (a : Fin u → Fin K) : MvPolynomial (Fin d) ℝ :=
  ∏ i : Fin u, ∏ j ∈ univ.erase (a i), (P i - (C (j.val : ℝ) : MvPolynomial (Fin d) ℝ))

lemma degree (P : Fin u → MvPolynomial (Fin d) ℝ) (hp : ∀ i, (P i).totalDegree ≤ 2)
    (a : Fin u → Fin K) :
    separator P a ∈ restrictDegree (Fin d) ℝ (u * (K * 2)) := by
  apply restrictTotalDegree_le_restrictDegree
  rw [mem_restrictTotalDegree]
  unfold separator
  refine (totalDegree_finset_prod _ _).trans ?_
  calc
    _ ≤ ∑ _i : Fin u, K * 2 := by
      apply sum_le_sum
      intro i _
      refine (totalDegree_finset_prod _ _).trans ?_
      calc
        _ ≤ ∑ _j ∈ univ.erase (a i), 2 := by
          apply sum_le_sum
          intro j _
          exact (totalDegree_sub_C_le _ _).trans (hp i)
        _ ≤ K * 2 := by
          rw [sum_const, smul_eq_mul]
          exact Nat.mul_le_mul_right _ (by simp)
    _ = _ := by simp

lemma separation (P : Fin u → MvPolynomial (Fin d) ℝ) (a b : Fin u → Fin K)
    (x : Fin d → ℝ) (h : ∀ i, aeval x (P i) = ((b i).val : ℝ)) :
    aeval x (separator P a) ≠ 0 ↔ a = b := by
  simp only [separator, map_prod, map_sub, h, aeval_C, Algebra.id.map_eq_id, RingHom.id_apply,
    prod_ne_zero_iff, mem_univ, mem_erase, sub_ne_zero, Nat.cast_inj, Fin.val_inj]
  constructor
  · intro ha
    funext i
    by_contra hn
    exact ha i trivial (b i) ⟨Ne.symm hn, trivial⟩ rfl
  · rintro rfl i _ j hj eq
    exact hj.1 (Fin.ext (Nat.cast_injective (R := ℝ) eq.symm))

lemma boxBound (d D : ℕ) :
    Module.finrank ℝ (restrictDegree (Fin d) ℝ D) ≤ (D+1)^d := by
  classical
  let W := {f : Fin d →₀ ℕ | ∀ i, f i ≤ D}
  let inc (w : W) : Fin d → Fin (D+1) := fun i => ⟨w.val i, Nat.lt_succ_of_le (w.property i)⟩
  have hi : Function.Injective inc := by
    intro v w he
    apply Subtype.ext
    ext i
    exact congrArg Fin.val (congrFun he i)
  letI : Fintype W := Fintype.ofInjective inc hi
  have H : Module.finrank ℝ (restrictDegree (Fin d) ℝ D) = Fintype.card W :=
    Module.finrank_eq_card_basis (basisRestrictSupport ℝ W)
  rw [H]
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective inc hi

lemma separated {A W : Type} [Fintype A] [AddCommGroup W] [Module ℝ W] (v : A → W)
    (f : A → W →ₗ[ℝ] ℝ) (h : ∀ i j, f j (v i) ≠ 0 ↔ i = j) :
    LinearIndependent ℝ v := by
  classical
  apply Fintype.linearIndependent_iff.mpr
  intro c hc j
  have hh := congrArg (f j) hc
  rw [map_sum, map_zero, sum_eq_single j] at hh
  · rw [map_smul, smul_eq_mul] at hh
    exact (mul_eq_zero.mp hh).resolve_right ((h j j).mpr rfl)
  · intro i _ hn
    rw [map_smul, not_not.mp (mt (h i j).mp hn), smul_zero]
  · simp

theorem gridImage {A : Type} [Fintype A] (P : Fin u → MvPolynomial (Fin d) ℝ)
    (hp : ∀ i, (P i).totalDegree ≤ 2) (g : A → Fin u → Fin K) (hg : Function.Injective g)
    (x : A → Fin d → ℝ) (hx : ∀ j i, aeval (x j) (P i) = ((g j i).val : ℝ)) :
    Fintype.card A ≤ (u * (K * 2) + 1)^d := by
  classical
  let V := restrictDegree (Fin d) ℝ (u * (K * 2))
  let v (j : A) : V := ⟨separator P (g j), degree P hp (g j)⟩
  have hli : LinearIndependent ℝ v := by
    apply separated v (fun j => (aeval (x j)).toLinearMap.comp V.subtype)
    intro i j
    exact (separation P (g i) (g j) (x j) (hx j)).trans hg.eq_iff
  exact hli.fintype_card_le_finrank.trans (boxBound _ _)

#print axioms gridImage
end SimultaneousQueries
