import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The three readouts can include a nonnegative sum of measurement rows.
The common offset d is signed, and x and o can be any representatives. -/

namespace KernelDeficit
noncomputable section

variable {I : Type} [Fintype I]

def readRow (u x : I → ℝ) : ℝ := ∑ i, u i * x i

lemma splitRead (u x d : I → ℝ) :
    readRow u (x - d) = readRow u x - readRow u d := by
  simp only [readRow, Pi.sub_apply, mul_sub, Finset.sum_sub_distrib]

theorem sharedDeficit (a b v x o d : I → ℝ) (L ε : ℝ)
    (hL : 0 ≤ L) (bound : ∀ i, L * v i ≤ a i + b i)
    (hv : ∀ i, 0 ≤ v i) (hx : ∀ i, 0 ≤ x i) (ho : ∀ i, 0 ≤ o i)
    (atZero : readRow v (o - d) = 0)
    (atWord : readRow v (x - d) = ε)
    (scores : readRow a (x - d) + readRow b (x - d) ≤ ε) :
    (L - 1) * ε ≤ readRow a d + readRow b d := by
  rw [splitRead] at atZero atWord
  rw [splitRead, splitRead] at scores
  have origin : 0 ≤ readRow v o :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hv i) (ho i))
  have measure : ε ≤ readRow v x := by linarith
  have dom : L * readRow v x ≤ readRow a x + readRow b x := by
    unfold readRow
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_le_sum (fun i _ => ?_)
    rw [← mul_assoc, ← add_mul]
    exact mul_le_mul_of_nonneg_right (bound i) (hx i)
  linarith [mul_le_mul_of_nonneg_left measure hL]

/-- Independent of the number of other generators. The changed sign is the
first index in the group of four, and the second marginal stays fixed. -/
theorem exchange (p q r s a b c f t : ℝ)
    (slope : a - b = t) :
    (p + r) * a + (q + s) * a + (p + r) * c + (q + s) * f =
      (p * (a+c) + q * (a+f) + r * (b+c) + s * (b+f)) + (r+s)*t ∧
    (p + r) * b + (q + s) * b + (p + r) * c + (q + s) * f =
      (p * (a+c) + q * (a+f) + r * (b+c) + s * (b+f)) - (p+q)*t := by
  rw [← slope]
  constructor <;> ring

/-- Supports are fresh upper bounds at the two displaced points. -/
theorem supportLoss (B L ε lo hi s₁ s₂ : ℝ)
    (hL : 0 ≤ L)
    (mass : ε ≤ B * (lo + hi))
    (one : L * B * lo ≤ s₁) (two : L * B * hi - ε ≤ s₂) :
    (L - 1) * ε ≤ s₁ + s₂ := by
  have m := mul_le_mul_of_nonneg_left mass hL
  linarith

/-- Sum over all ordered pairs, allowing the diagonal if we charge it zero. -/
theorem uniformLoss (cost : I → ℝ) (g : ℝ)
    (pair : ∀ i j, i ≠ j → g ≤ cost i + cost j)
    (many : 2 ≤ Fintype.card I) :
    (Fintype.card I : ℝ) * g ≤ 2 * ∑ i, cost i := by
  classical
  have step (i : I) :
      (Fintype.card I : ℝ) * g ≤
      (Fintype.card I : ℝ) * cost i + (∑ j, cost j) + (g - 2 * cost i) := by
    have p (j : I) : g ≤ cost i + cost j + (if j = i then g - 2 * cost i else 0) := by
      by_cases e : j = i
      · rw [if_pos e, e]
        linarith
      · rw [if_neg e, add_zero]
        exact pair i j (Ne.symm e)
    have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => p j)
    simpa [Finset.sum_add_distrib] using h
  have tot := Finset.sum_le_sum (s := Finset.univ) (fun i _ => step i)
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at tot
  have two : (2 : ℝ) ≤ (Fintype.card I : ℝ) := by exact_mod_cast many
  have pos : 0 < (Fintype.card I : ℝ) - 1 := by linarith
  apply le_of_mul_le_mul_left _ pos
  linarith

#print axioms sharedDeficit
#print axioms exchange
#print axioms supportLoss
#print axioms uniformLoss

end
end KernelDeficit
