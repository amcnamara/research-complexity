import Mathlib.Analysis.Convex.Mul
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace SharedDeletions

lemma difference (v z : ℝ) (hv : 0 ≤ v) (hz : 0 ≤ z) {q : ℕ} (hq : q ≠ 0) :
    z^q ≤ (v+z)^q - v^q := by
  induction q with
  | zero => contradiction
  | succ q ih =>
    by_cases h : q = 0
    · simp [h]
    have hn := ih h
    have ha := mul_le_mul_of_nonneg_left hn hz
    have hb := mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ hv (le_add_of_nonneg_right hz : v ≤ v+z) q) hv
    have hc := mul_nonneg hz (pow_nonneg hv q)
    simp only [pow_succ]
    linarith only [ha,hb,hc]

/-- Extra gain over Jensen when the leading one loses the second tail. -/
theorem gain (a v z : ℝ) (ha : 0 ≤ a) (he : a ≤ 1) (hv : 0 ≤ v) (hz : 0 ≤ z)
    {q : ℕ} (hq : q ≠ 0) :
    (v+a*z)^q + (a-a^q)*z^q ≤ a*(v+z)^q + (1-a)*v^q := by
  induction q with
  | zero => contradiction
  | succ q ih =>
    by_cases h : q = 0
    · rw [h]
      simp only [zero_add, pow_one]
      linarith
    have hp : a^q ≤ a := by
      obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero h
      rw [pow_succ]
      exact (mul_le_of_le_one_left ha (pow_le_one₀ ha he))
    have hu := mul_le_mul_of_nonneg_left (ih h) (show 0 ≤ v+a*z by positivity)
    have hd := mul_le_mul_of_nonneg_left (difference v z hv hz h)
      (show 0 ≤ a*(1-a)*z from mul_nonneg (mul_nonneg ha (sub_nonneg.mpr he)) hz)
    have hvz := mul_nonneg (mul_nonneg hv (sub_nonneg.mpr hp)) (pow_nonneg hz q)
    simp only [pow_succ]
    linarith only [hu,hd,hvz]

theorem soft (a u v : ℝ) (ha : 0 ≤ a) (he : a ≤ 1) (hu : 0 ≤ u) (hv : 0 ≤ v)
    {q : ℕ} (hq : q ≠ 0) :
    (a*u+(1-a)*v)^q + (a-a^q)*(max (u-v) 0)^q ≤ a*u^q+(1-a)*v^q := by
  rcases le_total v u with h|h
  · rw [max_eq_left (sub_nonneg.mpr h), show a*u+(1-a)*v=v+a*(u-v) by ring]
    simpa only [add_sub_cancel] using gain a v (u-v) ha he hv (sub_nonneg.mpr h) hq
  · rw [max_eq_right (sub_nonpos.mpr h), zero_pow hq, mul_zero, add_zero]
    have cv := (convexOn_pow (𝕜 := ℝ) q).2 (show u ∈ Set.Ici 0 from hu)
      (show v ∈ Set.Ici 0 from hv) ha (sub_nonneg.mpr he) (by ring)
    simpa only [smul_eq_mul] using cv

open scoped Classical in
theorem joint {I J : Type} [DecidableEq J] (basis : Finset I) (contacts : Finset J)
    (value : I → J → ℝ) (T : ℕ)
    (hs : ∀ i ∈ basis, (contacts.filter fun c => value i c ≠ 0).card ≤ T)
    (hc : ∀ i c, c ∈ contacts → value i c ≠ 0 → ∃ k ∈ basis, value k c ≠ 0) :
    (contacts.filter fun c => ∃ i, value i c ≠ 0).card ≤ basis.card * T := by
  classical
  refine le_trans (Finset.card_le_card ?_)
    (Finset.card_biUnion_le_card_mul basis (fun i => contacts.filter fun c => value i c ≠ 0) T hs)
  intro c h
  obtain ⟨h1,i,h2⟩ := Finset.mem_filter.mp h
  obtain ⟨k,hk,hn⟩ := hc i c h1 h2
  exact Finset.mem_biUnion.mpr ⟨k,hk,Finset.mem_filter.mpr ⟨h1,hn⟩⟩

#print axioms difference
#print axioms gain
#print axioms soft
#print axioms joint
end SharedDeletions
