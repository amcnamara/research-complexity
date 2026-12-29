import Mathlib.NumberTheory.DiophantineApproximation.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Differences of the real approximation and of the integer rounding
are u and v. The affine estimate is needed only on a bounded window. -/

namespace JointPattern

lemma tile (v : ℕ → ℤ) (L t : ℕ) (b : ℤ)
    (h : ∀ i, i+t ≤ L → v (i+t)-v i = b) (i m : ℕ) (fit : i+m*t ≤ L) :
    v (i+m*t)-v i = m*b := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Nat.succ_mul, ← Nat.add_assoc] at fit ⊢
    have last := h (i+m*t) fit
    have prev := ih (by omega)
    rw [Nat.cast_succ, add_mul, one_mul]
    omega

/-- On T+2 consecutive differences, a suitable local stride divides T.
The stride and its integer increment can vary from one window to another. -/
theorem slide (H T : ℕ) (hH : 0 < H) (common : ∀ t : ℕ, 0 < t → t ≤ H → t ∣ T)
    (u : ℕ → ℝ) (v : ℕ → ℤ) (b e r : ℝ)
    (close : ∀ i, i ≤ T+1 → |u i - (v i : ℝ)| ≤ 2*e)
    (affine : ∀ i t : ℕ, t ≤ H → i+t ≤ T+1 →
        |u (i+t) - u i - t*b| ≤ r)
    (gap : 4*e+r+1/((H:ℝ)+1) < 1) :
    v (T+1) - v 1 = v T - v 0 := by
  obtain ⟨t, hp, le, h⟩ := Real.exists_nat_abs_mul_sub_round_le b hH
  let a := round ((t:ℝ)*b)
  have step (i : ℕ) (hi : i+t ≤ T+1) : v (i+t)-v i = a := by
    have x := abs_le.mp (close (i+t) hi)
    have y := abs_le.mp (close i (by omega))
    have z := abs_le.mp (affine i t le hi)
    have s : |(t:ℝ)*b - a| ≤ 1/((H:ℝ)+1) := h
    have w := abs_le.mp s
    have f : |((v (i+t)-v i-a : ℤ) : ℝ)| < 1 := by
      push_cast
      rw [abs_lt]
      constructor <;> linarith
    have g : |v (i+t)-v i-a| < 1 := by exact_mod_cast f
    rw [abs_lt] at g
    omega
  obtain ⟨m, hm⟩ := common t hp le
  rw [Nat.mul_comm] at hm
  have x := tile v (T+1) t a step 0 m (by omega)
  have y := tile v (T+1) t a step 1 m (by omega)
  rw [← hm, zero_add] at x
  rw [← hm, Nat.add_comm] at y
  exact y.trans x.symm

/-- With A the common jump in first differences, subtracting A times
the argument leaves a constant T-step jump in values. -/
theorem jump (z : ℤ → ℤ) (T A i : ℤ)
    (h : (z (i+T+1) - z (i+T)) - (z (i+1) - z i) = A) :
    z (i+1+T)-z (i+1)-A*(i+1) = z (i+T)-z i-A*i := by
  rw [show i+1+T=i+T+1 by omega, mul_add, mul_one]
  omega

def rem (z : ℤ → ℤ) (T A B i : ℤ) := 2*T*z i - (A*i^2+B*i)

theorem periodic (z : ℤ → ℤ) (T A U i : ℤ) (h : z (i+T)-z i-A*i = U) :
    rem z T A (2*U-A*T) (i+T) = rem z T A (2*U-A*T) i := by
  unfold rem
  rw [show z (i+T) = z i + A*i + U by omega]
  ring

theorem forbidden (z : ℤ → ℤ) (T : ℤ) (pos : 0 < T)
    (h : |rem z T T 0 1| < T) : False := by
  unfold rem at h
  rw [abs_lt] at h
  norm_num at h
  rcases le_or_gt (z 1) 0 with hn|hp
  · nlinarith
  · have : 1 ≤ z 1 := by omega
    nlinarith

#print axioms slide
#print axioms jump
#print axioms periodic
#print axioms forbidden
end JointPattern
