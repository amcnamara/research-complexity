import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
A strict choice can cost at most its own slack plus the error already
incurred on earlier inputs. The same control works for signed reuse.
-/
namespace Lift
variable {X : Type*}

/-- P bounds every relevant nonnegative slot slack pointwise.
The first signal uses the original gates, the second uses their derivatives. -/
inductive Pair (P : X → ℝ) : (X → ℝ) → (X → ℝ) → Prop
  | raw (f) : Pair P f f
  | add {a b c d} : Pair P a b → Pair P c d →
      Pair P (fun x => a x + c x) (fun x => b x + d x)
  | smul (k : ℝ) {a b} : Pair P a b →
      Pair P (fun x => k * a x) (fun x => k * b x)
  | tied {a b} : Pair P a b →
      Pair P (fun x => max (a x) 0) (fun x => max (b x) 0)
  | keep {a b} : Pair P a b → (∀ x, max (a x) 0 - a x ≤ P x) →
      Pair P (fun x => max (a x) 0) b
  | drop (a : X → ℝ) : (∀ x, max (a x) 0 ≤ P x) →
      Pair P (fun x => max (a x) 0) (fun _ => 0)

variable {P f g : X → ℝ}

theorem bound (h : Pair P f g) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ x, |f x - g x| ≤ C * P x := by
  induction h with
  | raw f => exact ⟨0, le_rfl, fun x => by simp⟩
  | @add a b c d _ _ u v =>
    obtain ⟨A, hA, ua⟩ := u
    obtain ⟨B, hB, vb⟩ := v
    refine ⟨A + B, add_nonneg hA hB, fun x => ?_⟩
    rw [add_mul, add_sub_add_comm]
    exact (abs_add_le _ _).trans (add_le_add (ua x) (vb x))
  | @smul k a b _ u =>
    obtain ⟨A, hA, ua⟩ := u
    refine ⟨|k| * A, mul_nonneg (abs_nonneg _) hA, fun x => ?_⟩
    rw [← mul_sub, abs_mul, mul_assoc]
    exact mul_le_mul_of_nonneg_left (ua x) (abs_nonneg _)
  | @tied a b _ u =>
    obtain ⟨A, hA, ua⟩ := u
    refine ⟨A, hA, fun x => ?_⟩
    obtain ⟨l, r⟩ := abs_le.mp (ua x)
    have nn := (abs_nonneg _).trans (ua x)
    change |max (a x) 0 - max (b x) 0| ≤ A * P x
    apply abs_le.mpr
    constructor
    · rcases le_total (b x) 0 with t | t
      · rw [max_eq_right t]
        linarith [le_max_right (a x) (0 : ℝ)]
      · rw [max_eq_left t]
        linarith [le_max_left (a x) (0 : ℝ)]
    · rcases le_total (a x) 0 with t | t
      · rw [max_eq_right t]
        linarith [le_max_right (b x) (0 : ℝ)]
      · rw [max_eq_left t]
        linarith [le_max_left (b x) (0 : ℝ)]
  | @keep a b _ e u =>
    obtain ⟨A, hA, ua⟩ := u
    refine ⟨A + 1, add_nonneg hA zero_le_one, fun x => ?_⟩
    obtain ⟨l, r⟩ := abs_le.mp (ua x)
    have m := le_max_left (a x) (0 : ℝ)
    rw [add_mul, one_mul]
    exact abs_le.mpr ⟨by linarith [e x], by linarith [e x]⟩
  | drop a e =>
    refine ⟨1, zero_le_one, fun x => ?_⟩
    rw [sub_zero, abs_of_nonneg (le_max_right _ _), one_mul]
    exact e x

/-- A single penalty implements domination everywhere, with all
contacts preserved wherever the strict choices are still valid. -/
theorem lift (h : Pair P f g) (H : X → ℝ) (hH : ∀ x, g x ≤ H x) :
    ∃ C : ℝ, 0 ≤ C ∧ (∀ x, f x - C * P x ≤ H x) ∧
      ∀ x, P x = 0 → g x = H x → f x - C * P x = H x := by
  obtain ⟨C, nn, e⟩ := bound h
  refine ⟨C, nn, fun x => ?_, fun x z c => ?_⟩
  · linarith [(abs_le.mp (e x)).2, hH x]
  · have eq := e x
    rw [z, mul_zero, abs_nonpos_iff, sub_eq_zero] at eq
    rw [z, mul_zero, sub_zero, eq, c]

#print axioms bound
#print axioms lift
end Lift
