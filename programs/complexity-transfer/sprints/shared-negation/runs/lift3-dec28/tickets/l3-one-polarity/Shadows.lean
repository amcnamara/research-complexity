import Mathlib.Tactic

namespace PolarityShadows
open Finset

/-- The squared mass of the upper incidences is controlled by
the number of distinct upper endpoints and the collision pairs. -/
theorem incidence {T : Type} (V : Finset T) (d : T → ℝ) (E B : ℝ)
    (cost : ∑ t ∈ V, d t * (d t - 1) ≤ 2*B*E) :
    (∑ t ∈ V, d t)^2 ≤ (V.card : ℝ) * (2*B*E + ∑ t ∈ V, d t) := by
  have cs := Finset.sum_mul_sq_le_sq_mul_sq V (fun _ => (1:ℝ)) d
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at cs
  apply le_trans cs
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  calc
    _ = (∑ t ∈ V, d t * (d t - 1)) + ∑ t ∈ V, d t := by
      rw [← sum_add_distrib]
      exact sum_congr rfl (fun _ _ => by ring)
    _ ≤ _ := add_le_add cost le_rfl

/-- The normalized form of (8), with z the incidence mass divided by
the endpoint bound and h the collision budget divided by the same bound. -/
theorem normalized (z h : ℝ) (hn : 0 ≤ h) (cost : z^2 ≤ 2*h+z) :
    z ≤ 1 + Real.sqrt (2*h) := by
  by_contra! bad
  have eq := Real.sq_sqrt (show 0 ≤ 2*h by positivity)
  have sn := Real.sqrt_nonneg (2*h)
  nlinarith [sq_nonneg (z-1-Real.sqrt (2*h)),
    mul_nonneg (show 0 ≤ z-1-Real.sqrt (2*h) by linarith) sn]

/-- At each endpoint order the representations by the removed coordinate.
A bounded initial segment contains all representations with few predecessors. -/
theorem early (s : Finset ℕ) (h : ℕ) :
    (s.filter (fun i => (s.filter (· < i)).card < h)).card ≤ h := by
  let t := s.filter (fun i => (s.filter (· < i)).card < h)
  change t.card ≤ h
  by_cases live : t.Nonempty
  · let i := t.max' live
    have mem : i ∈ t := t.max'_mem live
    have hi : (s.filter (· < i)).card < h := (mem_filter.mp mem).2
    have sub : t.erase i ⊆ s.filter (· < i) := by
      intro j hj
      obtain ⟨ne, m⟩ := mem_erase.mp hj
      have le : j ≤ i := t.le_max' j m
      exact mem_filter.mpr ⟨(mem_filter.mp m).1, lt_of_le_of_ne le ne⟩
    have sz := card_erase_add_one mem
    have bd := card_le_card sub
    omega
  · rw [not_nonempty_iff_eq_empty.mp live]
    simp

#print axioms incidence
#print axioms normalized
#print axioms early
end PolarityShadows
