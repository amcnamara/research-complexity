import Mathlib.Tactic
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Square.Masks
open Finset Module
open scoped Classical

variable {I T K : Type} [Fintype I] [Fintype T] [Field K]

noncomputable def mask (M : Matrix I I K) (c a : I → T) : Matrix I I K :=
  Matrix.of fun i j => if c j = a i then M i j else 0

/-- After any coloring of columns, one coloring of the rows preserves
    invertibility when only equal-color entries are retained. -/
theorem select (M : Matrix I I K) (h : IsUnit M) (c : I → T) :
    ∃ a : I → T, IsUnit (mask M c a) := by
  let f (i : I) (t : T) (j : I) := if c j = t then M i j else 0
  let D := (Matrix.detRowAlternating (R := K) (n := I)).toMultilinearMap
  have s : (fun i => ∑ t, f i t) = M := by
    funext i j
    simp [Finset.sum_apply, f]
  have ex : M.det = ∑ a : I → T, (mask M c a).det := by
    have e := D.map_sum (α := fun _ => T) f
    rw [s] at e
    exact e
  by_contra! hn
  rw [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero, ex] at h
  exact h (sum_eq_zero (fun a _ => by
    simpa [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero] using hn a))

omit [Fintype T] in
theorem survives (M : Matrix I I K) (c a : I → T)
    (h : IsUnit (mask M c a)) (b : I → T) :
    (univ.filter fun i => b i = a i).card ≤ (mask M c b).rank := by
  let S := univ.filter fun i => b i = a i
  have li := (Matrix.linearIndependent_rows_of_isUnit h).comp
    (fun i : S => (i : I)) Subtype.val_injective
  have sub : Set.range ((mask M c a).row ∘ fun i : S => (i : I)) ⊆
      Set.range (mask M c b).row := by
    rintro _ ⟨i, rfl⟩
    refine ⟨i.val, ?_⟩
    have eq : b i = a i := (mem_filter.mp i.property).2
    funext j
    change (if c j = b i.val then M i.val j else 0) =
        (if c j = a i.val then M i.val j else 0)
    rw [eq]
  have le := Submodule.finrank_mono (Submodule.span_mono (R := K) sub)
  rw [finrank_span_eq_card li, Fintype.card_coe, ← Matrix.rank_eq_finrank_span_row] at le
  exact le

theorem moment (M : Matrix I I K) (h : IsUnit M) (c : I → T)
    (z : ℝ) (hz : z ∈ Set.Icc (0 : ℝ) 1) :
    ∑ b : I → T, z ^ (mask M c b).rank ≤
      ((Fintype.card T : ℝ) + (z - 1)) ^ Fintype.card I := by
  obtain ⟨a, ha⟩ := select M h c
  let f (i : I) (t : T) := if t = a i then z else (1 : ℝ)
  have each (i : I) : ∑ t, f i t = (Fintype.card T : ℝ) + (z - 1) := by
    have split (t : T) : f i t = 1 + if t = a i then z - 1 else 0 := by
      by_cases e : t = a i <;> simp [f, e]
    simp [split, sum_add_distrib]
  calc
    _ ≤ ∑ b : I → T, ∏ i, f i (b i) := by
      refine sum_le_sum fun b _ => ?_
      unfold f
      rw [← prod_filter, prod_const]
      exact pow_le_pow_of_le_one hz.1 hz.2 (survives M c a ha b)
    _ = _ := by
      rw [← Fintype.prod_sum (κ := fun _ : I => T) f]
      simp [each]

#print axioms select
#print axioms survives
#print axioms moment
end Square.Masks
