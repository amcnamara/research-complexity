import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Integer ternary lift. The sum over a suffix is defined by the
three-term recursion, and the sum over a side by its two allowed terms. -/
namespace TernaryLift

def Words : ℕ → Type
| 0 => Unit
| n+1 => Fin 3 × Words n

def count : (n : ℕ) → ℕ → Words n → ℤ
| 0, w, _ => w
| n+1, w, (i, x) =>
    if i = 0 then count n w x - count n (w / 2) x else count n (w / 2) x

def mass : (n : ℕ) → (Words n → ℤ) → ℤ
| 0, f => f ()
| n+1, f => mass n (fun x => f (0,x)) +
    mass n (fun x => f (1,x)) + mass n (fun x => f (2,x))

def slice : (n : ℕ) → (Words n → ℤ) → Words n → ℤ
| 0, f, _ => f ()
| n+1, f, (i, y) => slice n (fun x =>
    if i = 0 then f (1,x) + f (2,x)
    else if i = 1 then f (0,x) + f (2,x) else f (0,x) + f (1,x)) y

theorem slice_twice (n : ℕ) (f : Words n → ℤ) (y : Words n) :
    slice n (fun x => f x + f x) y = 2 * slice n f y := by
  induction n with
  | zero => simp [slice, two_mul]
  | succ n ih =>
    obtain ⟨i,y⟩ := y
    rw [slice, slice, ← ih]
    congr 1
    funext x
    split_ifs <;> ring

theorem width (n w : ℕ) (y : Words n) :
    slice n (count n w) y ≤ (w : ℤ) := by
  induction n generalizing w with
  | zero => simp [slice, count]
  | succ n ih =>
    obtain ⟨i,y⟩ := y
    by_cases h : i = 0
    · simp [slice, count, h, slice_twice]
      have := ih (w / 2) y
      omega
    · simpa [slice, count, h] using ih w y

theorem pointwise (n w : ℕ) (x : Words n) :
    let e := 3 * ((2:ℤ)^n * count n w x - w)
    1 - (4:ℤ)^n ≤ e ∧ e ≤ (4:ℤ)^n - 1 := by
  induction n generalizing w with
  | zero => simp [count]
  | succ n ih =>
    obtain ⟨i,x⟩ := x
    have a := ih w x
    have b := ih (w / 2) x
    have c : 2 * (↑(w / 2) : ℤ) ≤ w := by omega
    have d : (w : ℤ) ≤ 2 * (↑(w / 2) : ℤ) + 1 := by omega
    have p : (1:ℤ) ≤ 4^n := one_le_pow₀ (by decide)
    dsimp only at *
    rw [count, pow_succ, pow_succ]
    split_ifs <;> constructor <;> linarith

theorem nonnegative (n w : ℕ) (x : Words n) (h : (4:ℤ)^n ≤ 3*w+1) :
    0 ≤ count n w x := by
  by_contra! hn
  have he := (pointwise n w x).1
  have : (2:ℤ)^n * count n w x < 0 := mul_neg_of_pos_of_neg (by positivity) hn
  linarith

theorem sub (n : ℕ) (f g : Words n → ℤ) :
    mass n (fun x => f x - g x) = mass n f - mass n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [mass, ih]
    ring

theorem capacity (n w : ℕ) :
    (3:ℤ)^n * (w + 1 : ℤ) ≤ (2:ℤ)^n * mass n (count n w) + 4^n := by
  induction n generalizing w with
  | zero => simp [mass, count]
  | succ n ih =>
    have a := ih w
    have b := ih (w / 2)
    have h : (w : ℤ) + 1 ≤ 2 * ((↑(w / 2) : ℤ) + 1) := by omega
    have z := mul_le_mul_of_nonneg_left h (show 0 ≤ (3:ℤ)^n by positivity)
    simp [mass, count, sub, pow_succ]
    linarith

#print axioms width
#print axioms nonnegative
#print axioms capacity
end TernaryLift
