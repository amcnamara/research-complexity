import Std

namespace Rectangles

/- A cut accepts yes ranks at or above the cut. The missed words have
   rank below it. On the no side there is no error at a tie. -/
def misses (ys : List Nat) (a : Nat) := ys.countP (fun r => decide (r < a))
def leaks (ns : List Nat) (a : Nat) := ns.countP (fun r => decide (a < r))

private theorem firstRise (f : Nat → Nat) (e b : Nat)
    (start : f 0 ≤ e) (high : e < f b) :
    ∃ t < b, f t ≤ e ∧ e < f (t+1) := by
  induction b with
  | zero => omega
  | succ b ih =>
    by_cases h : f b ≤ e
    · exact ⟨b, by omega, h, high⟩
    obtain ⟨t, ht, lo, hi⟩ := ih (by omega)
    exact ⟨t, by omega, lo, hi⟩

/-- Assumption: no one cut meets both (possibly different) tolerances.
    The two lists of ranks may come from different weights, with repetitions. -/
theorem rectangle (ys ns : List Nat) (B ey en : Nat)
    (cap : ∀ r ∈ ns, r ≤ B)
    (blocked : ∀ a ≤ B, misses ys a ≤ ey → en < leaks ns a) :
    ∃ t < B,
      ey < (ys.filter (fun r => decide (r ≤ t))).length ∧
      en < (ns.filter (fun r => decide (t < r))).length ∧
      ∀ i ∈ ys.filter (fun r => decide (r ≤ t)),
      ∀ j ∈ ns.filter (fun r => decide (t < r)), i < j := by
  have nilLeaks (l : List Nat) (h : ∀ r ∈ l, r ≤ B) : leaks l B = 0 := by
    unfold leaks
    induction l with
    | nil => rfl
    | cons r l ih =>
      have le := h r (by simp)
      have rest := ih (fun z hz => h z (List.mem_cons_of_mem _ hz))
      simp [List.countP_cons, Nat.not_lt.mpr le, rest]
  have endMiss : ey < misses ys B := by
    by_cases p : misses ys B ≤ ey
    · have := blocked B (by omega) p
      have := nilLeaks ns cap
      omega
    · omega
  have init : misses ys 0 ≤ ey := by simp [misses]
  obtain ⟨t, ht, ok, high⟩ := firstRise (misses ys) ey B init endMiss
  have many := blocked t (by omega) ok
  refine ⟨t, ht, ?_, ?_, ?_⟩
  · simpa [misses, List.countP_eq_length_filter, Nat.lt_succ_iff] using high
  · simpa [leaks, List.countP_eq_length_filter] using many
  · intro i hi j hj
    have lo := (List.mem_filter.mp hi).2
    have big := (List.mem_filter.mp hj).2
    exact Nat.lt_of_le_of_lt (of_decide_eq_true lo) (of_decide_eq_true big)

theorem ordered (ys ns : List Nat) (B ey en a b : Nat)
    (blocked : ∀ x ≤ B, misses ys x ≤ ey → en < leaks ns x)
    (left : misses ys a ≤ ey) (right : leaks ns b ≤ en) (valid : b ≤ B) :
    a < b := by
  by_cases h : b ≤ a
  · have sub : misses ys b ≤ misses ys a := by
      unfold misses
      clear blocked left
      induction ys with
      | nil => simp
      | cons r rs ih =>
        simp only [List.countP_cons, decide_eq_true_eq]
        split <;> split <;> omega
    have := blocked b valid (by omega)
    omega
  · omega

#print axioms rectangle
#print axioms ordered
end Rectangles
