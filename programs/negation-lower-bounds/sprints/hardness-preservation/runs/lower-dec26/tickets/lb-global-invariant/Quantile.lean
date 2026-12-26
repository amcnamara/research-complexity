import Std

namespace CommonQuantile

-- For denominator n, the zero-based quantile j passes a cut on an
-- orbit iff more than j relabellings there pass it. For a pair of laws
-- an interval (b,a) below stores max on the right and min on the left.
def indices (ba : Nat × Nat) : List Nat :=
  List.range' ba.1 (ba.2 - ba.1)

theorem missed {ba : Nat × Nat} {j : Nat} :
    j ∈ indices ba ↔ ba.1 ≤ j ∧ j < ba.2 := by
  simp only [indices, List.mem_range'_1]
  omega

theorem covering {n : Nat} {v : List Nat} (covers : ∀ i, i < n → i ∈ v) :
    n ≤ v.length := by
  induction n generalizing v with
  | zero => omega
  | succ n ih =>
    have last := covers n (by omega)
    have rem : ∀ i, i < n → i ∈ v.erase n := by
      intro i hi
      rw [List.mem_erase_of_ne (by omega : i ≠ n)]
      exact covers i (by omega)
    have h := ih rem
    rw [List.length_erase_of_mem last] at h
    have pos : 0 < v.length := List.length_pos_of_mem last
    omega

theorem price {v : List (Nat × Nat)} {cap : Nat}
    (small : ∀ ba ∈ v, ba.2 - ba.1 ≤ cap) :
    (v.flatMap indices).length ≤ v.length * cap := by
  induction v with
  | nil => simp
  | cons a as ih =>
    have ha := small a (by simp)
    have ht := ih (fun b hb => small b (by simp [hb]))
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul]
    have e : (indices a).length = a.2 - a.1 := List.length_range'
    omega

theorem simultaneous {n cap : Nat} {v : List (Nat × Nat)}
    (small : ∀ ba ∈ v, ba.2 - ba.1 ≤ cap)
    (budget : v.length * cap < n) :
    ∃ j, j < n ∧ ∀ ba ∈ v, j < ba.2 → j < ba.1 := by
  apply Classical.byContradiction
  intro no
  have covers : ∀ j, j < n → j ∈ v.flatMap indices := by
    intro j hj
    apply Classical.byContradiction
    intro avoid
    apply no
    refine ⟨j, hj, ?_⟩
    intro ba hba ha
    by_cases h : j < ba.1
    · exact h
    · exact False.elim (avoid (List.mem_flatMap.mpr ⟨ba, hba, missed.mpr ⟨by omega, ha⟩⟩))
  have := covering covers
  have := price small
  omega

#print axioms missed
#print axioms covering
#print axioms price
#print axioms simultaneous
end CommonQuantile
