import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LastLabels

/-- The two independent pairs force a gap and control the relevant range. -/
theorem clipped (M α β p n : ℤ) (m : 1 ≤ M)
    (plain : 0 < M*(α-β)) (joint : 0 < M*(α-β)+p-n) :
    0 < α-β ∧ n < p+M*(α-β) := by
  constructor
  · by_contra! bad
    have := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ M by omega) bad
    omega
  · omega

/-- Test at one bin, including both exterior guards. -/
theorem bit (a b lower upper θ α β : ℤ)
    (width : upper = lower + (α-β)) (cut : θ = lower + α) :
    (b ≥ lower → α ≤ a-b → b ≥ upper ∨ (b ≥ lower ∧ a ≥ θ)) ∧
    (b < upper → a-b ≤ β → ¬(b ≥ upper ∨ (b ≥ lower ∧ a ≥ θ))) := by
  omega

/-- Price the residual output, a sequential wrapper and both regional gates. -/
theorem fused (s r : ℕ) (low high take keep vote : Bool) :
    max (2*s+low.toNat + 2*r)
        (min (2*s+high.toNat + 2*r)
          (max (2*s + (2*r+take.toNat))
            (min (2*s + (2*r+keep.toNat)) (2*s + (2*r+vote.toNat))))) =
      2*(s+r)+(low || (high && (take || (keep && vote)))).toNat := by
  cases low <;> cases high <;> cases take <;> cases keep <;> cases vote <;>
    simp [Bool.toNat] <;> omega

/-- Sum the upper-bit discrepancies. Post-step b controls next failure b. -/
noncomputable def partialSum (v : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => partialSum v n + v n

theorem sweep (gap δ post fail : ℕ → ℝ)
    (price : ∀ i, gap i ≤ δ i + fail i - post i)
    (order : ∀ i, fail (i+1) ≤ post i) (n : ℕ) :
    partialSum gap (n+1) + post n ≤ partialSum δ (n+1) + fail 0 := by
  induction n with
  | zero =>
    simp only [partialSum]
    linarith [price 0]
  | succ n ih =>
    rw [partialSum, show partialSum δ (n+1+1) = partialSum δ (n+1) + δ (n+1) from rfl]
    linarith [price (n+1), order n]

theorem obstruction (h M d cost first last : ℝ)
    (hm : M ≠ 0)
    (path : h*d + last ≤ h*cost + first) (pos : 0 < h) :
    d + (M/h)*((last-first)/M) ≤ cost := by
  have swap : (M/h)*((last-first)/M) = (last-first)/h := by
    rw [div_mul_div_comm, mul_comm M, mul_div_mul_right _ _ hm]
  rw [swap, add_comm, ← le_sub_iff_add_le, div_le_iff₀ pos]
  linarith

#print axioms clipped
#print axioms bit
#print axioms fused
#print axioms sweep
#print axioms obstruction
end LastLabels
