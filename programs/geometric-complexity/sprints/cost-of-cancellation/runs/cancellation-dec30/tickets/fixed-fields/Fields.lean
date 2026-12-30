import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedFields

/-- Subtract the old legal optimum. d is the defect and l the old loss.
    The bound l ≥ d is the input from the sparse test. -/
theorem illegal_bound (a d l x y : ℝ) (ha : 0 ≤ a)
    (hd : 1 ≤ d) (hl : d ≤ l) (hx : x ≤ 1) (hy : y ≤ 1) :
    a * x + 2 * y - l ≤ 1 + a := by
  linarith [mul_le_mul_of_nonneg_left hx ha]

theorem false_tie (a : ℝ) :
    (1 + a = max a 2 ↔ a = 1) ∧
    (max a 2 < 1 + a ↔ 1 < a) := by
  rcases le_total a 2 with h | h
  · rw [max_eq_right h]
    constructor <;> constructor <;> intro <;> linarith
  · rw [max_eq_left h]
    constructor <;> constructor <;> intro <;> linarith

/-- Uniformly bounded deviation on one positive ray forces its slope.
    On a fixed transcript, C includes the finite field offsets and penalties. -/
theorem ray_slope (f : ℝ → ℝ) (p z C E : ℝ)
    (hp : ∀ t : ℝ, 0 < t → |f t - t * p| ≤ E)
    (hz : ∀ t : ℝ, 0 < t → |f t - t * z| ≤ C) : p = z := by
  have big (x : ℝ) (hx : 0 < x) : ∃ t : ℝ, 0 < t ∧ E + C < t * x := by
    refine ⟨max 1 ((E + C) / x + 1), lt_of_lt_of_le zero_lt_one (le_max_left _ _), ?_⟩
    apply (div_lt_iff₀ hx).mp
    exact lt_of_lt_of_le (lt_add_one _) (le_max_right _ _)
  rcases lt_trichotomy p z with h | h | h
  · obtain ⟨t, ht, hgap⟩ := big _ (sub_pos.mpr h)
    linarith [(abs_le.mp (hp t ht)).2, (abs_le.mp (hz t ht)).1]
  · exact h
  · obtain ⟨t, ht, hgap⟩ := big _ (sub_pos.mpr h)
    linarith [(abs_le.mp (hp t ht)).1, (abs_le.mp (hz t ht)).2]

/-- One forbidden slope at gap g > 0 defeats any finite penalty c on its ray. -/
theorem escape (g c E : ℝ) (hg : 0 < g) :
    ∃ t : ℝ, 0 < t ∧ E < t * g - c := by
  let t := max 1 ((E + c) / g + 1)
  have h : (E + c) / g < t :=
    lt_of_lt_of_le (lt_add_one _) (le_max_right _ _)
  exact ⟨t, lt_of_lt_of_le zero_lt_one (le_max_left _ _),
    by linarith [(div_lt_iff₀ hg).mp h]⟩

#print axioms illegal_bound
#print axioms false_tie
#print axioms ray_slope
#print axioms escape
end FixedFields
