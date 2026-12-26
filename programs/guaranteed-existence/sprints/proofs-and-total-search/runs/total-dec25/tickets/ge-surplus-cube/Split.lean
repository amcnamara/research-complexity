import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Splitting the singleton corrections on a finite set of holes. -/
noncomputable section
namespace SurplusSplit
open Finset

variable {ι : Type*} [Fintype ι] (w : ι → ι → ℝ)

def degree (s : ι) := ∑ t, w s t

def split (s t : ι) : ℝ :=
  w s t / 2 + (degree w t - degree w s) / (2 * (Fintype.card ι : ℝ))

theorem pair (symm : ∀ s t, w s t = w t s) (s t : ι) :
    split w s t + split w t s = w s t := by
  unfold split
  rw [symm t s]
  ring

theorem balanced (hn : (Fintype.card ι : ℝ) ≠ 0) (s : ι) :
    ∑ t, split w s t = (∑ t, degree w t) / (2 * (Fintype.card ι : ℝ)) := by
  simp only [split, sum_add_distrib, ← sum_div, sum_sub_distrib, sum_const,
    card_univ, nsmul_eq_mul]
  change degree w s / 2 + _ = _
  field_simp
  ring

theorem internal (symm : ∀ s t, w s t = w t s) (S : Finset ι) :
    ∑ s ∈ S, ∑ t ∈ S, split w s t = (∑ s ∈ S, ∑ t ∈ S, w s t) / 2 := by
  have h : (∑ s ∈ S, ∑ t ∈ S, (split w s t + split w t s)) =
      ∑ s ∈ S, ∑ t ∈ S, w s t := by
    simp only [pair w symm]
  simp only [sum_add_distrib] at h
  have hs : (∑ s ∈ S, ∑ t ∈ S, split w t s) = ∑ t ∈ S, ∑ s ∈ S, split w t s :=
    sum_comm
  rw [hs] at h
  rw [← h]
  ring

theorem crossing [DecidableEq ι] (hn : (Fintype.card ι : ℝ) ≠ 0)
    (symm : ∀ s t, w s t = w t s) (S : Finset ι) :
    (∑ s ∈ S, ∑ t ∈ Sᶜ, split w s t) =
      (S.card : ℝ) * ((∑ t, degree w t) / (2 * (Fintype.card ι : ℝ))) -
      (∑ s ∈ S, ∑ t ∈ S, w s t) / 2 := by
  apply eq_sub_iff_add_eq.mpr
  rw [← internal w symm S, add_comm, ← sum_add_distrib]
  simp_rw [sum_add_sum_compl, balanced w hn]
  rw [sum_const, nsmul_eq_mul]

#print axioms pair
#print axioms balanced
#print axioms crossing

end SurplusSplit
