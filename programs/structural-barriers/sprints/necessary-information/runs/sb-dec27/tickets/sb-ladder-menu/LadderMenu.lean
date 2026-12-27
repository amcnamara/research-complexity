import Mathlib.Data.List.Pairwise
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Ordered ladder errors and the weighted risk of clipped prefixes. -/
namespace LadderMenu

/-- Each entry is a crossing position, including repeats for two bad edges. -/
def pairs : List ℕ → List (ℕ × ℕ)
  | a :: b :: xs => (a,b) :: pairs xs
  | _ => []

/-- Every horizontal error occurs exactly once in the pairs, in order. -/
theorem unpack : ∀ (xs : List ℕ), xs.length % 2 = 0 →
    (pairs xs).flatMap (fun p => [p.1,p.2]) = xs
  | [], _ => rfl
  | [_], h => by simp at h
  | a :: b :: xs, h => by
    have e : xs.length % 2 = 0 := by simp only [List.length_cons] at h; omega
    simp [pairs, unpack xs e]

/-- Number of intervening rung intervals containing rung j. -/
def covers (j : ℕ) (xs : List ℕ) : ℕ :=
  ((pairs xs).filter (fun p => decide (p.1 < j ∧ j ≤ p.2))).length

/-- Error of rung j, given no left end error and the face identities. -/
def parity (j : ℕ) (xs : List ℕ) : ℕ :=
  (xs.filter (fun x => decide (x < j))).length % 2

/-- Multiplicity is the prefix parity itself, so the intervals never overlap. -/
theorem rung (j : ℕ) : ∀ (xs : List ℕ),
    xs.length % 2 = 0 → xs.Pairwise (· ≤ ·) → covers j xs = parity j xs
  | [], _, _ => by simp [covers, pairs, parity]
  | [_], e, _ => by simp at e
  | a :: b :: xs, e, h => by
    have ev : xs.length % 2 = 0 := by simp only [List.length_cons] at e; omega
    obtain ⟨ha, hb⟩ := List.pairwise_cons.mp h
    have ab := ha b (by simp)
    have ih := rung j xs ev (List.pairwise_cons.mp hb).2
    unfold covers parity at ih ⊢
    by_cases lt : b < j
    · have lt' := lt_of_le_of_lt ab lt
      simp only [pairs, List.filter_cons, decide_eq_true_eq, lt, lt', not_le.mpr lt,
        and_false, if_true, if_false, List.length_cons]
      omega
    · have after : xs.filter (fun x => decide (x < j)) = [] := by
        apply List.filter_eq_nil_iff.mpr
        intro x hx
        have bx := (List.pairwise_cons.mp hb).1 x hx
        simp only [decide_eq_true_eq]
        omega
      rw [after] at ih
      by_cases aj : a < j
      · simp only [pairs, List.filter_cons, decide_eq_true_eq, aj, le_of_not_gt lt, lt,
          and_self, if_true, if_false, after, List.length_cons, ih]
        rfl
      · simp only [pairs, List.filter_cons, decide_eq_true_eq, aj, lt,
          false_and, if_false, after, ih]

open Finset

def total (g : ℕ → ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, g i

lemma nextTotal (g : ℕ → ℝ) (n : ℕ) :
    total g (n+1) = total g n + g n :=
  sum_range_succ g n

/-- Retain this conditional risk only if its inclusive prefix fits. -/
noncomputable def kept (g : ℕ → ℝ) (i : ℕ) : ℝ :=
  if total g (i+1) ≤ 1 then g i else 0

theorem clipped (g : ℕ → ℝ) (n : ℕ) :
    total (kept g) n ≤ min 1 (total g n) := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [nextTotal (kept g) n, kept]
    split
    next ok =>
      rw [min_eq_right ok, nextTotal g n]
      exact add_le_add_right (ih.trans (min_le_right _ _)) _
    next no =>
      rw [min_eq_left (le_of_not_ge no), add_zero]
      exact ih.trans (min_le_left _ _)

/-- Summation by parts without imposing any event independence. -/
theorem parts (g w : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ range n, w i * g i) =
    (∑ i ∈ range n, (w i - w (i+1)) * total g (i+1)) + w n * total g n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, ih, nextTotal g n]
    ring

/-- The deterministic weighted prefix estimate used in (7). -/
theorem weighted (g w : ℕ → ℝ) (n : ℕ) (stop : w n = 0)
    (mono : ∀ i < n, w (i+1) ≤ w i) :
    (∑ i ∈ range n, w i * kept g i) ≤
    ∑ i ∈ range n, (w i - w (i+1)) * min 1 (total g (i+1)) := by
  rw [parts (kept g) w n, stop, zero_mul, add_zero]
  refine sum_le_sum ?_
  intro i hi
  exact mul_le_mul_of_nonneg_left (clipped g (i+1)) (sub_nonneg.mpr (mono i (mem_range.mp hi)))

#print axioms nextTotal
#print axioms clipped
#print axioms parts
#print axioms weighted
#print axioms unpack
#print axioms rung
end LadderMenu
