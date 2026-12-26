import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The mean absolute sum for Haar coefficients bounded away from zero.
The two subtrees can use different coefficients, of arbitrary signs. -/
namespace HiddenWalk

noncomputable def fair (c : ℝ) (f : ℝ → ℝ) : ℕ → ℝ → ℝ
  | 0, x => f x
  | n+1, x => (fair c f n (x+c) + fair c f n (x-c))/2

noncomputable def tree : ℕ → (ℕ → ℝ) → ℝ → ℝ
  | 0, _, x => |x|
  | n+1, u, x => (tree n (fun j => u (2*j+1)) (x+u 0) +
                    tree n (fun j => u (2*j+2)) (x-u 0))/2

theorem stepAbs (x a c : ℝ) (ha : |c| ≤ |a|) :
    |x+c| + |x-c| ≤ |x+a| + |x-a| := by
  have h := abs_le.mp (show |c| ≤ |a| from ha)
  have upper : 2*|a| ≤ |x+a| + |x-a| := by
    rcases le_total 0 a with g|g
    · rw [abs_of_nonneg g]
      linarith only [le_abs_self (x+a), neg_le_abs (x-a)]
    · rw [abs_of_nonpos g]
      linarith only [neg_le_abs (x+a), le_abs_self (x-a)]
  rcases le_total 0 (x+c) with h1|h1 <;> rcases le_total 0 (x-c) with h2|h2
  · rw [abs_of_nonneg h1, abs_of_nonneg h2]
    linarith only [le_abs_self (x+a), le_abs_self (x-a)]
  · rw [abs_of_nonneg h1, abs_of_nonpos h2]
    linarith only [h.2, upper]
  · rw [abs_of_nonpos h1, abs_of_nonneg h2]
    linarith only [h.1, upper]
  · rw [abs_of_nonpos h1, abs_of_nonpos h2]
    linarith only [neg_le_abs (x+a), neg_le_abs (x-a)]

theorem spread (n : ℕ) (x a c : ℝ) (ha : |c| ≤ |a|) :
    fair c abs n (x+c) + fair c abs n (x-c) ≤
    fair c abs n (x+a) + fair c abs n (x-a) := by
  induction n generalizing x with
  | zero => exact stepAbs x a c ha
  | succ n ih =>
    simp only [fair]
    have first := ih (x+c)
    have last := ih (x-c)
    rw [show x-c+c=x+c-c by ring,
        show x+a+c=x+c+a by ring, show x+a-c=x-c+a by ring,
        show x-a+c=x+c-a by ring, show x-a-c=x-c-a by ring]
    rw [show x-c+c=x+c-c by ring] at last
    linarith only [first, last]

theorem dominate (n : ℕ) (u : ℕ → ℝ) (x c : ℝ) (hu : ∀ j, |c| ≤ |u j|) :
    fair c abs n x ≤ tree n u x := by
  induction n generalizing u x with
  | zero => exact le_refl _
  | succ n ih =>
    rw [fair, tree]
    have h := spread n x (u 0) c (hu 0)
    have a := ih (fun j => u (2*j+1)) (x+u 0) (fun j => hu _)
    have b := ih (fun j => u (2*j+2)) (x-u 0) (fun j => hu _)
    linarith only [h, a, b]

theorem second (n : ℕ) (x c : ℝ) :
    fair c (fun z => z^2) n x = x^2 + n*c^2 := by
  induction n generalizing x with
  | zero => simp [fair]
  | succ n ih => rw [fair, ih, ih, Nat.cast_succ]; ring

theorem fourth (n : ℕ) (x c : ℝ) :
    fair c (fun z => z^4) n x =
    x^4 + 6*n*x^2*c^2 + (3*(n : ℝ)^2-2*n)*c^4 := by
  induction n generalizing x with
  | zero => simp [fair]
  | succ n ih => rw [fair, ih, ih, Nat.cast_succ]; ring

theorem momentStep (n : ℕ) (x c t : ℝ) (ht : 0 ≤ t) :
    4*t^2*fair c (fun z => z^2) n x ≤
    8*t^3*fair c abs n x + fair c (fun z => z^4) n x := by
  induction n generalizing x with
  | zero =>
    simp only [fair]
    rcases le_total |x| (2*t) with h|h
    · have v := mul_le_mul_of_nonneg_left h (mul_nonneg (sq_nonneg t) (abs_nonneg x))
      rw [mul_assoc (t^2) |x| |x|, ← pow_two |x|, sq_abs] at v
      nlinarith only [v, sq_nonneg (x^2)]
    · have h2 := mul_self_le_mul_self (show 0 ≤ 2*t by linarith) h
      rw [← pow_two, ← pow_two |x|, sq_abs] at h2
      have a := mul_le_mul_of_nonneg_right h2 (sq_nonneg x)
      have b := mul_nonneg (pow_nonneg ht 3) (abs_nonneg x)
      nlinarith only [a, b]
  | succ n ih =>
    simp only [fair]
    linarith only [ih (x+c), ih (x-c)]

theorem treeLower (n : ℕ) (u : ℕ → ℝ) (c t : ℝ) (hu : ∀ j, |c| ≤ |u j|)
    (ht : 0 < t) (scale : t^2 = n*c^2) :
    t/8 ≤ tree n u 0 := by
  apply le_trans _ (dominate n u 0 c hu)
  have h := momentStep n 0 c t ht.le
  rw [second, fourth] at h
  have h4 := congrArg (fun z : ℝ => z^2) scale
  have p : 0 ≤ (n : ℝ)*c^4 := mul_nonneg (Nat.cast_nonneg n) (by rw [show 4 = 2 * 2 by decide, pow_mul]; exact sq_nonneg _)
  apply le_of_mul_le_mul_left _ (show 0 < t^3 from pow_pos ht 3)
  rw [← scale] at h
  change (t^2)^2 = ((n : ℝ)*c^2)^2 at h4
  ring_nf at h h4 p ⊢
  linarith only [h, h4, p]

#print axioms stepAbs
#print axioms spread
#print axioms dominate
#print axioms second
#print axioms fourth
#print axioms momentStep
#print axioms treeLower
end HiddenWalk
