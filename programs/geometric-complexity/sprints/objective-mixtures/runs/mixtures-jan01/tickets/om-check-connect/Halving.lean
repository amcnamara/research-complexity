import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The two rank losses in one bank of the signed grouping test. -/
namespace ConnectReview
open Module LinearMap Submodule

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
  [AddCommGroup W] [Module ℝ W]

/-- A linear constraint on the parameters costs at most the dimension
    of any space containing its residuals. This handles a nonzero kernel
    of the observations, or setting aside the over-observed groups. -/
theorem residual (A : Submodule ℝ V) (f : V →ₗ[ℝ] W) (D : Submodule ℝ W)
    [FiniteDimensional ℝ D] (h : ∀ x ∈ A, f x ∈ D) :
    finrank ℝ A ≤ finrank ℝ D + finrank ℝ (A ⊓ ker f : Submodule ℝ V) := by
  have hdim := (f ∘ₗ A.subtype).finrank_range_add_finrank_ker
  rw [← finrank_map_subtype_eq A (ker (f ∘ₗ A.subtype)),
    ker_comp, map_comap_eq, range_subtype] at hdim
  have hi : range (f ∘ₗ A.subtype) ≤ D := by
    rintro _ ⟨x, rfl⟩
    exact h x x.property
  exact hdim.symm.le.trans (Nat.add_le_add_right (finrank_mono hi) _)

/-- On the surviving parameter space A a whole fresh round reads out
    every remaining row with a sign. D is that readout and P is prescribed
    by the already observed signs. Opposite outcomes share only zero. -/
theorem oppositeRound (A : Submodule ℝ V) (D P : V →ₗ[ℝ] W)
    (detect : ∀ x ∈ A, D x = 0 → x = 0) :
    finrank ℝ (A ⊓ ker (D - P) : Submodule ℝ V) +
    finrank ℝ (A ⊓ ker (D + P) : Submodule ℝ V) ≤ finrank ℝ A := by
  let B := A ⊓ ker (D - P)
  let C := A ⊓ ker (D + P)
  have h : Disjoint B C := by
    apply disjoint_def.mpr
    intro x hx hy
    have h₁ := sub_eq_zero.mp (show D x - P x = 0 from hx.2)
    have h₂ : D x + P x = 0 := hy.2
    rw [← h₁, ← two_smul ℝ] at h₂
    exact detect x hx.1 ((smul_eq_zero.mp h₂).resolve_left two_ne_zero)
  have hn := finrank_sup_add_finrank_inf_eq B C
  rw [h.eq_bot, finrank_bot, add_zero] at hn
  exact hn.symm.le.trans (finrank_mono (sup_le inf_le_left inf_le_left))

/-- Conditional sum over all outcomes of the next round. The permutation
    reverses all fresh signs and fixes everything seen previously. -/
theorem halfSum {ι : Type*} [Fintype ι] (flip : Equiv.Perm ι) (A : Submodule ℝ V)
    (P : V →ₗ[ℝ] W) (D : ι → V →ₗ[ℝ] W) (hop : ∀ i, D (flip i) = -D i)
    (detect : ∀ i x, x ∈ A → D i x = 0 → x = 0) :
    2 * ∑ i, finrank ℝ (A ⊓ ker (D i - P) : Submodule ℝ V) ≤
      Fintype.card ι * finrank ℝ A := by
  let d (i : ι) := finrank ℝ (A ⊓ ker (D i - P) : Submodule ℝ V)
  have pair (i : ι) : d i + d (flip i) ≤ finrank ℝ A := by
    have hk : ker (D (flip i) - P) = ker (D i + P) := by
      ext x
      simp only [mem_ker, hop, sub_apply, neg_apply, add_apply, sub_eq_add_neg,
        ← neg_add, neg_eq_zero]
    dsimp only [d]
    rw [hk]
    exact oppositeRound A _ _ (detect i)
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => pair i)
  rw [Finset.sum_add_distrib, Equiv.sum_comp flip d, ← two_mul, Finset.sum_const,
    Finset.card_univ, smul_eq_mul] at h
  exact h

#print axioms residual
#print axioms oppositeRound
#print axioms halfSum

end ConnectReview
