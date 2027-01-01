import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card

/-!
The label is a signed chart simplex with a specified face. Its homogeneous
linear piece bounds every pair score locally at a first contact. Geometry
supplies that contact and a short extension away from another point in the
same relative interior. This file checks that distinct exposed faces of the
first summand require distinct labels, even if either summand has ties.
-/

namespace InversionAudit

variable {U P B : Type*} [AddCommGroup U] [Module ℝ U]
variable (x : P → U →ₗ[ℝ] ℝ) (y : B → U →ₗ[ℝ] ℝ)

def exposed (u : U) : Set P := {p | ∀ q, x q u ≤ x p u}

def dominates (l : U →ₗ[ℝ] ℝ) (u : U) : Prop :=
  ∀ p b, x p u + y b u ≤ l u

theorem propagate {l : U →ₗ[ℝ] ℝ} {u w : U}
    (hu : dominates x y l u) (hw : dominates x y l w)
    (ha : ∃ p b, x p u + y b u = l u)
    (he : ∃ t : ℝ, 0 < t ∧ dominates x y l ((1 + t) • u - t • w)) :
    exposed x u ⊆ exposed x w := by
  intro p hp
  obtain ⟨p₀, b, hb⟩ := ha
  have hu' : x p u + y b u = l u :=
    le_antisymm (hu p b) (hb ▸ add_le_add_right (hp p₀) (y b u))
  let gap := l - (x p + y b)
  have zero : gap u = 0 := sub_eq_zero.mpr hu'.symm
  obtain ⟨t, ht, bound⟩ := he
  have h : 0 ≤ gap ((1 + t) • u - t • w) := sub_nonneg.mpr (bound p b)
  rw [map_sub, map_smul, map_smul, zero, smul_zero, smul_eq_mul, zero_sub, neg_nonneg] at h
  have hw' : gap w ≤ 0 := le_of_mul_le_mul_left (by simpa using h : t * gap w ≤ t * 0) ht
  intro q
  exact le_of_add_le_add_right ((hw q b).trans (sub_nonpos.mp hw'))

theorem count {I K : Type*} [Fintype I] [Fintype K]
    (u : I → U) (key : I → K) (piece : K → U →ₗ[ℝ] ℝ)
    (distinct : Function.Injective (fun i => exposed x (u i)))
    (upper : ∀ i, dominates x y (piece (key i)) (u i))
    (attained : ∀ i, ∃ p b, x p (u i) + y b (u i) = piece (key i) (u i))
    (extend : ∀ i j, key i = key j → ∃ t : ℝ, 0 < t ∧
      dominates x y (piece (key i)) ((1 + t) • u i - t • u j)) :
    Fintype.card I ≤ Fintype.card K := by
  have incl (i j : I) (h : key i = key j) : exposed x (u i) ⊆ exposed x (u j) :=
    propagate x y (upper i) (by rw [h]; exact upper j) (attained i) (extend i j h)
  apply Fintype.card_le_of_injective key
  intro i j h
  exact distinct (Set.Subset.antisymm (incl i j h) (incl j i h.symm))

#print axioms propagate
#print axioms count

end InversionAudit
