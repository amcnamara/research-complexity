import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace BatchTransfer

variable {S T U V X Y M : Type} [Fintype S] [Fintype T] [Fintype U]
  [Fintype V] [Fintype M]

def Kernel (f : S → M → ℝ) : Prop :=
  ∀ s, (∀ m, 0 ≤ f s m) ∧ ∑ m, f s m = 1

/-- Every randomized m-coloring of the target can be reproduced on
    the auxiliary. A single rule works for all input rows. -/
def Lifts (A : X → S → ℝ) (B : X → T → ℝ) (M : Type) [Fintype M] : Prop :=
  ∀ f : T → M → ℝ, Kernel f → ∃ h : S → M → ℝ, Kernel h ∧
    ∀ x m, ∑ s, A x s * h s m = ∑ t, B x t * f t m

def tensor (A : X → S → ℝ) (C : Y → U → ℝ) (x : X × Y) (s : S × U) :=
  A x.1 s.1 * C x.2 s.2

theorem product {A : X → S → ℝ} {B : X → T → ℝ}
    {C : Y → U → ℝ} {D : Y → V → ℝ}
    (ab : Lifts A B M) (cd : Lifts C D M) :
    Lifts (tensor A C) (tensor B D) M := by
  classical
  intro f hf
  choose g hg eg using fun t : T =>
    cd (fun v m => f (t,v) m) (fun v => hf (t,v))
  choose h hh eh using fun u : U =>
    ab (fun t m => g t u m) (fun t => hg t u)
  refine ⟨fun su m => h su.2 su.1 m, fun su => hh su.2 su.1, ?_⟩
  intro xy m
  simp only [Fintype.sum_prod_type, tensor]
  rw [Finset.sum_comm]
  calc
    _ = ∑ u, C xy.2 u * ∑ t, B xy.1 t * g t u m := by
      apply Finset.sum_congr rfl
      intro u _
      rw [← eh u xy.1 m, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro s _
      exact (congrArg (fun a => a * h u s m) (mul_comm _ _)).trans (mul_assoc _ _ _)
    _ = ∑ t, B xy.1 t * ∑ v, D xy.2 v * f (t,v) m := by
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro t _
      rw [← Finset.mul_sum, ← eg t xy.2 m, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro u _
      exact mul_left_comm _ _ _
    _ = _ := by simp only [Finset.mul_sum, mul_assoc]

#print axioms product
end BatchTransfer
