import Std.Tactic

namespace IntervalCensus

/-- Words of a fixed length are represented by their numerical values.
    Feasibility uses distinct words, irrespective of path multiplicity. -/
def listed (L : Nat → Prop) (xs : List Nat) : Prop :=
  xs.Pairwise (· < ·) ∧ ∀ x ∈ xs, L x

def feasible (L : Nat → Prop) (M t : Nat) : Prop :=
  t < M ∧ ∃ xs, listed L xs ∧ xs.length = t

/-- Minimize the reversed count field at fixed bit width. -/
theorem reversed (L : Nat → Prop) (M t : Nat) (ok : feasible L M t)
    (optimal : ∀ u, feasible L M u → M - 1 - t ≤ M - 1 - u) :
    ∀ u, feasible L M u → u ≤ t := by
  intro u hu
  have b := optimal u hu
  have tFits := ok.1
  have uFits := hu.1
  omega

/-- An unsaturated maximum cannot start above any accepted word.
    Prepending that word would exhibit a larger feasible count. -/
theorem consistent (L : Nat → Prop) (M t : Nat) (spare : t + 1 < M)
    (maximum : ∀ u, feasible L M u → u ≤ t)
    (x : Nat) (xs : List Nat) (valid : listed L (x :: xs))
    (len : (x :: xs).length = t) : L x ∧ ∀ y, L y → x ≤ y := by
  obtain ⟨ordered, members⟩ := valid
  refine ⟨members x (by simp), ?_⟩
  intro y yes
  apply Nat.le_of_not_lt
  intro smaller
  have better : feasible L M (t+1) := by
    refine ⟨spare, y :: x :: xs, ⟨?_, ?_⟩, ?_⟩
    · apply List.pairwise_cons.mpr
      refine ⟨?_, ordered⟩
      intro z hz
      rcases List.mem_cons.mp hz with rfl | h
      · exact smaller
      · exact Nat.lt_trans smaller ((List.pairwise_cons.mp ordered).1 z h)
    · intro z hz
      rcases List.mem_cons.mp hz with rfl | h
      · exact yes
      · exact members z h
    · rw [List.length_cons, len]
  exact Nat.not_succ_le_self t (maximum _ better)

#print axioms reversed
#print axioms consistent

end IntervalCensus
