import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace MixedExcess
open Finset

/-- A finite system admits a common forward step iff the active
rows all have nonnegative rates. Equations are already homogeneous. -/
theorem radial {ι : Type*} (I : Finset ι) (slack rate : ι → ℝ)
    (feas : ∀ i ∈ I, 0 ≤ slack i) :
    (∃ ε : ℝ, 0 < ε ∧ ∀ i ∈ I, 0 ≤ slack i + ε * rate i) ↔
    ∀ i ∈ I, slack i = 0 → 0 ≤ rate i := by
  classical
  constructor
  · rintro ⟨ε, he, good⟩ i hi hz
    have h := good i hi
    rw [hz, zero_add] at h
    exact nonneg_of_mul_nonneg_right h he
  · intro active
    suffices ∃ ε : ℝ, 0 < ε ∧
        ∀ t : ℝ, 0 < t → t ≤ ε → ∀ i ∈ I, 0 ≤ slack i + t * rate i by
      obtain ⟨ε, he, good⟩ := this
      exact ⟨ε, he, good ε he le_rfl⟩
    induction I using Finset.induction_on with
    | empty => exact ⟨1, one_pos, by simp⟩
    | @insert i S _ ih =>
      obtain ⟨ε, he, good⟩ := ih (fun j hj => feas j (mem_insert_of_mem hj))
        (fun j hj => active j (mem_insert_of_mem hj))
      have hi := mem_insert_self i S
      have base := feas i hi
      by_cases h : 0 ≤ rate i
      · refine ⟨ε, he, ?_⟩
        intro t ht hle j hj
        rcases mem_insert.mp hj with rfl | hmem
        · exact add_nonneg base (mul_nonneg ht.le h)
        · exact good t ht hle j hmem
      · have hr : 0 < -rate i := neg_pos.mpr (lt_of_not_ge h)
        have hs := lt_of_le_of_ne base (fun hz => h (active i hi hz.symm))
        refine ⟨min ε (slack i / -rate i), lt_min he (div_pos hs hr), ?_⟩
        intro t ht hle j hj
        rcases mem_insert.mp hj with rfl | hmem
        · have hb := (le_div_iff₀ hr).mp (le_min_iff.mp hle).2
          linarith
        · exact good t ht (le_min_iff.mp hle).1 j hmem

/-- On a projected complement only the low-support terms remain. -/
theorem supportRank {ι : Type*} (I : Finset ι) (val cost : ι → ℝ)
    (d s g : ℝ) (hg : 0 < g)
    (trace : (d-s)/4 = ∑ i ∈ I, val i)
    (each : ∀ i ∈ I, 8*g*val i ≤ cost i)
    (budget : ∑ i ∈ I, cost i ≤ g*d) :
    d/2 ≤ s := by
  have hs := (sum_le_sum each).trans budget
  rw [← mul_sum, ← trace] at hs
  apply le_of_mul_le_mul_left _ hg
  linarith

/-- Lower the hit probability from the averaged second moment
and a uniform lower bound on one support measure. -/
theorem hit (h q u a prob s2 : ℝ) (hh : 1 ≤ h) (hq : 0 ≤ q)
    (ha : 0 < a) (hu : a ≤ u) (hu1 : u ≤ 1) (hp : 0 ≤ prob)
    (cs : (h*u)^2 ≤ prob*s2)
    (upper : s2 ≤ h*u + h*(h-1)*(u^2+q*u*(1-u))) :
    h*a / (1+(h-1)*(a+q*(1-a))) ≤ prob := by
  have h1 := sub_nonneg.mpr hh
  have h2 := mul_nonneg hq (sub_nonneg.mpr (hu.trans hu1))
  have h3 := mul_nonneg h1 (add_nonneg ha.le h2)
  have hd : 0 < 1+(h-1)*(a+q*(1-a)) := by linarith
  have hh' : 0 < h := by linarith
  have hu' := ha.trans_le hu
  have bound := cs.trans (mul_le_mul_of_nonneg_left upper hp)
  have ha1 : h*u ≤ prob*(1+(h-1)*(u+q*(1-u))) := by
    apply le_of_mul_le_mul_left _ (mul_pos hh' hu')
    linarith
  have cross := mul_nonneg (sub_nonneg.mpr hu)
    (add_nonneg (show 0 ≤ (1:ℝ) by exact zero_le_one) (mul_nonneg h1 hq))
  rw [div_le_iff₀ hd]
  apply le_of_mul_le_mul_left _ hu'
  linarith [mul_le_mul_of_nonneg_left ha1 ha.le, mul_nonneg hp cross]

theorem saving (ordinary stable oldLoss newLoss threshold extra : ℝ)
    (he : stable ≤ ordinary + extra) (loss : threshold ≤ newLoss) :
    threshold - oldLoss - extra ≤ (ordinary-oldLoss) - (stable-newLoss) := by
  linarith

#print axioms radial
#print axioms supportRank
#print axioms hit
#print axioms saving
end MixedExcess
