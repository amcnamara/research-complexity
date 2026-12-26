import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Projections at a short list of nodes split off a Cartesian factor.
The normalized rank-one correlation bound survives any such projections
on the two sides, even for factors depending on all remaining coordinates.
The last theorem passes from characters to the whole label.
-/
namespace Projection
open Finset
noncomputable section

section Evaluation
variable {K I J : Type} [Field K] [Fintype I] [Fintype J]
variable [DecidableEq I] [DecidableEq J]

/-- I is the list being tested. J completes it to the degree cutoff.
    Take N = card I + card J, distinct nodes possible as soon as |K| ≥ N. -/
def splitNodes (p : I ⊕ J → K) (hp : Function.Injective p) :
    Polynomial.degreeLT K #(univ : Finset (I ⊕ J)) ≃ (J → K) × (I → K) :=
  (Lagrange.funEquivDegreeLT (s := univ) hp.injOn).toEquiv.trans
    (((Equiv.subtypeUnivEquiv (fun i : I ⊕ J => mem_univ i)).arrowCongr
      (Equiv.refl K)).trans ((Equiv.sumArrowEquivProdArrow I J K).trans (Equiv.prodComm _ _)))

theorem testedValues (p : I ⊕ J → K) (hp : Function.Injective p)
    (f : Polynomial.degreeLT K #(univ : Finset (I ⊕ J))) (i : I) :
    (splitNodes p hp f).2 i = f.val.eval (p (.inl i)) := rfl

theorem evaluationFiber (p : I ⊕ J → K) (hp : Function.Injective p)
    (u : J → K) (v : I → K) (i : I) :
    ((splitNodes p hp).symm (u,v)).val.eval (p (.inl i)) = v i := by
  rw [← testedValues p hp, Equiv.apply_symm_apply]

end Evaluation

section Correlation
variable {X Y A B C D : Type}
variable [Fintype X] [Fintype Y] [Fintype A] [Fintype B] [Fintype C] [Fintype D]

def corr (u : X → ℝ) (v : Y → ℝ) (R : X → Y → ℝ) :=
  ∑ x, ∑ y, u x * v y * R x y

theorem slices (e : X ≃ C × A) (f : Y ≃ D × B)
    (u : X → ℝ) (v : Y → ℝ) (R : A → B → ℝ) :
    corr u v (fun x y => R (e x).2 (f y).2) =
    ∑ c, ∑ d, corr (fun a => u (e.symm (c,a))) (fun b => v (f.symm (d,b))) R := by
  unfold corr
  rw [← e.symm.sum_comp, Fintype.sum_prod_type]
  refine sum_congr rfl fun c _ => ?_
  rw [sum_comm (s := univ) (t := univ) (f := fun d a =>
    ∑ b, u (e.symm (c,a)) * v (f.symm (d,b)) * R a b)]
  refine sum_congr rfl fun a _ => ?_
  rw [← f.symm.sum_comp, Fintype.sum_prod_type]
  simp

/-- A bound on the short words gives the very same normalized bound on full inputs. -/
theorem transfer (e : X ≃ C × A) (f : Y ≃ D × B) (R : A → B → ℝ) (τ : ℝ)
    (short : ∀ (u : A → ℝ) (v : B → ℝ), (∀ a, |u a| ≤ 1) → (∀ b, |v b| ≤ 1) →
      |corr u v R| ≤ τ * Fintype.card A * Fintype.card B)
    (u : X → ℝ) (v : Y → ℝ) (hu : ∀ x, |u x| ≤ 1) (hv : ∀ y, |v y| ≤ 1) :
    |corr u v (fun x y => R (e x).2 (f y).2)| ≤ τ * Fintype.card X * Fintype.card Y := by
  rw [slices]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _c : C, ∑ _d : D, τ * Fintype.card A * Fintype.card B := by
      refine sum_le_sum fun c _ => (abs_sum_le_sum_abs _ _).trans ?_
      refine sum_le_sum fun d _ => short _ _ (fun _ => hu _) (fun _ => hv _)
    _ = _ := by
      rw [Fintype.card_congr e, Fintype.card_congr f]
      simp only [sum_const, card_univ, nsmul_eq_mul, Fintype.card_prod, Nat.cast_mul]
      ring

end Correlation

/-- First multiply on the logical cube. Only a pointwise expansion on
    physical inputs is needed here. The pulled-back signs can coincide. -/
theorem wholeLabel {W T : Type} [Fintype W] [Fintype T]
    (M H a : W → ℝ) (sign : T → W → ℝ) (coeff bound : T → ℝ)
    (valid : ∀ w, M w * a w = M w)
    (expansion : ∀ w, H w * a w = ∑ t, coeff t * sign t w)
    (test : ∀ t, |∑ w, M w * sign t w| ≤ bound t) :
    |∑ w, M w * H w| ≤ ∑ t, |coeff t| * bound t := by
  have h (w : W) : M w * H w = ∑ t, coeff t * (M w * sign t w) := by
    calc
      _ = M w * (H w * a w) := by rw [mul_comm (H w), ← mul_assoc, valid]
      _ = _ := by
        rw [expansion, mul_sum]
        exact sum_congr rfl fun t _ => mul_left_comm _ _ _
  simp_rw [h]
  rw [sum_comm]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun t _ => ?_)
  rw [← mul_sum, abs_mul]
  exact mul_le_mul_of_nonneg_left (test t) (abs_nonneg _)

#print axioms testedValues
#print axioms evaluationFiber
#print axioms slices
#print axioms transfer
#print axioms wholeLabel
end
end Projection
