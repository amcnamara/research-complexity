import Std

namespace HalfClock

-- The copies run from 0 to n inclusive. x belongs to layer i in
-- the tail, y to layer i+1 in the head. p is the previous tail bit.
def Link (n : Nat) (x y : Nat → Bool) (p : Bool) : Prop :=
  y 0 = (x 0 && p) ∧ x n = y 0 ∧
  ∀ r, r < n → y (r+1) = x (r+1) ∧ x r = y (r+1)

theorem link (n : Nat) (x y : Nat → Bool) (p : Bool) :
    Link n x y p ↔
      ((∀ r, r ≤ n → x r = x 0 ∧ y r = x 0) ∧ (x 0 = true → p = true)) := by
  constructor
  · rintro ⟨top, last, next⟩
    have same (r : Nat) (hr : r ≤ n) : x r = x 0 := by
      induction r with
      | zero => rfl
      | succ i ih =>
        obtain ⟨a,b⟩ := next i hr
        rw [← a, ← b]
        exact ih (by omega)
    have y0 : y 0 = x 0 := last.symm.trans (same n (by omega))
    constructor
    · intro r hr
      refine ⟨same r hr, ?_⟩
      cases r with
      | zero => exact y0
      | succ i => exact (next i hr).1.trans (same _ hr)
    · intro on
      rw [y0, on] at top
      simpa using top.symm
  · rintro ⟨both, prev⟩
    refine ⟨?_, (both n (by omega)).1.trans (both 0 (by omega)).2.symm, ?_⟩
    · rw [(both 0 (by omega)).2]
      cases e : x 0 with
      | false => rfl
      | true => simp [prev e]
    · intro r hr
      obtain ⟨a,b⟩ := both (r+1) hr
      exact ⟨b.trans a.symm, (both r (by omega)).1.trans b.symm⟩

-- x 0 is a sentinel one. x K is forced off by the last backward row.
theorem prefix_time (x : Nat → Bool) (K : Nat) (start : x 0 = true)
    (last : x K = false)
    (mono : ∀ i, i < K → x (i+1) = true → x i = true) :
    ∃ t, t < K ∧ ∀ i, i ≤ K → (x i = true ↔ i ≤ t) := by
  induction K with
  | zero => simp [start] at last
  | succ k ih =>
    by_cases h : x k = true
    · refine ⟨k, by omega, fun i hi => ?_⟩
      constructor
      · intro on
        have : i ≠ k+1 := by intro e; rw [e, last] at on; contradiction
        omega
      · intro le
        have aux (j : Nat) : ∀ a, a+j = k → x a = true := by
          induction j with
          | zero => intro a e; rw [show a = k by omega]; exact h
          | succ d prior =>
            intro a e
            exact mono a (by omega) (prior (a+1) (by omega))
        exact aux (k-i) i (by omega)
    · obtain ⟨t, ht, init⟩ :=
        ih (Bool.eq_false_iff.mpr h) (fun i hi => mono i (by omega))
      refine ⟨t, by omega, fun i hi => ?_⟩
      by_cases eq : i = k+1
      · rw [eq, last]
        simp [show ¬ k+1 ≤ t by omega]
      · exact init i (by omega)

theorem markers (t i : Nat) (positive : 1 ≤ i) :
    (i-1 ≤ t ∧ ¬i ≤ t ↔ t+1 = i) ∧
    (i+1 ≤ t+1 ∧ ¬i+2 ≤ t+1 ↔ t = i) := by omega

#print axioms link
#print axioms prefix_time
#print axioms markers
end HalfClock
