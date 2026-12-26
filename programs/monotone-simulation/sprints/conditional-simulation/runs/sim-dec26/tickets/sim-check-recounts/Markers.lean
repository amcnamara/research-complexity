import Std

/-!
A retained score list can skip arbitrary global scores and repeat any one.
Prepend a virtual zero. Store the destination rank of each change to bit b.
-/
namespace RecountCheck

def cuts (b : Nat) : Nat → List Nat → List Nat
  | _, [] => []
  | z, x :: xs =>
    if z % 2 ≠ b ∧ x % 2 = b then x / 2 :: cuts b x xs else cuts b x xs

def readCuts (b z : Nat) (xs : List Nat) (t : Nat) :=
  ((cuts b z xs).filter (fun r => decide (2*r+b ≤ t))).length

theorem ordered (b z : Nat) (xs : List Nat) (h : (z :: xs).Pairwise (· ≤ ·)) :
    (cuts b z xs).Pairwise (· < ·) ∧ ∀ r ∈ cuts b z xs, z < 2*r+b := by
  induction xs generalizing z with
  | nil => simp [cuts]
  | cons x xs ih =>
    obtain ⟨hz, hs⟩ := List.pairwise_cons.mp h
    have hzx := hz x (by simp)
    obtain ⟨ord, bound⟩ := ih x hs
    rw [cuts]
    split
    · constructor
      · refine List.pairwise_cons.mpr ⟨?_, ord⟩
        intro r hr
        have := bound r hr
        omega
      · intro r hr
        rcases List.mem_cons.mp hr with h0 | h1
        · omega
        · exact Nat.lt_of_le_of_lt hzx (bound r h1)
    · exact ⟨ord, fun r hr => Nat.lt_of_le_of_lt hzx (bound r hr)⟩

theorem atStart (b z : Nat) (xs : List Nat) (h : (z :: xs).Pairwise (· ≤ ·)) :
    readCuts b z xs z = 0 := by
  have none : ∀ r ∈ cuts b z xs, ¬(decide (2*r+b ≤ z)) = true := by
    intro r hr
    simp [(ordered b z xs h).2 r hr]
  unfold readCuts
  rw [List.filter_eq_nil_iff.mpr none]
  rfl

theorem first (b z x t : Nat) (xs : List Nat) (h : x ≤ t) :
    readCuts b z (x :: xs) t = readCuts b x xs t +
      if z % 2 ≠ b ∧ x % 2 = b then 1 else 0 := by
  unfold readCuts
  rw [cuts]
  split
  · have hit : 2 * (x / 2) + b ≤ t := by omega
    simp [hit]
  · rfl

theorem retained (z t : Nat) (xs : List Nat) (h : (z :: xs).Pairwise (· ≤ ·))
    (member : t ∈ z :: xs) :
    readCuts 1 z xs t + z % 2 = readCuts 0 z xs t + t % 2 := by
  induction xs generalizing z with
  | nil => simp only [List.mem_singleton] at member; simp [member, readCuts, cuts]
  | cons x xs ih =>
    rcases List.mem_cons.mp member with rfl | ht
    · rw [atStart _ _ _ h, atStart _ _ _ h]
    have hs := (List.pairwise_cons.mp h).2
    have le : x ≤ t := by
      rcases List.mem_cons.mp ht with rfl | hm
      · exact Nat.le_refl _
      · exact (List.pairwise_cons.mp hs).1 t hm
    have key := ih x hs ht
    rw [first _ _ _ _ _ le, first _ _ _ _ _ le]
    split <;> split <;> omega

theorem lengths (z : Nat) (xs : List Nat) :
    (cuts 0 z xs).length ≤ (cuts 1 z xs).length + z % 2 ∧
    (cuts 1 z xs).length + z % 2 ≤ (cuts 0 z xs).length + 1 := by
  induction xs generalizing z with
  | nil => simp [cuts]; omega
  | cons x xs ih =>
    have := ih x
    rw [cuts, cuts]
    split <;> split <;> try simp only [List.length_cons]
    all_goals omega

#print axioms ordered
#print axioms retained
#print axioms lengths

end RecountCheck
