import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps in the structural counterexample to the full selector tree test.
The physical scope, asymptotics and rectangle covering proof are separate hand arguments. -/

namespace MaskSlice

variable {E : Type*} [DecidableEq E]

/-- Replace only the indicated digit. On its zero slice this sets the requested digit. -/
def shift (v : E → ℕ) (f : E) (k d : ℕ) : E → ℕ :=
  fun a => if a = f then (v a + k) % d else v a

theorem stays (v : E → ℕ) (e f : E) (k d : ℕ) (hv : v e = 0) (h : f ≠ e) :
    shift v f k d e = 0 := by
  simp [shift, Ne.symm h, hv]

/-- Every address can be read from its unique zeroed version. -/
theorem cover (v : E → ℕ) (e : E) (d : ℕ) (hv : v e < d) :
    ∃ w : E → ℕ, w e = 0 ∧ shift w e (v e) d = v := by
  refine ⟨fun a => if a = e then 0 else v a, by simp, ?_⟩
  funext a
  by_cases ha : a = e
  · simp [shift, ha, Nat.mod_eq_of_lt hv]
  · simp [shift, ha]

/-- The subtraction uses only the observed slice. The subtracted table may have
arbitrary values away from that slice. This does not assume a winning translation. -/
theorem slice (T : Finset E) (e : E) (he : e ∈ T)
    (v : E → ℕ) (hv : v e = 0) (k d : ℕ)
    (W W' : E → (E → ℕ) → ℝ)
    (agree : ∀ f ∈ T, ∀ w, w e = 0 → W' f w = W f w) :
    (∑ f ∈ T, W f (shift v f k d)) -
    (∑ f ∈ T.erase e, W' f (shift v f k d)) = W e (shift v e k d) := by
  have same : (∑ f ∈ T.erase e, W' f (shift v f k d)) =
      ∑ f ∈ T.erase e, W f (shift v f k d) := by
    apply Finset.sum_congr rfl
    intro f hf
    obtain ⟨hne, ht⟩ := Finset.mem_erase.mp hf
    exact agree f ht _ (stays v e f k d hv hne)
  rw [same]
  exact sub_eq_iff_eq_add.mpr (Finset.add_sum_erase T (fun f => W f (shift v f k d)) he).symm

/-- The sum on that slice is zero for a matching event. -/
theorem winning (T : Finset E) (e : E) (v : E → ℕ) (hv : v e = 0)
    (k d : ℕ) (W : E → (E → ℕ) → ℝ)
    (self : ∀ w, W e w = 0)
    (other : ∀ f ∈ T, ∀ w, w e = 0 → W f w = 0) :
    (∑ f ∈ T, W f (shift v f k d)) = 0 := by
  apply Finset.sum_eq_zero
  intro f hf
  by_cases h : f = e
  · subst f
    exact self _
  exact other f hf _ (stays v e f k d hv h)

theorem residual (M w : ℝ) (h : M = 0 ∨ 1 ≤ M)
    (hz : M = 0 → w = 0) (hw : w < 1) :
    0 ≤ M - w ∧ (M - w = 0 ↔ M = 0) := by
  rcases h with h|h
  · simp [hz h, h]
  · have hp : 0 < M - w := by linarith
    exact ⟨hp.le, iff_of_false hp.ne' (by linarith)⟩

theorem paid (t c pos neg : ℝ) (h : -t ≤ c ∧ c ≤ t) :
    0 ≤ t + c ∧ 0 ≤ t - c ∧
    (t + c) * pos + (t - c) * neg = t * (pos + neg) + c * (pos - neg) := by
  exact ⟨by linarith [h.1], by linarith [h.2], by ring⟩

theorem paddedMarginal (q₁ q₂ x₁ x₂ : ℝ) :
    (q₁ + x₁ + (q₂ + x₂)) - (q₁ + (q₂ + x₂)) = x₁ := by ring

theorem commonBoundary (b : ℝ) (h : b = 0 ∨ b = 1) :
    (0 - b) * (1 - b) = 0 := by
  rcases h with h|h <;> simp [h]

theorem area (n : ℕ) : 2 * n ≤ 2 ^ n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ]
    cases n with
    | zero => decide
    | succ k => omega

/-- Two payments on old ones cannot cross an old zero if leakage is small.
The opposite orientation follows by interchanging the cross entries. -/
theorem thresholdCross (a b c d u δ : ℝ)
    (ha : u ≤ a) (hb : u ≤ b) (hu : 0 ≤ u) (hd : 0 ≤ d)
    (hupper : d ≤ 1 + δ) (hδ : 0 ≤ δ)
    (hrank : a * b = c * d) (gap : δ * (1 + δ) < u * u) :
    δ < c := by
  by_contra! h
  have lower := mul_le_mul ha hb hu (hu.trans ha)
  have upper := mul_le_mul h hupper hd hδ
  exact (not_le_of_gt gap) (lower.trans (hrank.le.trans upper))

theorem scaleGap (s δ u : ℝ) (hs : 1 ≤ s)
    (hδ : 0 ≤ δ) (he : 16 * s * s * δ = 1)
    (hu : 2 * s * u = 1) : δ * (1 + δ) < u * u := by
  have hh : 1 ≤ s * s := by nlinarith
  have hδ₁ : δ ≤ 1 := by nlinarith [mul_le_mul_of_nonneg_right hh hδ]
  have h1 : 16 * s * s * (δ * (1 + δ)) ≤ 2 := by
    rw [← mul_assoc, he, one_mul]
    linarith
  have h2 : 16 * s * s * (u * u) = 4 := by
    calc
      _ = 4 * (2 * s * u) ^ 2 := by ring
      _ = 4 := by rw [hu]; norm_num
  by_contra! h
  have hp : 0 ≤ 16 * s * s := by nlinarith
  linarith [mul_le_mul_of_nonneg_left h hp]

#print axioms stays
#print axioms cover
#print axioms slice
#print axioms winning
#print axioms residual
#print axioms paid
#print axioms paddedMarginal
#print axioms commonBoundary
#print axioms area
#print axioms thresholdCross
#print axioms scaleGap
end MaskSlice
