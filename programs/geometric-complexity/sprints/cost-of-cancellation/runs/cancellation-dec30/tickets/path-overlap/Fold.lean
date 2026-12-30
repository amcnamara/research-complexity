import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace PathOverlap

def score (i : ℕ) (x y : ℝ) : ℝ := i * x + (i : ℝ)^2 * y

/-- Each recursive step uses one binary maximum. The second price bypasses it. -/
def fold : ℕ → ℝ → ℝ → ℝ
  | 0, _, _ => 0
  | n+1, x, y =>
    let d : ℝ := ↑(2 * 2^n - 1 : ℕ)
    let h := max 0 (x + d * y)
    d * h + fold n (x - 2 * h) y

theorem pairFold (i d : ℕ) (hi : 2*i ≤ d) (x y : ℝ) :
    max (score i x y) (score (d-i) x y) =
      (d : ℝ) * max 0 (x + d * y) + score i (x - 2 * max 0 (x + d * y)) y := by
  have hdi : i ≤ d := by omega
  have h : (0 : ℝ) ≤ (d : ℝ) - 2 * i := by
    exact sub_nonneg.mpr (by exact_mod_cast hi)
  unfold score
  rw [Nat.cast_sub hdi]
  rcases le_total (x + d*y) 0 with hle | hge
  · rw [max_eq_left hle, max_eq_left]
    · ring
    · linarith only [mul_nonpos_of_nonneg_of_nonpos h hle]
  · rw [max_eq_right hge, max_eq_right]
    · ring
    · linarith only [mul_nonneg h hge]

/-- The single chain attains exactly the maximum over all dyadic indices. -/
theorem exactFold (n : ℕ) (x y : ℝ) :
    (∀ i < 2^n, score i x y ≤ fold n x y) ∧
    ∃ i < 2^n, score i x y = fold n x y := by
  induction n generalizing x with
  | zero =>
    constructor
    · intro i hi
      have hz : i = 0 := by simpa using hi
      simp [hz, score, fold]
    · exact ⟨0, by simp, by simp [score, fold]⟩
  | succ n ih =>
    let d : ℕ := 2 * 2^n - 1
    let h := max 0 (x + d * y)
    have hpow : 0 < (2:ℕ)^n := Nat.pow_pos (by decide)
    have hp (i : ℕ) (hi : i < 2^n) :
        max (score i x y) (score (d-i) x y) =
          (d : ℝ) * h + score i (x - 2*h) y :=
      pairFold i d (by unfold d; omega) x y
    obtain ⟨hub, j, hj, hjEq⟩ := ih (x - 2*h)
    rw [pow_succ, fold]
    have bound (i : ℕ) (hi : i < 2^n) :
        max (score i x y) (score (d-i) x y) ≤ (d : ℝ) * h + fold n (x - 2*h) y := by
      rw [hp i hi]
      exact add_le_add_left (hub i hi) _
    constructor
    · intro i hi
      by_cases hlo : i < 2^n
      · exact (le_max_left _ _).trans (bound i hlo)
      · have hr : d-i < 2^n := by unfold d; omega
        have he : d-(d-i) = i := by unfold d; omega
        have hr' := (le_max_right _ _).trans (bound (d-i) hr)
        rw [he] at hr'
        exact hr'
    · have hw := hp j hj
      rw [hjEq] at hw
      rcases le_total (score j x y) (score (d-j) x y) with hl | hr
      · rw [max_eq_right hl] at hw
        exact ⟨d-j, by unfold d; omega, hw⟩
      · rw [max_eq_left hr] at hw
        exact ⟨j, by omega, hw⟩

/-- The prefix and conflict cross-price maps both have explicit right inverses. -/
theorem rightInverses (m x y : ℝ) :
    (m*y + (m-1)*(x-2*y) + (m-2)*(y-x) = x ∧ y+(x-2*y)+(y-x) = 0) ∧
    (y+(x-y) = x) := by
  constructor
  · constructor <;> ring
  · ring

/-- A fractional allocation, including allocations using only parts of paths. -/
theorem capacity {k p : ℕ} (a : Fin k → Fin p → ℝ)
    (budget : ∀ j, ∑ i, a i j ≤ 1) :
    ∑ i, ∑ j, a i j ≤ (p : ℝ) := by
  rw [Finset.sum_comm]
  calc
    _ ≤ ∑ _j : Fin p, (1 : ℝ) := Finset.sum_le_sum fun j _ => budget j
    _ = _ := by simp

#print axioms pairFold
#print axioms exactFold
#print axioms rightInverses
#print axioms capacity

end PathOverlap
