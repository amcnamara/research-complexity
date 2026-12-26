import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SimplexCheck

open Finset

variable {I X : Type*}

/-- Among M candidate fibers one can pay for exactly k and collect at
    least k/M of their total mass. This also covers ties and k = M. -/
theorem select_mass [DecidableEq I] (s : Finset I) (w : I → ℝ) (k : ℕ) (hk : k ≤ s.card) :
    ∃ u ⊆ s, u.card = k ∧
      (k : ℝ) * (∑ i ∈ s, w i) ≤ s.card * (∑ i ∈ u, w i) := by
  obtain ⟨v, hv, hvk⟩ := le_card_iff_exists_subset_card.mp hk
  obtain ⟨u, hu, opt⟩ := (s.powersetCard k).exists_max_image
    (fun t => ∑ i ∈ t, w i) ⟨v, mem_powersetCard.mpr ⟨hv,hvk⟩⟩
  obtain ⟨hs, hcard⟩ := mem_powersetCard.mp hu
  refine ⟨u, hs, hcard, ?_⟩
  have top (i : I) (hi : i ∈ u) (j : I) (hj : j ∈ s \ u) : w j ≤ w i := by
    obtain ⟨hjs, hju⟩ := mem_sdiff.mp hj
    have hje : j ∉ u.erase i := fun h => hju (mem_of_mem_erase h)
    have hsub : insert j (u.erase i) ⊆ s :=
      insert_subset hjs ((erase_subset i u).trans hs)
    have size : (insert j (u.erase i)).card = k := by
      rw [card_insert_of_not_mem hje, ← hcard, card_erase_add_one hi]
    have h := opt _ (mem_powersetCard.mpr ⟨hsub, size⟩)
    rw [sum_insert hje] at h
    linarith only [h, sum_erase_add _ w hi]
  have h : (∑ i ∈ u, ∑ j ∈ s \ u, w j) ≤ ∑ i ∈ u, ∑ _j ∈ s \ u, w i :=
    sum_le_sum fun i hi => sum_le_sum (top i hi)
  simp only [sum_const, nsmul_eq_mul, ← mul_sum] at h
  rw [sum_sdiff_eq_sub hs, card_sdiff hs, Nat.cast_sub (card_le_card hs), hcard] at h
  linarith only [h]

noncomputable def tv (s : Finset X) (p q : X → ℝ) : ℝ :=
  (∑ x ∈ s, |p x - q x|) / 2

/-- Convex combinations charge the same list of normalized labels. -/
theorem finite_cost (s : Finset X) (l : Finset I) (a : I → ℝ)
    (p q : I → X → ℝ) (η : ℝ) (ha : ∀ i ∈ l, 0 ≤ a i)
    (mass : ∑ i ∈ l, a i = 1) (err : ∀ i ∈ l, tv s (p i) (q i) ≤ η) :
    tv s (fun x => ∑ i ∈ l, a i * p i x) (fun x => ∑ i ∈ l, a i * q i x) ≤ η := by
  have pt (x : X) :
      |(∑ i ∈ l, a i * p i x) - ∑ i ∈ l, a i * q i x| ≤
        ∑ i ∈ l, a i * |p i x - q i x| := by
    rw [← sum_sub_distrib]
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i hi => ?_)
    rw [← mul_sub, abs_mul, abs_of_nonneg (ha i hi)]
  have upper := sum_le_sum (s := s) (fun x _ => pt x)
  rw [sum_comm (s := s) (t := l)] at upper
  have via : (∑ i ∈ l, ∑ x ∈ s, a i * |p i x - q i x|) ≤ ∑ i ∈ l, a i * (2 * η) := by
    refine sum_le_sum fun i hi => ?_
    rw [← mul_sum]
    apply mul_le_mul_of_nonneg_left _ (ha i hi)
    have e := err i hi
    unfold tv at e
    linarith only [e]
  rw [← sum_mul, mass, one_mul] at via
  unfold tv
  linarith only [upper, via]

/-- If B fits below (1-h)P on the target support and aW fills at most
    the remaining hP, truncation may distort the conditional words there.
    Only the mass outside the support determines the ideal error.
    The final law F includes the finite penalties. -/
theorem endpoint [DecidableEq X] (s d : Finset X)
    (P B W F : X → ℝ) (a h η ε : ℝ) (ha : 0 ≤ a) (ha1 : a ≤ 1)
    (p : ∑ x ∈ s, P x = 1) (pout : ∀ x ∈ s \ d, P x = 0)
    (b : ∑ x ∈ s, B x = 1) (b0 : ∀ x ∈ s, 0 ≤ B x)
    (outside : ∑ x ∈ s \ d, B x ≤ 1/4)
    (w : ∑ x ∈ s, W x = 1) (wout : ∀ x ∈ s \ d, W x = 0)
    (room : ∀ x ∈ d, B x ≤ (1-h) * P x)
    (fit : ∀ x ∈ d, a * W x ≤ h * P x)
    (err : tv s (fun x => (1-a)*B x + a*W x) F ≤ η)
    (price : (1-a)/4 + η ≤ ε) :
    tv s P F ≤ ε := by
  let Q := fun x => (1-a)*B x + a*W x
  have mass : ∑ x ∈ s, Q x = 1 := by
    unfold Q
    rw [sum_add_distrib, ← mul_sum, ← mul_sum, b, w]
    ring
  have eqn (x : X) (hx : x ∈ s) :
      |P x - Q x| = P x - Q x + (if x ∈ d then 0 else 2*((1-a)*B x)) := by
    by_cases hi : x ∈ d
    · have under : Q x ≤ P x := by
        unfold Q
        linarith only [room x hi, fit x hi, mul_nonneg ha (b0 x hx)]
      rw [abs_of_nonneg (sub_nonneg.mpr under), if_pos hi, add_zero]
    · have hout := mem_sdiff.mpr ⟨hx,hi⟩
      unfold Q
      rw [pout x hout, wout x hout, mul_zero, add_zero, if_neg hi,
          abs_of_nonpos (sub_nonpos.mpr (mul_nonneg (sub_nonneg.mpr ha1) (b0 x hx)))]
      ring
  have identity : tv s P Q = (1-a) * ∑ x ∈ s \ d, B x := by
    unfold tv
    rw [sum_congr rfl eqn, sum_add_distrib, sum_sub_distrib, p, mass,
        sum_ite, sum_const_zero, zero_add, ← mul_sum, ← mul_sum]
    have complement : s.filter (fun x => x ∉ d) = s \ d := by
      ext x
      simp
    rw [complement]
    ring
  have ideal : tv s P Q ≤ (1-a)/4 := by
    rw [identity]
    linarith only [mul_le_mul_of_nonneg_left outside (sub_nonneg.mpr ha1)]
  have tri : tv s P F ≤ tv s P Q + tv s Q F := by
    have hsum := sum_le_sum (s := s) (fun i _ => abs_sub_le (P i) (Q i) (F i))
    rw [sum_add_distrib] at hsum
    unfold tv
    linarith only [hsum]
  exact tri.trans ((add_le_add ideal err).trans price)

#print axioms SimplexCheck.select_mass
#print axioms SimplexCheck.finite_cost
#print axioms SimplexCheck.endpoint

end SimplexCheck
