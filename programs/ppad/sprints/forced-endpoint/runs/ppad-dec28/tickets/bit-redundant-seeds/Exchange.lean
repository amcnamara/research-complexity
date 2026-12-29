import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Exchange on fillings. The named events in exchange.md live on the
same uniform law for J. Incidence bounds are summed over the separate
control laws. No independence of failure events is used. -/
namespace Redundant
open Finset
open scoped Classical
noncomputable section

variable {X I V R : Type} [Fintype X] [Fintype I] [Fintype V] [Fintype R]

def mass (w : X → ℝ) (p : X → Prop) := ∑ x, if p x then w x else 0

theorem leaves (w u v : X → ℝ) (η : ℝ)
    (pos : ∀ x, 0 ≤ w x) (total : ∑ x, w x ≤ 1) (nonneg : 0 ≤ η)
    (point : ∀ x, u x ≤ v x + η) :
    ∑ x, w x * u x ≤ (∑ x, w x * v x) + η := by
  have h := sum_le_sum (s := (univ : Finset X))
    fun x _ => mul_le_mul_of_nonneg_left (point x) (pos x)
  simp_rw [mul_add] at h
  rw [sum_add_distrib, ← sum_mul] at h
  linarith [mul_le_mul_of_nonneg_right total nonneg]

/-- A common red name is forced by uniqueness at a successful deletion. -/
theorem merge (w : X → ℝ) (A B bad red : X → Prop)
    (pos : ∀ x, 0 ≤ w x) (norm : ∑ x, w x = 1)
    (ident : ∀ x, A x → B x → ¬bad x → red x) :
    mass w A + mass w B ≤ 1 + mass w bad + mass w red := by
  unfold mass
  rw [← norm, ← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun x _ => ?_
  have t := pos x
  have h := ident x
  split_ifs <;> first | linarith | tauto

theorem three (first second joint redFail blueFail leftHit rightHit η : ℝ)
    (leg₁ : 1 - leftHit - η ≤ first)
    (leg₂ : 1 - rightHit - η ≤ second)
    (same : first + second ≤ 1 + redFail + joint)
    (leg₃ : joint ≤ blueFail + η) :
    1 - redFail - blueFail - 3*η ≤ leftHit + rightHit := by
  linarith

/-- For a uniform filling and a fixed seed, each marked item has at most
four incidences in total over both sides. The vertex type includes the
control index. -/
theorem charges (paid : I → V → ℝ) (limit : V → ℝ)
    (cap : ∀ v, ∑ i, paid i v ≤ 4 * limit v) :
    ∑ i, ∑ v, paid i v ≤ 4 * ∑ v, limit v := by
  rw [sum_comm, mul_sum]
  exact sum_le_sum fun v _ => cap v

theorem average (p : R → ℝ) (F H Q : I → R → ℝ) (C D M : ℝ)
    (pos : ∀ r, 0 ≤ p r) (norm : ∑ r, p r = 1)
    (err : ∀ i, ∑ r, p r * F i r ≤ 1/3)
    (err' : ∀ i, ∑ r, p r * H i r ≤ 1/3)
    (per : ∀ i r, 1 - F i r - H i r - 3*(1/48) ≤ Q i r)
    (count : ∀ r, ∑ i, Q i r ≤ 4*D*C)
    (low : M*C ≤ Fintype.card I) (cp : 0 < C) :
    13*M/192 ≤ D := by
  have one (i : I) : (13:ℝ)/48 ≤ ∑ r, p r * Q i r := by
    have h := sum_le_sum (s := (univ : Finset R))
      fun r _ => mul_le_mul_of_nonneg_left (per i r) (pos r)
    simp_rw [mul_sub, mul_one] at h
    rw [sum_sub_distrib, sum_sub_distrib, sum_sub_distrib, ← sum_mul, norm] at h
    linarith [err i, err' i]
  have l := sum_le_sum (s := (univ : Finset I)) (fun i _ => one i)
  rw [sum_const, card_univ, nsmul_eq_mul, sum_comm] at l
  have u : (∑ r, ∑ i, p r * Q i r) ≤ 4*D*C := by
    have v := sum_le_sum (s := (univ : Finset R))
      fun r _ => mul_le_mul_of_nonneg_left (count r) (pos r)
    simp_rw [mul_sum] at v
    rw [← sum_mul, norm, one_mul] at v
    exact v
  apply le_of_mul_le_mul_right _ cp
  linarith [l.trans u]

#print axioms leaves
#print axioms merge
#print axioms three
#print axioms charges
#print axioms average
end
end Redundant
