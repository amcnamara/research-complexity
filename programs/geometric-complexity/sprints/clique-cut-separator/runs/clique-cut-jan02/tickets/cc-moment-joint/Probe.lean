import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Probe
open Finset

def Tight (n : ℤ) : Prop := n = 1 ∨ n = 2

-- The two sets are disjoint and nonempty. The arguments are hit values,
-- with a the value at the origin. Complement the entire hit by 3 first.
theorem full {a p q : ℤ} (ha : a ≤ 0)
    (hp : Tight p) (hq : Tight q) (hb : Tight (p+q-a)) :
    a = 0 ∧ p = 1 ∧ q = 1 := by
  unfold Tight at *
  omega

theorem indicator {d : ℤ} (hd : Tight (1+d)) : d = 0 ∨ d = 1 := by
  unfold Tight at hd
  omega

theorem incompatible {x y : ℤ} (bad : Tight (1+x+y)) :
    ¬(x = 1 ∧ y = 1) := by
  unfold Tight at bad
  omega

theorem oneLabel {s : Finset ℕ} {d : ℕ → ℤ}
    (hd : ∀ i ∈ s, d i = 0 ∨ d i = 1) (ht : ∑ i ∈ s, d i = 1) :
    ∃! i, i ∈ s ∧ d i = 1 := by
  classical
  have count : ((s.filter (fun i => d i = 1)).card : ℤ) = 1 := by
    calc
      _ = ∑ _i ∈ s.filter (fun i => d i = 1), (1 : ℤ) := by simp
      _ = ∑ i ∈ s, d i := by
        rw [sum_filter]
        apply sum_congr rfl
        intro i hi
        rcases hd i hi with h | h <;> simp [h]
      _ = 1 := ht
  have eq : (s.filter fun i => d i = 1).card = 1 := by omega
  obtain ⟨i, hi⟩ := card_eq_one.mp eq
  have h : ∀ j, j ∈ s ∧ d j = 1 ↔ j = i := by
    intro j
    have hh := congrArg (fun t : Finset ℕ => j ∈ t) hi
    simpa using (iff_of_eq hh)
  exact ⟨i, (h i).mpr rfl, fun j hj => (h j).mp hj⟩

noncomputable def g (v : ℝ) := (v-1)*(v-2)/2

-- An arbitrarily large wrong constant cannot hide behind tiny weight.
theorem charge (p q r t : ℝ) (ht : 1 ≤ t) (he : g p + g q + g r ≤ t) :
    g (p+q-r) ≤ 4*t := by
  have key : g (p+q-r) ≤ 3*(g p + g q + g r) + 1 := by
    unfold g
    linarith [sq_nonneg (p-q), sq_nonneg (p+r-3), sq_nonneg (q+r-3)]
  linarith

-- Averaging over hit slots can include a whole distribution of directions.
theorem select {s : Finset ℕ} (w err : ℕ → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ha : 1/2 ≤ ∑ i ∈ s, w i)
    (he : ∑ i ∈ s, w i * err i < 1/131072) :
    ∃ i ∈ s, 0 < w i ∧ err i < 1/65536 := by
  by_contra h
  have hle : (∑ i ∈ s, w i) * (1/65536 : ℝ) ≤ ∑ i ∈ s, w i * err i := by
    rw [sum_mul]
    apply sum_le_sum
    intro i hi
    rcases (hw i hi).eq_or_lt with hw0 | hp
    · rw [← hw0, zero_mul, zero_mul]
    · exact mul_le_mul_of_nonneg_left
        (le_of_not_gt (fun hlt => h ⟨i, hi, hp, hlt⟩)) hp.le
  linarith

#print axioms full
#print axioms indicator
#print axioms incompatible
#print axioms oneLabel
#print axioms charge
#print axioms select
end Probe
