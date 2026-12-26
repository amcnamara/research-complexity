import Std

namespace LayerVotes

/-- A predicate switches at slot k. The reference positions are distinct.
    A contribution at position t has multiplicity c t. -/
def hit (k a : Nat) (c : Nat → Nat) (t : Nat) : Nat :=
  if t < k ∧ k ≤ t + a then c t else 0

theorem singleton (k cap : Nat) (c : Nat → Nat) (bound : ∀ t, c t ≤ cap)
    (ts : List Nat) (hd : ts.Nodup) :
    (ts.map (fun t => if t = k then c t else 0)).sum ≤ cap := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    obtain ⟨hn,ht⟩ := List.nodup_cons.mp hd
    simp only [List.map_cons, List.sum_cons]
    by_cases h : t = k
    · subst t
      have hz : ts.map (fun t => if t = k then c t else 0) = ts.map (fun _ => 0) := by
        apply List.map_congr_left
        intro x hx
        have nx : x ≠ k := by rintro rfl; contradiction
        simp [nx]
      rw [hz]
      have zero : (ts.map (fun _ => (0 : Nat))).sum = 0 := by
        clear ih hn ht hd hz
        induction ts with
        | nil => rfl
        | cons b bs ib => simpa using ib
      simpa [zero] using bound k
    · simpa [h] using ih ht

theorem switches (k cap : Nat) (c : Nat → Nat) (bound : ∀ t, c t ≤ cap)
    (ts : List Nat) (hd : ts.Nodup) (a : Nat) :
    (ts.map (hit k a c)).sum ≤ a * cap := by
  induction a with
  | zero =>
    clear hd
    induction ts with
    | nil => simp
    | cons b bs ib =>
      have h : hit k 0 c b = 0 := by unfold hit; split <;> omega
      simpa [h] using ib
  | succ a ih =>
    have splitCost : ∀ xs : List Nat,
        (xs.map (hit k (a+1) c)).sum ≤ (xs.map (hit k a c)).sum +
        (xs.map (fun t => if t = k-(a+1) then c t else 0)).sum := by
      intro xs
      induction xs with
      | nil => simp
      | cons t xs ix =>
        have hh : hit k (a+1) c t ≤ hit k a c t +
            (if t = k-(a+1) then c t else 0) := by
          unfold hit
          split <;> split <;> split <;> omega
        simp only [List.map_cons, List.sum_cons]
        omega
    rw [Nat.succ_mul]
    exact Nat.le_trans (splitCost ts)
      (Nat.add_le_add ih (singleton (k-(a+1)) cap c bound ts hd))

#print axioms singleton
#print axioms switches

end LayerVotes
