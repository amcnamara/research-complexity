import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two correlation matrices in the dense-query check. Rows are
innovation coordinates and columns are sign variables. -/
namespace DenseProjection
open Finset

variable {Ω I : Type*} [Fintype I]

/-- Unnormalized orthogonal innovations have second moments at most one.
Squaring the residual avoids dividing by zero on determined bits. -/
theorem bessel (E : (Ω → ℝ) →ₗ[ℝ] ℝ) (pos : ∀ f, 0 ≤ E (f * f))
    (u : I → Ω → ℝ) (orth : ∀ i j, i ≠ j → E (u i * u j) = 0)
    (var : ∀ i, E (u i * u i) ≤ 1) (x : Ω → ℝ) :
    ∑ i, (E (u i * x))^2 ≤ E (x * x) := by
  classical
  let c (i : I) := E (u i * x)
  let z := ∑ i, c i • u i
  have lin (w : Ω → ℝ) : E (z * w) = ∑ i, c i * E (u i * w) := by
    simp only [z, sum_mul, smul_mul_assoc, map_sum, map_smul, smul_eq_mul]
  have diag (i : I) : E (z * u i) = c i * E (u i * u i) := by
    rw [lin, sum_eq_single i]
    · intro j _ h
      rw [orth j i h, mul_zero]
    · simp
  have zz : E (z * z) ≤ ∑ i, (c i)^2 := by
    rw [lin]
    apply sum_le_sum
    intro i _
    rw [mul_comm (u i) z, diag, ← mul_assoc, ← sq]
    exact mul_le_of_le_one_right (sq_nonneg _) (var i)
  have zx : E (z * x) = ∑ i, (c i)^2 := by
    rw [lin]
    simp only [c, sq]
  have r := pos (x-z)
  rw [sub_mul, mul_sub, mul_sub, mul_comm x z, map_sub, map_sub, map_sub, zx] at r
  change ∑ i, (c i)^2 ≤ _
  linarith only [zz, r]

abbrev Mat (I : Type*) := I → I → ℝ

noncomputable def pair (A B : Mat I) : ℝ := ∑ j, ∑ i, A i j * B i j
noncomputable def energy (A : Mat I) : ℝ := ∑ j, ∑ i, (A i j)^2
noncomputable def tr (A : Mat I) : ℝ := ∑ i, A i i

theorem total (A : Mat I) (h : ∀ j, ∑ i, (A i j)^2 ≤ 1) :
    energy A ≤ Fintype.card I := by
  unfold energy
  simpa using sum_le_sum (s := univ) (fun j _ => h j)

variable [DecidableEq I]

noncomputable def eye (i j : I) : ℝ := if i = j then 1 else 0

theorem near (A : Mat I) (h : energy A ≤ (Fintype.card I : ℝ)) :
    energy (A - eye) ≤ 2 * ((Fintype.card I : ℝ) - tr A) := by
  have idn (j : I) :
      (∑ i, ((A - eye : Mat I) i j)^2) = (∑ i, (A i j)^2) - 2 * A j j + 1 := by
    have localEq (i : I) : ((A - eye : Mat I) i j)^2 =
        (A i j)^2 - (if i = j then 2 * A j j else 0) + (if i = j then 1 else 0) := by
      by_cases e : i = j
      · simp [e, eye]; ring
      · simp [e, eye]
    simp_rw [localEq]
    simp [sum_add_distrib, sum_sub_distrib]
  unfold energy at *
  simp_rw [idn]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum]
  simp only [sum_const, card_univ, nsmul_eq_mul, mul_one, tr]
  linarith only [h]

/-- P is the projector onto a captured list and D is the orthogonal
projection of the sign response error onto the complementary subspace.
Only their squared Frobenius bounds enter the estimate. -/
theorem survives (B P D : Mat I) (p : ℝ) (hp : 0 ≤ p)
    (bt : 3*p/5 ≤ tr B) (be : energy B ≤ p)
    (pe : energy P ≤ p/256) (de : energy D ≤ p/16) :
    p/4 ≤ pair B (eye - P + D) := by
  have loss : pair B (eye - P + D) ≥
      tr B - (8 * energy P + 2 * energy D + (5/32) * energy B) := by
    have one (i j : I) :
        (if i = j then B j j else 0) -
          (8 * (P i j)^2 + 2 * (D i j)^2 + 5/32 * (B i j)^2) ≤
          B i j * (eye - P + D : Mat I) i j := by
      have e : (if i = j then B j j else 0) = B i j * eye i j := by
        by_cases ij : i = j <;> simp [ij, eye]
      rw [e, Pi.add_apply, Pi.add_apply, Pi.sub_apply, Pi.sub_apply]
      nlinarith only [sq_nonneg (B i j - 16 * P i j), sq_nonneg (B i j + 4 * D i j)]
    have both := sum_le_sum (s := univ) (fun j _ =>
        sum_le_sum (s := univ) (fun i _ => one i j))
    simpa only [sum_sub_distrib, sum_add_distrib, ← mul_sum, sum_ite_eq',
        mem_univ, if_true, pair, tr, energy, ge_iff_le] using both
  linarith only [hp, bt, be, pe, de, loss]

#print axioms bessel
#print axioms total
#print axioms near
#print axioms survives

end DenseProjection
