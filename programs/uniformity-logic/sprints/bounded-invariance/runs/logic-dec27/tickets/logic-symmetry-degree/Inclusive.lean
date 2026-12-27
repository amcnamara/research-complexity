import Std

namespace Inclusive

-- The clock is the one from logic-check-balance/Ranks.lean. The size
-- function and the closure under nonempty sums are specific to the cells.
def time (d j : Nat) := 2*j + 3 + (j+2)^d
def cost (c d j : Nat) := 2*c*(time d j + 1)^2
def bound (c d j : Nat) := if j = 0 then 0 else cost c d j

theorem positive {c : Nat} (hc : 0 < c) (d j : Nat) : 0 < cost c d j :=
  Nat.mul_pos (Nat.mul_pos (by decide) hc) (Nat.pow_pos (Nat.succ_pos _))

theorem increasing {i j c : Nat} (hc : 0 < c) (d : Nat) (lt : i < j) :
    cost c d i < cost c d j := by
  have pow := Nat.pow_le_pow_left (n := i+2) (m := j+2) (by omega) d
  apply Nat.mul_lt_mul_of_pos_left _ (Nat.mul_pos (by decide) hc)
  apply Nat.pow_lt_pow_left _ (by decide)
  unfold time
  omega

theorem one {c j : Nat} (hc : 0 < c) (d n : Nat) (hj : 0 < j) :
    cost c d j ≤ bound c d n ↔ j ≤ n := by
  unfold bound
  split
  · have := positive hc d j
    omega
  · rcases Nat.lt_trichotomy j n with lt | eq | gt
    · have := increasing hc d lt
      omega
    · simp [eq]
    · have := increasing hc d gt
      omega

-- W is exact disagreement at that cardinality.
def spectrum (W : Nat → Prop) (c d s : Nat) : Prop :=
  ∃ js : List Nat, js ≠ [] ∧ (∀ j ∈ js, 0 < j ∧ W j) ∧ s = (js.map (cost c d)).sum

theorem inclusive {c : Nat} (hc : 0 < c) (d n : Nat) (W : Nat → Prop) :
    (∃ s, 0 < s ∧ s ≤ bound c d n ∧ spectrum W c d s) ↔
      ∃ j, 0 < j ∧ j ≤ n ∧ W j := by
  constructor
  · rintro ⟨_, _, le, js, ne, all, rfl⟩
    cases js with
    | nil => contradiction
    | cons j js =>
      obtain ⟨hj, hit⟩ := all j (by simp)
      refine ⟨j, hj, (one hc d n hj).mp ?_, hit⟩
      rw [List.map_cons, List.sum_cons] at le
      exact Nat.le_trans (Nat.le_add_right _ _) le
  · rintro ⟨j, hj, le, hit⟩
    refine ⟨_, positive hc d j, (one hc d n hj).mpr le, [j], by simp, ?_, by simp⟩
    simpa using And.intro hj hit

#print axioms increasing
#print axioms one
#print axioms inclusive
end Inclusive
