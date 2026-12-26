import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-! Two finite linear algebra steps of the label lower bound. -/
open Matrix
namespace PathLabels
abbrev Bit := ZMod 2

/-- A pair-difference kernel of degree at most two factors through r+2 columns.
Here the two local terms and the r separated cross terms are already expanded. -/
theorem diagonal {q r : ℕ} (a b : Fin q → Bit) (v u : Fin q → Fin r → Bit)
    (h : ∀ i j, (∑ t, v i t * u j t) + (a i + b j) =
      if i = j then (1 : Bit) else 0) : q ≤ r+2 := by
  let L : Matrix (Fin q) (Fin r ⊕ Bool) Bit :=
    Matrix.of fun i j => Sum.elim (v i) (fun z => if z then 1 else a i) j
  let R : Matrix (Fin r ⊕ Bool) (Fin q) Bit :=
    Matrix.of fun i j => Sum.elim (u j) (fun z => if z then b j else 1) i
  have he : L * R = 1 := by
    ext i j
    simp only [Matrix.mul_apply, Fintype.sum_sum_type, L, R, Matrix.of_apply,
      Sum.elim_inl, Sum.elim_inr, Fintype.sum_bool, Matrix.one_apply]
    simpa [add_comm (a i) (b j)] using h i j
  have hr := (Matrix.rank_mul_le_left L R).trans L.rank_le_card_width
  simpa [he] using hr

/-- Test a proposed expression for the point mass by a tensor product of local
linear functionals. Terms are given as products and each has one low-degree
factor. The existence of the local separating functionals is a separate step. -/
theorem tensor_test {I J : Type} [Fintype I] [DecidableEq I] [Fintype J]
    (D : I → Type) [∀ i, Fintype (D i)] [∀ i, DecidableEq (D i)]
    (z : ∀ i, D i) (w : ∀ i, D i → Bit) (hw : ∀ i, w i (z i) = 1)
    (f : J → ∀ i, D i → Bit) (deg : J → I → ℕ)
    (low : ∀ j i, deg j i < 3 → ∑ x, w i x * f j i x = 0)
    (budget : ∀ j, (∑ i, deg j i) < 3 * Fintype.card I)
    (eq : ∀ x : ∀ i, D i, (∑ j, ∏ i, f j i (x i)) =
      if x = z then (1 : Bit) else 0) : False := by
  have zero : ∀ j, (∑ x : ∀ i, D i, (∏ i, w i (x i)) * ∏ i, f j i (x i)) = 0 := by
    intro j
    have some_low : ∃ i, deg j i < 3 := by
      by_contra! bad
      have hh := Finset.sum_le_sum (s := Finset.univ) (fun i _ => bad i)
      exact not_le_of_gt (budget j) (by simpa [Nat.mul_comm] using hh)
    obtain ⟨i, hi⟩ := some_low
    simp only [← Finset.prod_mul_distrib]
    rw [← Fintype.prod_sum (κ := D) (fun k y => w k y * f j k y)]
    exact Finset.prod_eq_zero (Finset.mem_univ i) (low j i hi)
  have e : (∑ x : ∀ i, D i, (∏ i, w i (x i)) * (∑ j, ∏ i, f j i (x i))) = 0 := by
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_eq_zero (fun j _ => zero j)
  simp [eq, hw] at e

end PathLabels
#print axioms PathLabels.diagonal
#print axioms PathLabels.tensor_test
