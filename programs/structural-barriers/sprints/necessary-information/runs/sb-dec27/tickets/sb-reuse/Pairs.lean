import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/-! Deterministic reports at a fixed supplier cell and pair of row addresses.
    The reader sees both actual indices. No product assumption on their joint support. -/

namespace TwoLateRows
open Finset

theorem report_bound {X I : Type*} [DecidableEq I] {b q : ℕ}
    (F : Set X) (pick : X → Bool → I)
    (encode : (I → Fin b → Bool) → (Fin q → Bool))
    (readBit : (Fin q → Bool) → (Bool → I) → Bool → Fin b → Bool)
    (valid : ∀ x ∈ F, ∀ V d j, readBit (encode V) (pick x) d j = V (pick x d) j)
    (U : Finset I) (reach : ∀ i ∈ U, ∃ x ∈ F, ∃ d, pick x d = i) :
    b * U.card ≤ q := by
  let extend (z : U → Fin b → Bool) (i : I) : Fin b → Bool :=
    if hi : i ∈ U then z ⟨i, hi⟩ else fun _ => false
  have inj : Function.Injective (fun z => encode (extend z)) := by
    intro z w eq
    change encode (extend z) = encode (extend w) at eq
    funext i j
    obtain ⟨x, hx, d, hd⟩ := reach i i.property
    have agree : extend z (pick x d) j = extend w (pick x d) j := by
      rw [← valid x hx (extend z) d j, ← valid x hx (extend w) d j, eq]
    rw [hd] at agree
    simpa [extend, i.property] using agree
  have count := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool,
    Fintype.card_coe, ← pow_mul] at count
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp count

variable {R I : Type*} [Fintype R] [Fintype I] [DecidableEq I]

noncomputable def hit (S : R → Finset I) (u : R) (i : I) : ℝ :=
  if i ∈ S u then 1 else 0

noncomputable def degree (S : R → Finset I) (i : I) : ℝ :=
  ∑ u, hit S u i

/-- Incidence bound used before normalizing by the square of the row count. -/
theorem pair_mass (S : R → Finset I) (D : ℕ)
    (cap : ∀ u v, (S u ∪ S v).card ≤ D) :
    (∑ i, (2 * (Fintype.card R : ℝ) * degree S i - degree S i ^ 2)) ≤
      (Fintype.card R : ℝ) ^ 2 * D := by
  let cost (u v : R) (i : I) := hit S u i + hit S v i - hit S u i * hit S v i
  have perPair (u v : R) : (∑ i, cost u v i) ≤ (D : ℝ) := by
    calc
      _ = ∑ i : I, if i ∈ S u ∪ S v then (1 : ℝ) else 0 := by
        apply sum_congr rfl
        intro i _
        by_cases hu : i ∈ S u <;> by_cases hv : i ∈ S v <;>
          simp [cost, hit, hu, hv]
      _ = ((S u ∪ S v).card : ℝ) := by
        have e : univ.filter (fun i => i ∈ S u ∪ S v) = S u ∪ S v := by
          ext i
          simp
        rw [← sum_filter, e]
        simp
      _ ≤ (D : ℝ) := Nat.cast_le.mpr (cap u v)
  have column (i : I) : (∑ u, ∑ v, cost u v i) =
      2 * (Fintype.card R : ℝ) * degree S i - degree S i ^ 2 := by
    simp only [cost, degree, sum_sub_distrib, sum_add_distrib, sum_const,
      card_univ, nsmul_eq_mul, ← mul_sum, ← sum_mul]
    ring
  calc
    _ = ∑ i, ∑ u, ∑ v, cost u v i := by
      apply sum_congr rfl
      exact fun i _ => (column i).symm
    _ = ∑ u, ∑ v, ∑ i, cost u v i := by
      rw [sum_comm]
      apply sum_congr rfl
      intro u _
      rw [sum_comm]
    _ ≤ ∑ _u : R, ∑ _v : R, (D : ℝ) :=
      sum_le_sum fun u _ => sum_le_sum fun v _ => perPair u v
    _ = (Fintype.card R : ℝ) ^ 2 * D := by
      simp only [sum_const, card_univ, nsmul_eq_mul]
      ring

#print axioms report_bound
#print axioms pair_mass
end TwoLateRows
