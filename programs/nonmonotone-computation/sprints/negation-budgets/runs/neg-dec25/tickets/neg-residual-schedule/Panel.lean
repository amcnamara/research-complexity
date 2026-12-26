import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Local finite inequalities for the panel argument. -/
namespace HallPanel

open Finset

variable {α ι : Type} [DecidableEq α]

/-- One draw in (12). The weights can already include a prescription
    on both shores. No independence is assumed between vertices. -/
theorem productBound (I : Finset ι) (U : ι → Finset α)
    (t τ : ℝ) (ht : 0 ≤ t) (D : Finset α)
    (w : ι → ℝ) (b : ℝ)
    (spread : ∀ C ⊆ D, ∑ i ∈ I, (if C ⊆ U i then w i else 0) ≤ b * τ ^ C.card) :
    ∑ i ∈ I, w i * ∏ x ∈ D, (1 + if x ∈ U i then t else 0) ≤
      b * (1 + t * τ) ^ D.card := by
  induction D using Finset.induction_on generalizing w b with
  | empty =>
    simpa using spread ∅ (Subset.refl _)
  | @insert x D hx ih =>
    let v := fun i => w i * (1 + if x ∈ U i then t else 0)
    have step : ∀ C ⊆ D, ∑ i ∈ I, (if C ⊆ U i then v i else 0) ≤
        b * (1+t*τ) * τ ^ C.card := by
      intro C sub
      have xn : x ∉ C := fun he => hx (sub he)
      have h₁ := spread C (sub.trans (Finset.subset_insert x D))
      have h₂ := spread (insert x C) (insert_subset_insert x sub)
      rw [card_insert_of_not_mem xn, pow_succ] at h₂
      have eq : ∑ i ∈ I, (if C ⊆ U i then v i else 0) =
          (∑ i ∈ I, (if C ⊆ U i then w i else 0)) +
          t * ∑ i ∈ I, (if insert x C ⊆ U i then w i else 0) := by
        rw [mul_sum, ← sum_add_distrib]
        apply sum_congr rfl
        intro i _
        by_cases hc : C ⊆ U i <;> by_cases hm : x ∈ U i <;>
          simp [v, insert_subset_iff, hc, hm]
        ring
      rw [eq]
      exact (add_le_add h₁ (mul_le_mul_of_nonneg_left h₂ ht)).trans (le_of_eq (by ring))
    rw [card_insert_of_not_mem hx, pow_succ]
    convert ih v (b * (1+t*τ)) step using 1
    · apply sum_congr rfl
      intro i _
      rw [prod_insert hx]
      exact (mul_assoc _ _ _).symm
    · ring

/-- Bound products of conditional charges when the next state is
    determined by the earlier outcomes. -/
def paths {σ : Type} (I : Finset ι) (next : σ → ι → σ)
    (charge : σ → ι → ℝ) : ℕ → σ → ℝ
  | 0, _ => 1
  | r+1, d => ∑ i ∈ I, charge d i * paths I next charge r (next d i)

theorem iterate {σ : Type} (I : Finset ι) (next : σ → ι → σ)
    (charge : σ → ι → ℝ) (B : ℝ) (hB : 0 ≤ B)
    (ok : ℕ → σ → Prop)
    (pos : ∀ d i, i ∈ I → 0 ≤ charge d i)
    (closed : ∀ r d i, ok (r+1) d → i ∈ I → ok r (next d i))
    (step : ∀ r d, ok (r+1) d → ∑ i ∈ I, charge d i ≤ B)
    (r : ℕ) (d : σ) (hd : ok r d) :
    paths I next charge r d ≤ B^r := by
  induction r generalizing d with
  | zero => simp [paths]
  | succ r ih =>
    rw [paths, pow_succ']
    refine le_trans ?_ (mul_le_mul_of_nonneg_right (step r d hd) (pow_nonneg hB r))
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    exact mul_le_mul_of_nonneg_left (ih (next d i) (closed r d i hd hi)) (pos d i hi)

/-- A fixed choice of filler weight works at every stage of (14). -/
theorem filler (c₀ c₁ low high u v : ℕ) (base : c₀ ≤ c₁)
    (span : u + high ≤ v + low) (bot : c₀ + high ≤ v) (top : u ≤ c₁ + low) :
    ∃ c, c₀ ≤ c ∧ c ≤ c₁ ∧ u ≤ c + low ∧ c + high ≤ v := by
  exact ⟨max c₀ (u-low), by omega⟩

#print axioms productBound
#print axioms iterate
#print axioms filler

end HallPanel
