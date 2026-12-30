import Mathlib.Data.Complex.Exponential
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The geometry is an explicit input: a split estimate from sections, and
   a projection estimate for one cell. This file checks their finite
   consequences, including the uniform bound for the projection sum. -/
namespace WinnerVolume

open Finset

/-- For a nonempty Boolean family split at a nonconstant bit, a and b
    are lower bounds in units of the (p+1)-st root of volume. -/
lemma splitPower (p : ℕ) {a b : ℝ} (hb : 0 ≤ b) (hle : b ≤ a) :
    (a+b)^(p+1) ≤ a^(p+1) + 2^(p+1) * a^p * b := by
  have ha := hb.trans hle
  induction p with
  | zero => simp only [zero_add, pow_one, pow_zero, mul_one]; linarith
  | succ p ih =>
    have e : (a+b)^(p+1) ≤ 2^(p+1) * a^(p+1) := by
      rw [← mul_pow]
      exact pow_le_pow_left₀ (add_nonneg ha hb) (by linarith) _
    rw [pow_succ (a+b) (p+1), pow_succ a (p+1), pow_succ (2:ℝ) (p+1)]
    have first := mul_le_mul_of_nonneg_right ih ha
    have second := mul_le_mul_of_nonneg_right e hb
    simp only [pow_succ a p] at first second ⊢
    linarith only [first, second]

variable {X : Type}

/-- Assumptions on volumes: a singleton gives at least one, and a
    coordinate split gives an end slab and a band of interior sections.
    The analytic estimate for the band is proved in the review. -/
def Slices (p : ℕ) (V : Finset X → ℝ) : Prop :=
  (∀ x, 1 ≤ V {x}) ∧
  ∀ A : Finset X, 1 < A.card → ∃ B C : Finset X,
    B ⊂ A ∧ C ⊂ A ∧ B.Nonempty ∧ C.Nonempty ∧ C.card ≤ B.card ∧
    A.card = B.card + C.card ∧
    ∀ a b : ℝ, 0 ≤ b → b ≤ a → a^(p+1) ≤ V B → b^(p+1) ≤ V C →
      a^(p+1) + 2^(p+1) * a^p * b ≤ V A

/-- No lower bound on affine dimension is needed in the induction. -/
theorem volumeLower {p : ℕ} {V : Finset X → ℝ} (slices : Slices p V)
    (A : Finset X) (ne : A.Nonempty) : (A.card : ℝ)^(p+1) ≤ V A := by
  classical
  induction A using Finset.strongInductionOn with
  | _ A ih =>
    rcases (Nat.succ_le_iff.mpr (Finset.card_pos.mpr ne)).eq_or_lt with h | h
    · have hc : A.card = 1 := h.symm
      obtain ⟨x, rfl⟩ := card_eq_one.mp hc
      simpa using slices.1 x
    obtain ⟨B, C, hb, hc, bn, cn, size, total, band⟩ := slices.2 A h
    have pos : 0 ≤ (C.card : ℝ) := Nat.cast_nonneg _
    have cmp : (C.card : ℝ) ≤ B.card := Nat.cast_le.mpr size
    rw [total, Nat.cast_add]
    exact (splitPower p pos cmp).trans
      (band B.card C.card pos cmp (ih B hb bn) (ih C hc cn))

/-- The determinant estimate for one projected s-simplex, including s = 0.
    Use consecutive exponential series bounds at R^2 and s. -/
theorem determinantTerm (R : ℝ) (d s : ℕ) (hs : s ≤ d) :
    (R * Real.sqrt s)^s / s.factorial ≤ Real.exp (((d : ℝ) + R^2)/2) := by
  have h₁ := Real.pow_div_factorial_le_exp (R^2) (sq_nonneg _) s
  have h₂ := Real.pow_div_factorial_le_exp s (Nat.cast_nonneg _) s
  apply le_of_sq_le_sq _ (Real.exp_nonneg _)
  calc
    _ = ((R^2)^s / (s.factorial : ℝ)) * ((s : ℝ)^s / s.factorial) := by
      rw [div_pow, ← pow_mul, Nat.mul_comm s 2, pow_mul, mul_pow R,
        Real.sq_sqrt (Nat.cast_nonneg _), mul_pow, div_mul_div_comm, sq (s.factorial : ℝ)]
    _ ≤ Real.exp (R^2) * Real.exp s :=
      mul_le_mul h₁ h₂ (div_nonneg (pow_nonneg (Nat.cast_nonneg _) _) (Nat.cast_nonneg _))
        (Real.exp_nonneg _)
    _ ≤ _ := by
      rw [sq (Real.exp _), ← Real.exp_add, ← Real.exp_add, Real.exp_le_exp]
      linarith only [show (s : ℝ) ≤ d from Nat.cast_le.mpr hs]

/-- Bound the sum of all coordinate projections after adding the box.
    The second binomial coefficient counts candidate projected simplices. -/
noncomputable def projectionSum (R : ℝ) (d : ℕ) : ℝ :=
  ∑ s ∈ range (d+1), (d.choose s : ℝ) *
    (((d+1).choose (s+1) : ℝ) * ((R * Real.sqrt s)^s / s.factorial))

theorem cellUpper (R : ℝ) (d : ℕ) :
    projectionSum R d ≤ 4^d * Real.exp (((d : ℝ) + R^2)/2) := by
  let U := Real.exp (((d : ℝ) + R^2)/2)
  have one (s : ℕ) (hs : s ∈ range (d+1)) :
      ((d+1).choose (s+1) : ℝ) * ((R * Real.sqrt s)^s / s.factorial) ≤ 2^d * U := by
    have det := determinantTerm R d s (Nat.le_of_lt_succ (mem_range.mp hs))
    have cb : ((d+1).choose (s+1) : ℝ) ≤ 2^d := by
      exact_mod_cast Nat.choose_succ_le_two_pow d (s+1)
    exact (mul_le_mul_of_nonneg_left det (Nat.cast_nonneg _)).trans
      (mul_le_mul_of_nonneg_right cb (Real.exp_nonneg _))
  calc
    _ ≤ ∑ s ∈ range (d+1), (d.choose s : ℝ) * (2^d * U) :=
      Finset.sum_le_sum fun s hs => mul_le_mul_of_nonneg_left (one s hs) (Nat.cast_nonneg _)
    _ = 4^d * U := by
      have sumc : ∑ s ∈ range (d+1), (d.choose s : ℝ) = 2^d := by
        exact_mod_cast Nat.sum_range_choose d
      rw [← Finset.sum_mul, sumc, ← mul_assoc, ← mul_pow]
      norm_num

/-- A finite cover whose individual volumes obey the projection
    bound has many cells when the family obeys the slice recurrence. -/
theorem cellCount {p : ℕ} {V : Finset X → ℝ} (slices : Slices p V)
    (A : Finset X) (ne : A.Nonempty) {C : Type} [Fintype C]
    (R : ℝ) (d : ℕ) (vol : C → ℝ)
    (cover : V A ≤ ∑ c, vol c) (bound : ∀ c, vol c ≤ projectionSum R d) :
    (A.card : ℝ)^(p+1) ≤
      Fintype.card C * (4^d * Real.exp (((d : ℝ) + R^2)/2)) := by
  refine (volumeLower slices A ne).trans (cover.trans ?_)
  simpa only [Finset.card_univ, nsmul_eq_mul] using
    Finset.sum_le_card_nsmul univ vol _ (fun c _ => (bound c).trans (cellUpper R d))

#print axioms volumeLower
#print axioms determinantTerm
#print axioms cellUpper
#print axioms cellCount

end WinnerVolume
