import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CenteredSpan

open Matrix

-- Relation (71) is zero at a digit. A common coefficient then works
-- on that digit for every other short relation.
theorem correction (f g F G : ℝ) (hf : 0 < F)
    (h : F*g-G*f = 0) : g + (-f/F)*G = 0 := by
  apply mul_left_cancel₀ (ne_of_gt hf)
  rw [mul_add, ← mul_assoc F, mul_div_cancel₀ _ hf.ne']
  linarith

-- Distinct linear combinations of independent rows, distinguished by
-- at most b inner products on actual masks.
theorem count (k b r : ℕ) (hk : 0 < k)
    (signature : (Fin r → Fin (k+1)) → (Fin b → Fin (k^2+1)))
    (inj : Function.Injective signature) : r ≤ 2*b := by
  have h := Fintype.card_le_of_injective _ inj
  simp only [Fintype.card_fun, Fintype.card_fin] at h
  have base : k^2+1 ≤ (k+1)^2 := by nlinarith
  have bound := h.trans (Nat.pow_le_pow_left base b)
  rw [← pow_mul] at bound
  by_contra! bad
  exact not_lt_of_ge bound (Nat.pow_lt_pow_right (by omega : 1 < k+1) bad)

-- The union of both kinds of used labels and the exceptional
-- corner rows cannot exhaust the labels.
theorem spare (k b d used exceptional : ℕ)
    (small : 4*b < k) (hd : d ≤ 2*b)
    (hu : used ≤ 2*d) (he : exceptional ≤ 2*b-d) :
    used + exceptional < k := by omega

variable {S T : Type} [Fintype S] [Fintype T]

-- (75) is consistent for all coefficient values, and its product with
-- a column of U is independent of the chosen preimage.
omit [Fintype T] in
theorem existsRow (U : Matrix S T ℝ) (v : T → ℝ)
    (coeff : S → ℝ) (h : vecMul coeff U = v) (t : ℝ) :
    ∃ m : S → ℝ, vecMul m U = t • v := by
  exact ⟨t • coeff, by rw [vecMul_smul, h]⟩

theorem corner (U : Matrix S T ℝ) (m coeff d : S → ℝ) (v : T → ℝ)
    (t a τ : ℝ) (base : vecMul coeff U = v) (newRow : vecMul m U = t • v)
    (col : ∃ z, U.mulVec z = d) (correct : dotProduct coeff d = a + τ) :
    dotProduct m d - t*a = t*τ := by
  obtain ⟨z,rfl⟩ := col
  rw [dotProduct_mulVec, newRow, smul_dotProduct, smul_eq_mul]
  rw [dotProduct_mulVec, base] at correct
  rw [correct]
  ring

-- Local sign after summation in (68), without comparing any scales.
theorem signs {n : ℕ} (pieces : Fin n → ℝ) (base loss : ℝ)
    (nonneg : ∀ i, 0 ≤ pieces i) (h : 0 ≤ base)
    (total : loss = base + ∑ i, pieces i) : 0 ≤ loss := by
  rw [total]
  exact add_nonneg h (Finset.sum_nonneg (fun i _ => nonneg i))

#print axioms correction
#print axioms count
#print axioms spare
#print axioms existsRow
#print axioms corner
#print axioms signs
end CenteredSpan
