import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Movement
open Finset

def level (a : ℕ → ℤ) (t : ℕ) := ∑ i ∈ range t, a i
def area (a : ℕ → ℤ) (r : ℕ) := ∑ i ∈ range r, level a (i+1)
def cost (a : ℕ → ℤ) (r : ℕ) := ∑ i ∈ range r, (4 + a i)
def pos (a g : ℕ → ℤ) (start : ℤ) (t : ℕ) := start + level a t - level g t
def moves (a : ℕ → ℤ) (r : ℕ) := ∀ i < r, -1 ≤ a i ∧ a i ≤ 1

-- Move all heads right once, then apply the stored movement, then
-- take 1+g left moves. The last check is the strongest left check.
theorem tick (a g : ℕ → ℤ) (s : ℤ) (i : ℕ)
    (bound : -1 ≤ a i) (glo : -1 ≤ g i) (ghi : g i ≤ 1)
    (atHead : 0 ≤ pos a g s i) :
    0 ≤ pos a g s i + 1 + a i ∧ 0 ≤ 1 + g i ∧ 1 + g i ≤ 2 ∧
    pos a g s i + 1 + a i - (1 + g i) = pos a g s (i+1) := by
  unfold pos at *
  unfold level at *
  rw [sum_range_succ, sum_range_succ]
  omega

-- With equal areas, legality on the selected tape (starting at zero)
-- forces equality of every proposal symbol.
theorem selected (a g : ℕ → ℤ) (r : ℕ) (same : area a r = area g r)
    (legal : ∀ t ≤ r, 0 ≤ pos a g 0 t) :
    ∀ i < r, a i = g i := by
  have order (i : ℕ) (hi : i ∈ range r) : level g (i+1) ≤ level a (i+1) := by
    have h := legal (i+1) (mem_range.mp hi)
    unfold pos at h
    omega
  have exactLevel : ∀ i ∈ range r, level g (i+1) = level a (i+1) :=
    (sum_eq_sum_iff_of_le order).mp same.symm
  intro i hi
  have next := exactLevel i (mem_range.mpr hi)
  have prev : level g i = level a i := by
    cases i with
    | zero => simp [level]
    | succ t => exact exactLevel t (mem_range.mpr (by omega))
  unfold level at next prev
  rw [sum_range_succ, sum_range_succ, prev] at next
  omega

theorem honest (a : ℕ → ℤ) (t : ℕ) : pos a a 0 t = 0 := by
  simp [pos]

theorem other (a g : ℕ → ℤ) (r t : ℕ) (s : ℤ) (buffer : 2*(r:ℤ) ≤ s)
    (am : moves a r) (gm : moves g r) (ht : t ≤ r) :
    0 ≤ pos a g s t := by
  have low : ∑ _i ∈ range t, (-1 : ℤ) ≤ level a t :=
    sum_le_sum (fun i hi => (am i (lt_of_lt_of_le (mem_range.mp hi) ht)).1)
  have high : level g t ≤ ∑ _i ∈ range t, (1 : ℤ) :=
    sum_le_sum (fun i hi => (gm i (lt_of_lt_of_le (mem_range.mp hi) ht)).2)
  simp only [sum_const, card_range, nsmul_eq_mul, mul_one, mul_neg] at low high
  unfold pos
  omega

theorem reset (a g : ℕ → ℤ) (s : ℤ) (r : ℕ) (fixed : cost a r = cost g r) :
    pos a g s r = s := by
  unfold cost at fixed
  rw [sum_add_distrib, sum_add_distrib] at fixed
  unfold pos level
  omega

-- Each pair of selector tapes has just the requested flag at one.
-- Attempting to move the coded side left must be legal for every bit.
theorem dispatch (wanted actual : ℕ → Bool) (width : ℕ)
    (legal : ∀ i < width, 0 < (if wanted i = actual i then 1 else 0 : ℕ)) :
    ∀ i < width, wanted i = actual i := by
  intro i hi
  by_contra h
  simpa [h] using legal i hi

-- Cost-3, cost-4 and cost-5 letters. Keep the exponential lower
-- bound under the recurrence once the five base cases are supplied.
theorem growth (A : ℕ → ℝ) (u c : ℝ) (root : u^5 = u^2 + u + 1)
    (step : ∀ h ≥ 8, A h = A (h-3) + A (h-4) + A (h-5))
    (base : ∀ h, 3 ≤ h → h < 8 → c*u^h ≤ A h) :
    ∀ h ≥ 3, c*u^h ≤ A h := by
  intro h
  induction h using Nat.strong_induction_on with
  | h h ih =>
    intro lo
    by_cases sm : h < 8
    · exact base h lo sm
    have eq : c*u^h = c*u^(h-3) + c*u^(h-4) + c*u^(h-5) := by
      calc
        _ = c*u^(h-5)*u^5 := by rw [mul_assoc, ← pow_add, Nat.sub_add_cancel (by omega : 5 ≤ h)]
        _ = _ := by
          rw [root, show h-3 = h-5+2 by omega, show h-4 = h-5+1 by omega,
            pow_add, pow_add]
          ring
    rw [eq, step h (by omega)]
    exact add_le_add (add_le_add (ih _ (by omega) (by omega)) (ih _ (by omega) (by omega)))
      (ih _ (by omega) (by omega))

#print axioms tick
#print axioms selected
#print axioms honest
#print axioms other
#print axioms reset
#print axioms dispatch
#print axioms growth
end Movement
