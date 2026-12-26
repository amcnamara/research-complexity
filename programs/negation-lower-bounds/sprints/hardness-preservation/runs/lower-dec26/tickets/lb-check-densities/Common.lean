import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

open Finset
namespace CommonPadding

variable {X Y Ω : Type} [Fintype X] [Fintype Y] [Fintype Ω]
  [Nonempty X] [Nonempty Ω]

noncomputable def avg (f : X → ℝ) : ℝ := (Fintype.card X : ℝ)⁻¹ * ∑ x, f x

lemma avg_mono {f g : X → ℝ} (h : ∀ x, f x ≤ g x) : avg f ≤ avg g := by
  unfold avg
  exact mul_le_mul_of_nonneg_left (sum_le_sum fun x _ => h x) (by positivity)

lemma avg_const (c : ℝ) : avg (fun _ : X => c) = c := by
  have h : 0 < (Fintype.card X : ℝ) := by positivity
  simp only [avg, sum_const, card_univ, nsmul_eq_mul]
  rw [← mul_assoc, inv_mul_cancel₀ h.ne', one_mul]

omit [Nonempty X] in
lemma avg_add (f g : X → ℝ) : avg (fun x => f x + g x) = avg f + avg g := by
  simp only [avg, sum_add_distrib, mul_add]

omit [Nonempty X] in
lemma avg_sub (f g : X → ℝ) : avg (fun x => f x - g x) = avg f - avg g := by
  simp only [avg, sum_sub_distrib, mul_sub]

omit [Nonempty X] in
lemma avg_scale (c : ℝ) (f : X → ℝ) : avg (fun x => c * f x) = c * avg f := by
  unfold avg
  rw [← mul_sum, mul_left_comm]

omit [Nonempty X] [Nonempty Ω] in
lemma avg_flip (f : X → Ω → ℝ) :
    avg (fun x => avg (f x)) = avg (fun o => avg (fun x => f x o)) := by
  unfold avg
  rw [← mul_sum, ← mul_sum, sum_comm, mul_left_comm]

lemma get_point (f : X → ℝ) (t : ℝ) (h : t ≤ avg f) : ∃ x, t ≤ f x := by
  by_contra h'
  have p : ∀ x ∈ (univ : Finset X), f x < t :=
    fun x _ => lt_of_not_ge fun h'' => h' ⟨x, h''⟩
  have q : avg f < avg (fun _ : X => t) := by
    exact mul_lt_mul_of_pos_left (sum_lt_sum_of_nonempty univ_nonempty p) (by positivity)
  rw [avg_const] at q
  exact (not_lt_of_ge h) q

/-- X indexes plants, Y indexes core permutations, Ω indexes
outside bijections. The functions miss and reject indicate rejection on padded plants
and padded permutation complements respectively.
u is the fraction of compatible accepted extensions under that bijection.
A single common bijection gives the directed gap, even with arbitrary
dependence between both responses to the bijection. -/
theorem same_bijection (miss u : X → Ω → ℝ) (reject : Y → Ω → ℝ)
    (w : X → ℝ) (bad : X → Prop) [DecidablePred bad]
    (ξ ζ θ : ℝ) (hξ : 0 < ξ) (hθ : 0 < θ) (loss : ζ = θ / 64)
    (shape : ∀ x o, miss x o = 0 ∨ (miss x o = 1 ∧ u x o = 0))
    (few : avg (fun x => if bad x then (1 : ℝ) else 0) ≤ 4 * ζ)
    (good : ∀ x, ¬bad x → ξ ≤ w x)
    (var : ∀ x, ¬bad x → avg (fun o => (u x o - w x)^2) ≤ ξ^2 * ζ)
    (hB : θ - ζ ≤ avg (fun o => avg (fun y => reject y o))) :
    ∃ o, θ / 2 ≤ avg (fun y => reject y o) - avg (fun x => miss x o) := by
  have hz : 0 ≤ ζ := by linarith
  have individual (x : X) : avg (miss x) ≤ (if bad x then (1 : ℝ) else 0) + ζ := by
    by_cases hb : bad x
    · rw [if_pos hb]
      have a : avg (miss x) ≤ avg (fun _ : Ω => (1 : ℝ)) := by
        apply avg_mono
        intro o
        rcases shape x o with h|⟨h,_⟩ <;> simp [h]
      rw [avg_const] at a
      linarith
    · rw [if_neg hb, zero_add]
      apply le_of_mul_le_mul_left _ (pow_pos hξ 2)
      rw [← avg_scale]
      apply le_trans _ (var x hb)
      apply avg_mono
      intro o
      rcases shape x o with h|⟨h,hu⟩
      · rw [h, mul_zero]
        exact sq_nonneg _
      · rw [h, hu, mul_one, zero_sub, neg_sq]
        exact pow_le_pow_left₀ hξ.le (good x hb) 2
  have hmiss : avg (fun o => avg (fun x => miss x o)) ≤ 5 * ζ := by
    rw [← avg_flip]
    have a := avg_mono individual
    rw [avg_add, avg_const] at a
    linarith
  apply get_point
  rw [avg_sub]
  linarith

#print axioms same_bijection
end CommonPadding
