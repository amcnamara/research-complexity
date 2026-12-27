import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic

/-!
One constant column suffices even when maps are repeated, have different
fibers, or fail to be onto. This is an ordinary real factorization.
-/

namespace HammingCheck
open Finset

variable {V : Type} [Fintype V] [DecidableEq V]

private noncomputable def ind (x a : V) : ℝ := if x = a then 1 else 0

private theorem centered (z x y : V) :
    (Fintype.card V : ℝ)⁻¹ + ∑ a : {a : V // a ≠ z},
      (ind x a - (Fintype.card V : ℝ)⁻¹) * (ind y a - ind y z) = ind x y := by
  let r := (Fintype.card V : ℝ)⁻¹
  let f (a : V) := ind x a - r
  let h (a : V) := f a * (ind y a - ind y z)
  have split : (∑ a : {a : V // a ≠ z}, h a) = ∑ a, h a := by
    calc
      _ = ∑ a ∈ univ.erase z, h a :=
        (Finset.sum_subtype (p := fun a => a ≠ z) (univ.erase z) (by simp) h).symm
      _ = ∑ a, h a := by
        have hz : h z = 0 := by simp [h]
        simpa only [hz, zero_add] using add_sum_erase univ h (mem_univ z)
  have m : ∑ a, f a = 0 := by
    letI : Nonempty V := ⟨z⟩
    have hn : (Fintype.card V : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
    dsimp [f]
    rw [sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
    simp [ind, r, hn]
  change r + ∑ a : {a : V // a ≠ z}, h a = ind x y
  rw [split]
  dsimp only [h]
  simp_rw [mul_sub]
  rw [sum_sub_distrib, ← sum_mul, m, zero_mul, sub_zero]
  have hit : ∑ a, f a * ind y a = f y := by
    simp [ind, mul_ite]
  rw [hit]
  simp [f]

/-- Weighted collision tables on arbitrary row and column sets. -/
theorem collision_rank {I X Y : Type} [Fintype I] [Fintype Y]
    (z : V) (l : I → X → V) (r : I → Y → V) (w : I → ℝ)
    (C : Matrix X Y ℝ)
    (hc : ∀ x y, C x y = ∑ i, w i * (if l i x = r i y then 1 else 0)) :
    C.rank ≤ 1 + (Fintype.card V - 1) * Fintype.card I := by
  let A := {a : V // a ≠ z}
  let d := (Fintype.card V : ℝ)⁻¹
  let U : Matrix X (Option (I × A)) ℝ := Matrix.of fun x t =>
    match t with
    | none => ∑ i, w i * d
    | some (i, a) => w i * (ind (l i x) a - d)
  let W : Matrix (Option (I × A)) Y ℝ := Matrix.of fun t y =>
    match t with
    | none => 1
    | some (i, a) => ind (r i y) a - ind (r i y) z
  have fac : C = U * W := by
    ext x y
    rw [hc, Matrix.mul_apply, Fintype.sum_option, Fintype.sum_prod_type]
    simp only [U, W, Matrix.of_apply, mul_one]
    rw [← sum_add_distrib]
    refine sum_congr rfl fun i _ => ?_
    simp_rw [mul_assoc, ← mul_sum, ← mul_add]
    exact congrArg (fun a => w i * a) (centered z (l i x) (r i y)).symm
  rw [fac]
  apply (Matrix.rank_mul_le_left U W).trans
  apply U.rank_le_card_width.trans
  have ha : Fintype.card A = Fintype.card V - 1 := by
    simp [A, Fintype.card_subtype_compl]
  rw [Fintype.card_option, Fintype.card_prod, ha, Nat.mul_comm, Nat.add_comm]

#print axioms collision_rank
end HammingCheck
