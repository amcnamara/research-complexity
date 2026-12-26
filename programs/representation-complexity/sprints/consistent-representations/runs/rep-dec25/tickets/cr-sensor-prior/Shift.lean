import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Exact cancellation of unknown light over a complete set of shifts.
   Instantiate G with a finite cyclic group, c with a window indicator,
   bin with any labeling and v with site intensities. -/
namespace SceneShift

open Finset

variable {G I : Type*} [AddCommGroup G] [Fintype G] [Fintype I]

noncomputable def light (bin : I → G) (v : I → ℝ) (c : G → ℝ) (j : G) : ℝ :=
  ∑ i, c (bin i - j) * v i

theorem total (bin : I → G) (v : I → ℝ) (c : G → ℝ) :
    ∑ j, light bin v c j = (∑ z, c z) * ∑ i, v i := by
  unfold light
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [← sum_mul]
  have he : (∑ j, c (bin i - j)) = ∑ z, c z :=
    (Equiv.subLeft (bin i)).sum_comp c
  rw [he]

theorem decode (bin : I → G) (v : I → ℝ) (c d : G → ℝ) (u : ℝ)
    (hG : (Fintype.card G : ℝ) ≠ 0) (hc : ∑ z, c z ≠ 0) :
    (∑ j, light bin v c j) / (∑ z, c z) = ∑ i, v i ∧
    (∑ j, (u + light bin v d j)) / (Fintype.card G : ℝ) -
      (∑ z, d z) / (∑ z, c z) * ((∑ j, light bin v c j) / (Fintype.card G : ℝ)) = u := by
  rw [total, sum_add_distrib, total, sum_const, card_univ, nsmul_eq_mul]
  constructor
  · exact mul_div_cancel_left₀ _ hc
  · field_simp
    ring

#print axioms total
#print axioms decode

end SceneShift
