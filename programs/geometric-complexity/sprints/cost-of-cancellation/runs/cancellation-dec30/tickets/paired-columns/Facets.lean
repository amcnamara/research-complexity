import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Group.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic of the support difference used to expose all bounded
integer price rays. The gates here act on integer inputs. -/
namespace PriceFacets

def fold (y : ℤ) : ℕ → ℤ → ℤ
  | 0, x => x
  | n+1, x => fold y n |x - 2^n * y|

def step (B : ℕ) (x y : ℤ) : ℤ × ℤ :=
  let z := fold y B x
  let w := min z |z-y|
  (max y w, min y w)

def run (B : ℕ) : ℕ → ℤ → ℤ → ℤ
  | 0, _, y => y
  | n+1, x, y => run B n (step B x y).1 (step B x y).2

theorem foldBound (n : ℕ) (x y : ℤ) (lo : 0 ≤ x) (hi : x ≤ 2^n * y) :
    0 ≤ fold y n x ∧ fold y n x ≤ y := by
  induction n generalizing x with
  | zero =>
    simpa [fold] using And.intro lo hi
  | succ n ih =>
    rw [fold]
    refine ih _ (abs_nonneg _) ?_
    rw [pow_succ] at hi
    exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem foldZero (n : ℕ) (x : ℤ) (lo : 0 ≤ x) : fold 0 n x = x := by
  induction n with
  | zero => rfl
  | succ n ih => simpa [fold, abs_of_nonneg lo] using ih

/-- Even when the smaller coordinate is zero the step remains defined. -/
theorem stepBound (B : ℕ) (x y : ℤ) (lo : 0 ≤ y) (ord : y ≤ x) (hi : x ≤ 2^B) :
    0 ≤ (step B x y).2 ∧ (step B x y).2 ≤ (step B x y).1 ∧
    (step B x y).1 ≤ 2^B ∧ 2 * (step B x y).2 ≤ y := by
  by_cases h : y = 0
  · subst y
    simp [step, foldZero B x ord, abs_of_nonneg ord, max_eq_right ord, min_eq_left ord, ord, hi]
  · have bound : x ≤ 2^B * y := by
      have h₁ : (1:ℤ) ≤ y := by omega
      have h₂ : (0:ℤ) ≤ 2^B := by omega
      have h₃ := mul_le_mul_of_nonneg_left h₁ h₂
      linarith
    obtain ⟨a, b⟩ := foldBound B x y (by omega) bound
    dsimp [step]
    rw [abs_of_nonpos (sub_nonpos.mpr b)]
    omega

theorem loop (B n : ℕ) (x y : ℤ) (lo : 0 ≤ y) (ord : y ≤ x) (hi : x ≤ 2^B) :
    0 ≤ run B n x y ∧ 2^n * run B n x y ≤ y := by
  induction n generalizing x y with
  | zero => simp [run, lo]
  | succ n ih =>
    obtain ⟨u, v, w, half⟩ := stepBound B x y lo ord hi
    obtain ⟨p, q⟩ := ih _ _ u v w
    rw [run, pow_succ]
    exact ⟨p, by linarith⟩

theorem grid (B : ℕ) (x y : ℤ) (lo : 0 ≤ y) (ord : y ≤ x) (hi : x ≤ 2^B) :
    run B (B+1) x y = 0 := by
  obtain ⟨a, b⟩ := loop B (B+1) x y lo ord hi
  have h : (0:ℤ) < 2^B := pow_pos (by decide) _
  by_contra ne
  have e : (1:ℤ) ≤ run B (B+1) x y := by omega
  have u := mul_le_mul_of_nonneg_left e h.le
  rw [pow_succ] at b
  linarith

#print axioms foldBound
#print axioms stepBound
#print axioms loop
#print axioms grid

end PriceFacets
