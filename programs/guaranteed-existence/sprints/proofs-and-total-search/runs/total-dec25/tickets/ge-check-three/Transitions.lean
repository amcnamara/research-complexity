import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Abel

/-!
Fix one matrix column. Its h blocks have h+1 cut bits in order,
beginning at true and ending at false. The private padding has been
collapsed. A block with entry e is active only for x ≠ e.
-/
namespace CutCheck

open Finset

variable {K : Type*} [AddCommGroup K]

def jump (f g : ℕ → K) (y : ℕ → Bool) (k : ℕ) : K :=
  if y k then (if y (k+1) then 0 else f k)
  else (if y (k+1) then g k else 0)

def layer (h : ℕ) (w : K) (e : ℕ → Bool) (f g : ℕ → K)
    (x : Bool) (y : ℕ → Bool) : K :=
  (if x then w else 0) +
    ∑ k ∈ range h, if x = e k then 0 else jump f g y k

/-- A single fall determines any chosen falling value. Two surrounding
falls then determine the rising value. -/
theorem jumps (h : ℕ) (w : K) (D U : ℕ → K)
    (test : ∀ y : ℕ → Bool, y 0 = true → y h = false →
      w + ∑ k ∈ range h, jump D U y k = 0) :
    (∀ i < h, D i = -w) ∧ (∀ i, 0 < i → i+1 < h → U i = w) := by
  have down : ∀ i < h, D i = -w := by
    intro i hi
    let y := fun k : ℕ => decide (k ≤ i)
    have eq := test y (by simp [y]) (by simp [y, not_le.mpr hi])
    have single (k : ℕ) : jump D U y k = if i = k then D i else 0 := by
      rcases lt_trichotomy k i with lt | rfl | gt
      · simp [jump, y, lt.le, show k+1 ≤ i by omega, lt.ne']
      · simp [jump, y]
      · simp [jump, y, not_le.mpr gt, show ¬ k+1 ≤ i by omega, gt.ne]
    simp only [single, sum_ite_eq, mem_range, hi, if_true] at eq
    exact eq_neg_of_add_eq_zero_right eq
  refine ⟨down, ?_⟩
  intro i pos last
  let y := fun k : ℕ => decide (k < i ∨ k = i+1)
  have eq := test y (by simp [y, pos]) (by simp [y, show ¬ h < i by omega, last.ne'])
  have three (k : ℕ) : jump D U y k =
      (if i-1 = k then D (i-1) else 0) + (if i = k then U i else 0) +
      (if i+1 = k then D (i+1) else 0) := by
    rcases lt_trichotomy k (i-1) with lt | rfl | gt
    · simp [jump, y, show k < i by omega, show k+1 < i by omega,
        lt.ne', show i ≠ k by omega, show i+1 ≠ k by omega]
    · simp [jump, y, show i-1 < i by omega, Nat.sub_add_cancel pos,
        show i ≠ i-1 by omega, show i+1 ≠ i-1 by omega]
    rcases lt_trichotomy k (i+1) with lt | rfl | big
    · have : k = i := by omega
      subst k
      simp [jump, y, show i-1 ≠ i by omega]
    · simp [jump, y, show i-1 ≠ i+1 by omega, show ¬ i+1+1 < i by omega]
    · simp [jump, y, show ¬ k < i by omega, show ¬ k+1 < i by omega,
        big.ne, big.ne', show k ≠ i by omega, show i-1 ≠ k by omega, show i ≠ k by omega]
  have small : i-1 < h := by omega
  have mid : i < h := by omega
  simp only [three, sum_add_distrib, sum_ite_eq, mem_range, small, mid, last,
    if_true, down _ small, down _ last] at eq
  calc
    U i = (w + (-w + U i + -w)) + w := by abel
    _ = w := by rw [eq, zero_add]

/-- If toggling the column variable preserves the total on every cut setting,
all its falling and internal rising coefficients are uniquely prescribed. -/
theorem forced (h : ℕ) (w : K) (e : ℕ → Bool) (f g : ℕ → K)
    (same : ∀ y : ℕ → Bool, y 0 = true → y h = false →
      layer h w e f g true y = layer h w e f g false y) :
    (∀ i < h, f i = if e i then w else -w) ∧
    (∀ i, 0 < i → i+1 < h → g i = if e i then -w else w) := by
  let spin := fun (a : ℕ → K) (i : ℕ) => if e i then -a i else a i
  have test : ∀ y : ℕ → Bool, y 0 = true → y h = false →
      w + ∑ k ∈ range h, jump (spin f) (spin g) y k = 0 := by
    intro y start stop
    have eq := sub_eq_zero.mpr (same y start stop)
    simp only [layer, if_true, Bool.false_eq_true, if_false, zero_add, add_sub_assoc,
      ← sum_sub_distrib] at eq
    refine Eq.trans (congrArg (w + ·) (sum_congr rfl ?_)) eq
    intro k _
    cases he : e k <;> cases ha : y k <;> cases hb : y (k+1) <;>
      simp [jump, spin, he, ha, hb]
  obtain ⟨down, up⟩ := jumps h w (spin f) (spin g) test
  constructor
  · intro i hi
    specialize down i hi
    cases he : e i <;> simpa [spin, he] using down
  · intro i hi last
    specialize up i hi last
    cases he : e i
    · simpa [spin, he] using up
    · simpa [spin, he] using congrArg Neg.neg up

#print axioms jumps
#print axioms forced

end CutCheck
