import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Capacities count slots, never the weights of the paths occupying them.
Work before saturation. Zero and singleton cases are exact.
-/

namespace Ambiguity

/-- At a fixed interface, alternatives add and independent subpaths multiply.
Missing children can be filled with a one-slot leaf. -/
inductive Allocation (b : ℝ) : ℕ → ℕ → ℕ → Prop
  | leaf (h r : ℕ) (hr : r ≤ 1) : Allocation b h r r
  | join {h n : ℕ} (l r c d : Fin n → ℕ)
      (left : ∀ i, Allocation b h (l i) (c i))
      (right : ∀ i, Allocation b h (r i) (d i))
      (slots : ℕ) (fits : ∑ i, c i * d i ≤ slots)
      (rounds : (slots : ℝ) ≤ b * (↑(∑ i, c i * d i) : ℝ))
      (tiny : ∑ i, c i * d i ≤ 1 → slots ≤ ∑ i, c i * d i) :
      Allocation b (h+1) (∑ i, l i * r i) slots

lemma product_slots {b : ℝ} (hb : 1 ≤ b) {h l r c d total : ℕ}
    (ac : (c : ℝ) ≤ l * b ^ (h * Nat.log 2 l))
    (ad : (d : ℝ) ≤ r * b ^ (h * Nat.log 2 r))
    (fits : l * r ≤ total) :
    (↑(c * d) : ℝ) ≤ ↑(l * r) * b ^ (h * Nat.log 2 total) := by
  rw [Nat.cast_mul, Nat.cast_mul]
  have bb : 0 ≤ b := by linarith
  calc
    _ ≤ (l * b ^ (h * Nat.log 2 l)) * (r * b ^ (h * Nat.log 2 r)) :=
      mul_le_mul ac ad (Nat.cast_nonneg _) (mul_nonneg (Nat.cast_nonneg _) (pow_nonneg bb _))
    _ = l * (r : ℝ) * b ^ (h * (Nat.log 2 l + Nat.log 2 r)) := by
      rw [Nat.mul_add, pow_add]
      ring
    _ ≤ _ := by
      by_cases hl : l = 0
      · simp [hl]
      by_cases hr : r = 0
      · simp [hr]
      apply mul_le_mul_of_nonneg_left _ (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _))
      apply pow_le_pow_right₀ hb
      apply Nat.mul_le_mul_left
      apply Nat.le_log_of_pow_le (by decide)
      rw [pow_add]
      exact (Nat.mul_le_mul (Nat.pow_log_le_self 2 hl) (Nat.pow_log_le_self 2 hr)).trans fits

theorem slots_bound {b : ℝ} (hb : 1 ≤ b) {h m s : ℕ} (tree : Allocation b h m s) :
    m ≤ s ∧ (s : ℝ) ≤ m * b ^ (h * Nat.log 2 m) := by
  induction tree with
  | leaf h r hr =>
    simp [Nat.log_of_lt (show r < 2 by omega)]
  | @join h n l r c d _ _ slots fits rounds tiny hl hr =>
    let R := ∑ i, l i * r i
    let S := ∑ i, c i * d i
    have lower : R ≤ S :=
      Finset.sum_le_sum fun i _ => Nat.mul_le_mul (hl i).1 (hr i).1
    have raw : (S : ℝ) ≤ R * b ^ (h * Nat.log 2 R) := by
      unfold S R
      calc
        _ = ∑ i, (↑(c i * d i) : ℝ) := by rw [Nat.cast_sum]
        _ ≤ ∑ i, (↑(l i * r i) : ℝ) * b ^ (h * Nat.log 2 R) := by
          apply Finset.sum_le_sum
          intro i _
          exact product_slots hb (hl i).2 (hr i).2
            (Finset.single_le_sum (f := fun j => l j * r j) (fun _ _ => Nat.zero_le _)
              (Finset.mem_univ i))
        _ = _ := by rw [← Finset.sum_mul, ← Nat.cast_sum]
    refine ⟨lower.trans fits, ?_⟩
    change (slots : ℝ) ≤ R * b ^ ((h+1) * Nat.log 2 R)
    by_cases small : R < 2
    · simp only [Nat.log_of_lt small, Nat.mul_zero, pow_zero, mul_one] at raw ⊢
      have hs : S ≤ R := Nat.cast_le.mp raw
      exact Nat.cast_le.mpr ((tiny (show S ≤ 1 by omega)).trans hs)
    have hexp : h * Nat.log 2 R + 1 ≤ (h+1) * Nat.log 2 R := by
      rw [Nat.succ_mul]
      exact Nat.add_le_add_left (Nat.log_pos (by decide) (by omega)) _
    calc
      _ ≤ b * S := rounds
      _ ≤ b * (R * b ^ (h * Nat.log 2 R)) := mul_le_mul_of_nonneg_left raw (by linarith)
      _ = R * b ^ (h * Nat.log 2 R + 1) := by rw [pow_succ]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hb hexp) (Nat.cast_nonneg _)

lemma linear_growth {e : ℝ} (he : 0 ≤ e) (k : ℕ) (ht : 2 * k * e ≤ 1) :
    (1+e)^k ≤ 1 + 2 * k * e := by
  induction k with
  | zero => simp
  | succ k ih =>
    push_cast at ht ⊢
    have hn : 2 * k * e ≤ 1 := by linarith
    rw [pow_succ]
    apply le_trans (mul_le_mul_of_nonneg_right (ih hn) (show 0 ≤ 1+e by linarith))
    nlinarith [mul_le_mul_of_nonneg_right hn he]

/-- The menu precision can depend on an upper bound for the actual
number of paths. Overhead is at most a factor of two. -/
theorem fits_budget {e : ℝ} (he : 0 ≤ e) {h m s M : ℕ}
    (tree : Allocation (1+e) h m s) (hm : m ≤ M)
    (precision : 2 * (↑(h * Nat.log 2 M) : ℝ) * e ≤ 1) :
    m ≤ s ∧ s ≤ 2 * m := by
  obtain ⟨lower, upper⟩ := slots_bound (by linarith) tree
  have hle : h * Nat.log 2 m ≤ h * Nat.log 2 M :=
    Nat.mul_le_mul_left _ (Nat.log_mono_right hm)
  have hp : (1+e)^(h * Nat.log 2 m) ≤ 2 := by
    apply le_trans (pow_le_pow_right₀ (by linarith : 1 ≤ 1+e) hle)
    linarith [linear_growth he _ precision]
  have result := upper.trans (mul_le_mul_of_nonneg_left hp (Nat.cast_nonneg m))
  refine ⟨lower, Nat.cast_le (α := ℝ) |>.mp ?_⟩
  push_cast
  linarith

end Ambiguity

#print axioms Ambiguity.slots_bound
#print axioms Ambiguity.fits_budget
