import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

namespace LinearTape

/-- The coefficient of the additive loss on a finite path. -/
def tax (a : ℝ) : ℕ → ℝ
  | 0 => 0
  | r+1 => tax a r + a^r

theorem tax_pos (a : ℝ) (ha : 0 < a) (r : ℕ) : 0 < tax a (r+1) := by
  induction r with
  | zero => simp [tax]
  | succ i ih =>
    rw [tax]
    exact add_pos ih (pow_pos ha _)

theorem telescope (L : ℕ → ℝ) (a z : ℝ) (ha : 0 ≤ a) (r : ℕ)
    (steps : ∀ i < r, L i ≤ a * L (i+1) + z) :
    L 0 ≤ a^r * L r + tax a r * z := by
  induction r with
  | zero => simp [tax]
  | succ i ih =>
    have prev := ih fun j hj => steps j (Nat.lt_succ_of_lt hj)
    have bound := mul_le_mul_of_nonneg_left (steps i (Nat.lt_succ_self i))
      (pow_nonneg ha i)
    rw [tax, pow_succ]
    linarith

/-- At some balanced split the parent is expensive even after charging
    a times the log cost of the more expensive child. -/
theorem costly_split (L : ℕ → ℝ) (a z : ℝ) (ha : 0 ≤ a) (r : ℕ)
    (gap : a^r * L r + tax a r * z < L 0) :
    ∃ i < r, a * L (i+1) + z < L i := by
  by_contra missing
  apply (not_le_of_gt gap)
  apply telescope L a z ha r
  intro i hi
  exact le_of_not_gt (fun h => missing ⟨i,hi,h⟩)

/-- If the positive test misses a true point, its aggregate rank has
    decreased by at least the signed discrete success margin. -/
theorem failed (H k start stop ones : ℤ) (good : k ≤ ones)
    (miss : stop + ones < start + H - k + 1) :
    stop + (2*k - H) ≤ start := by omega

/-- A finite chain of failed extractions is impossible when successes
    round strictly upwards at the critical denominator. -/
theorem extract (U : ℕ → ℤ) (W : ℕ) (step : ℤ)
    (low : 0 ≤ U W) (cap : U 0 < (W : ℤ) * step) :
    ∃ i < W, U i < U (i+1) + step := by
  by_contra miss
  have iter : ∀ j ≤ W, U j + (j : ℤ) * step ≤ U 0 := by
    intro j
    induction j with
    | zero => simp
    | succ i ih =>
      intro h
      have h' : i < W := h
      have down : U (i+1) + step ≤ U i :=
        le_of_not_gt (fun bad => miss ⟨i,h',bad⟩)
      have old := ih (Nat.le_of_lt h')
      rw [Nat.cast_succ, add_mul, one_mul]
      linarith
  have := iter W le_rfl
  linarith

#print axioms tax_pos
#print axioms costly_split
#print axioms failed
#print axioms extract
end LinearTape
