import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RegisterColumns
open Finset

/-- If each column in a subspace can be put at *each* column position
    of the same matrix subspace, the dimensions multiply. -/
theorem columns {X Y : Type} [Fintype X] [Fintype Y] [DecidableEq Y]
    (A : Submodule ℝ (X → ℝ)) (S : Submodule ℝ (Y → X → ℝ))
    (place : ∀ x ∈ A, ∀ j : Y, (fun k => if k = j then x else 0) ∈ S) :
    Fintype.card Y * Module.finrank ℝ A ≤ Module.finrank ℝ S := by
  have inside (f : Y → A) : (fun j => (f j).val) ∈ S := by
    have eq : (fun j => (f j).val) =
        ∑ j : Y, (fun k => if k = j then (f j).val else (0 : X → ℝ)) := by
      funext k
      simp [Finset.sum_apply]
    rw [eq]
    exact S.sum_mem (fun j _ => place _ (f j).property j)
  let g : (Y → A) →ₗ[ℝ] S :=
    { toFun := fun f => ⟨_, inside f⟩
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective g := by
    intro f h e
    exact funext (fun j => Subtype.ext (congrFun (congrArg Subtype.val e) j))
  have r := LinearMap.finrank_le_finrank_of_injective inj
  simpa only [Module.finrank_pi_fintype, sum_const, card_univ, smul_eq_mul] using r

/-- A whole power of the alphabet is saved even after the support list.
    h is the free dimension, s the paid positions, r the query dimension. -/
theorem exponent {u v h s r : ℕ} (hu : 0 < u) (hv : 0 < v)
    (free : 4 * h ≤ u * v) (paid : 4 * s ≤ u) (fits : v * r ≤ h + s) :
    s + r + 1 ≤ u := by
  have sr : 2 * r ≤ u := by
    have hs : s ≤ s * v := Nat.le_mul_of_pos_right s hv
    have mul : 4 * s * v ≤ u * v := Nat.mul_le_mul_right _ paid
    have bound : 2 * r * v ≤ u * v := by nlinarith
    exact Nat.le_of_mul_le_mul_right bound hv
  omega


/-- Worst split in (16). T encodes the target without a square root.
    The second-stage guarantee is needed only for small first savings. -/
theorem twoSteps (u b s d T : ℝ) (hb : 0 < b) (hu : 0 < u)
    (hs : 0 ≤ s) (hd : 0 ≤ d) (scale : u ≤ T) (cap : T ≤ u^2)
    (size : T^2 * b = u^3)
    (step : 4 * s ≤ u^2 → u^3 ≤ 16 * b * (u + 4 * s) * d) :
    T ≤ 32 * (s + d) := by
  by_contra! h
  have st := step (by linarith)
  have ht : 0 < T := hu.trans_le scale
  have pos : 0 < 16 * b * (u + 4 * s) := by positivity
  have small := mul_lt_mul_of_pos_left (show d < T / 32 by linarith) pos
  have cut := mul_lt_mul_of_pos_right (show u + 4*s < 2*T by linarith)
    (show 0 < b * T by positivity)
  linarith

#print axioms columns
#print axioms exponent
#print axioms twoSteps
end RegisterColumns
