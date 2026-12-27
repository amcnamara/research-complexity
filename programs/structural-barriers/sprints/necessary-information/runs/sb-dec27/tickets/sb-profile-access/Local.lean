import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
open scoped Classical
namespace LocalCorrection

/- A coordinate on opposite sides of two centers splits their inner product.
   z is the upper bound on the norm of the short side. -/
variable {X I E Ω : Type} [Fintype X] [Fintype I] [Fintype E] [Fintype Ω]

theorem separated (f g : X → ℝ) (S : Finset X) (z : ℝ) (hz : 0 ≤ z)
    (hs : ∑ i ∈ S, f i ^ 2 ≤ z ^ 2) (ht : ∑ i ∈ Sᶜ, g i ^ 2 ≤ z ^ 2)
    (hf : ∑ i, f i ^ 2 = 1) (hg : ∑ i, g i ^ 2 = 1) :
    |∑ i, f i * g i| ≤ 2 * z := by
  have sub (A : Finset X) (u : X → ℝ) (hu : ∑ i, u i ^ 2 = 1) :
      ∑ i ∈ A, u i ^ 2 ≤ 1 :=
    (sum_le_sum_of_subset_of_nonneg (subset_univ A)
      (fun i _ _ => sq_nonneg (u i))).trans_eq hu
  have small (A : Finset X) (u v : X → ℝ) (hu : ∑ i ∈ A, u i ^ 2 ≤ z ^ 2)
      (hv : ∑ i, v i ^ 2 = 1) : |∑ i ∈ A, u i * v i| ≤ z := by
    have h := (sum_mul_sq_le_sq_mul_sq A u v).trans
      (mul_le_mul hu (sub A v hv) (sum_nonneg fun _ _ => sq_nonneg _) (sq_nonneg z))
    rw [mul_one, ← sq_abs] at h
    nlinarith
  have h₂ := small Sᶜ g f ht hf
  simp_rw [mul_comm (g _) (f _)] at h₂
  rw [← sum_add_sum_compl S, two_mul]
  exact (abs_add_le _ _).trans (add_le_add (small S f g hs hg) h₂)

/- If every digit sees the same mass and each vector entry carries at
   most d disagreements, this mass times the dimension is at most d. -/
theorem radial (bad : I → X → ℝ) (p : X → ℝ) (r d : ℝ)
    (hn : ∑ x, p x = 1)
    (hs : ∀ i, ∑ x, bad i x = r)
    (hsupp : ∀ x, ∑ i, bad i x ≤ d * p x) :
    (Fintype.card I : ℝ) * r ≤ d := by
  calc
    _ = ∑ i, ∑ x, bad i x := by simp [hs]
    _ = ∑ x, ∑ i, bad i x := sum_comm
    _ ≤ ∑ x, d * p x := sum_le_sum fun x _ => hsupp x
    _ = d := by rw [← mul_sum, hn, mul_one]

/- A projected signed component is normalized so the center contributes
   +1. Each remaining endpoint contributes c times its match indicator.
   Near endpoints have a uniform bound. For far ones we use match counts. -/
theorem representatives [Nonempty Ω]
    (near : Finset E) (hit : E → Ω → ℝ) (c : E → ℝ) (γ : ℝ)
    (r : Ω → ℝ)
    (he : ∀ w, r w = 1 + ∑ i, c i * hit i w)
    (hr : ∑ w, (r w)^2 ≤ (Fintype.card Ω : ℝ) / 16)
    (hmatch : ∀ i w, |hit i w| ≤ 1)
    (hc : ∀ i ∈ near, |c i| ≤ γ)
    (hunit : ∀ i, |c i| ≤ 1)
    (hfar : ∑ i ∈ nearᶜ, ∑ w, |hit i w| ≤ (Fintype.card Ω : ℝ) / 4) :
    (1 : ℝ) / 2 ≤ (near.card : ℝ) * γ := by
  let N : ℝ := Fintype.card Ω
  have hn : 0 < N := Nat.cast_pos.mpr Fintype.card_pos
  have ha : ∑ w, |r w| ≤ N / 4 := by
    have h := sum_le_sum (s := (univ : Finset Ω)) (fun w _ =>
      show |r w| ≤ 2 * (r w)^2 + 1/8 by
        nlinarith [sq_nonneg (|r w| - 1/4), sq_abs (r w)])
    rw [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at h
    dsimp [N]
    linarith
  have hb : ∀ w, (1 : ℝ) ≤ |r w| + ((near.card : ℝ) * γ + ∑ i ∈ nearᶜ, |hit i w|) := by
    intro w
    have h : (1 : ℝ) ≤ |r w| + ∑ i, |c i * hit i w| := by
      have v := abs_sub (r w) (∑ i, c i * hit i w)
      have eq : r w - ∑ i, c i * hit i w = 1 := by rw [he]; ring
      rw [eq, abs_one] at v
      exact v.trans (add_le_add le_rfl (abs_sum_le_sum_abs _ _))
    refine h.trans (add_le_add le_rfl ?_)
    rw [← sum_add_sum_compl near, ← nsmul_eq_mul, ← sum_const]
    apply add_le_add
    · exact sum_le_sum fun i hi => by
        rw [abs_mul]
        exact (mul_le_of_le_one_right (abs_nonneg _) (hmatch i w)).trans (hc i hi)
    · exact sum_le_sum fun i _ => by
        rw [abs_mul]
        exact mul_le_of_le_one_left (abs_nonneg _) (hunit i)
  have hh := sum_le_sum (s := (univ : Finset Ω)) (fun w _ => hb w)
  rw [sum_add_distrib, sum_add_distrib, sum_comm (s := univ) (t := nearᶜ),
    sum_const, sum_const, card_univ, nsmul_eq_mul, nsmul_eq_mul, mul_one] at hh
  apply le_of_mul_le_mul_left _ hn
  dsimp [N] at *
  linarith

#print axioms separated
#print axioms radial
#print axioms representatives
end LocalCorrection
