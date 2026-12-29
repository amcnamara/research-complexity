import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Lift small finite differences from an approximant to exact identities
on rounded values, and reconstruct the integer quadratic from neighbours. -/

namespace SlackRound

def diff3 {R : Type} [Ring R] (f : ℤ → R) (i u : ℤ) :=
  f (i+3*u) - 3*f (i+2*u) + 3*f (i+u) - f i

def stencil {R : Type} [Ring R] (f : ℤ → R) (i : ℤ) :=
  f i - 2*f (i+1) + 2*f (i+3) - f (i+4)

lemma int_zero (v : ℤ) (h : |(v : ℝ)| < 1) : v = 0 := by
  have b : |v| < 1 := by exact_mod_cast h
  rw [abs_lt] at b
  omega

theorem rounded (g : ℤ → ℤ) (p : ℤ → ℝ) (i : ℤ) (e : ℝ)
    (close : ∀ x, i ≤ x → x ≤ i+3 → |(g x : ℝ) - p x| ≤ e)
    (small : |diff3 p i 1| + 8*e < 1) : diff3 g i 1 = 0 := by
  have a := abs_le.mp (close i le_rfl (by omega))
  have b := abs_le.mp (close (i+1) (by omega) (by omega))
  have c := abs_le.mp (close (i+2) (by omega) (by omega))
  have d := abs_le.mp (close (i+3) (by omega) le_rfl)
  have f := abs_lt.mp (show |diff3 p i 1| < 1-8*e by linarith)
  apply int_zero
  rw [abs_lt]
  simp only [diff3, mul_one, Int.cast_sub, Int.cast_add, Int.cast_mul,
    Int.cast_ofNat] at f ⊢
  constructor <;> linarith

theorem six (g : ℤ → ℤ) (p : ℤ → ℝ) (i : ℤ) (e : ℝ)
    (close : ∀ x, i ≤ x → x ≤ i+4 → |(g x : ℝ) - p x| ≤ e)
    (small : |stencil p i| + 6*e < 1) : stencil g i = 0 := by
  have a := abs_le.mp (close i le_rfl (by omega))
  have b := abs_le.mp (close (i+1) (by omega) (by omega))
  have c := abs_le.mp (close (i+3) (by omega) (by omega))
  have d := abs_le.mp (close (i+4) (by omega) le_rfl)
  have f := abs_lt.mp (show |stencil p i| < 1-6*e by linarith)
  apply int_zero
  rw [abs_lt]
  simp only [stencil, Int.cast_sub, Int.cast_add, Int.cast_mul,
    Int.cast_ofNat] at f ⊢
  constructor <;> linarith

theorem stride (g : ℤ → ℤ) (i : ℤ) (h : ∀ j, i ≤ j → j ≤ i+2 → stencil g j = 0) :
    diff3 g i 2 = 0 := by
  have a := h i le_rfl (by omega)
  have b := h (i+1) (by omega) (by omega)
  have c := h (i+2) (by omega) le_rfl
  unfold stencil at a b c
  unfold diff3
  ring_nf at a b c ⊢
  linarith

/-- g is indexed by distance w = h - t, with zero gap at w = 0. -/
theorem neighbors (g : ℤ → ℤ) (h : ℕ) (hz : g 0 = 0)
    (flat : ∀ i : ℤ, -1 ≤ i → i+3 ≤ h → diff3 g i 1 = 0) :
    2*g h = g 1 * h * (h+1 : ℤ) + g (-1) * h * (h-1 : ℤ) := by
  let R (x : ℤ) := g 1 * x * (x+1) + g (-1) * x * (x-1)
  let E (x : ℤ) := 2*g x - R x
  have zero : ∀ j : ℕ, j < h → E (j-1 : ℤ) = 0 ∧ E j = 0 ∧ E (j+1 : ℤ) = 0 := by
    intro j
    induction j with
    | zero =>
      intro
      norm_num [E, R, hz]
      constructor <;> ring
    | succ j ih =>
      intro hj
      obtain ⟨a,b,c⟩ := ih (by omega)
      rw [Nat.cast_succ, add_sub_cancel_right]
      refine ⟨b, c, ?_⟩
      have eq := flat ((j:ℤ)-1) (by omega) (by omega)
      simp only [diff3, mul_one] at eq
      ring_nf at eq
      dsimp [E, R] at a b c ⊢
      ring_nf at a b c ⊢
      linarith
  cases h with
  | zero => simp [hz]
  | succ j =>
    rw [Nat.cast_succ]
    exact sub_eq_zero.mp (zero j (by omega)).2.2

#print axioms rounded
#print axioms six
#print axioms stride
#print axioms neighbors
end SlackRound
