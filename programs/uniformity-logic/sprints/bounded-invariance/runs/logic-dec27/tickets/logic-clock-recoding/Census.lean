import Std

namespace ClockRecoding

/-- A finite block starts at index i. The next free interval starts at z. -/
def route (N i z : Nat) : List Bool → List (Nat × Bool)
  | [] => []
  | false :: xs => (z+i+1, false) :: route N (i+1) z xs
  | true :: xs => (z+2*N, true) :: route N (i+1) (z+2*N) xs

theorem range_bounds {N i z : Nat} {xs : List Bool} {a : Nat × Bool}
    (fits : i + xs.length ≤ N) (h : a ∈ route N i z xs) :
    z+i < a.1 ∧ a.1 ≤ z+2*N*xs.length := by
  induction xs generalizing i z with
  | nil => simp [route] at h
  | cons b xs ih =>
    simp only [List.length_cons, Nat.mul_succ] at *
    cases b <;> simp only [route, List.mem_cons] at h
    · rcases h with rfl | h
      · simp only
        omega
      · have := ih (i := i+1) (z := z) (by omega) h
        omega
    · rcases h with rfl | h
      · simp only
        omega
      · have := ih (i := i+1) (z := z+2*N) (by omega) h
        omega

theorem strict {N i z : Nat} {xs : List Bool} (fits : i + xs.length ≤ N) :
    (route N i z xs).Pairwise (fun a b => a.1 < b.1) := by
  induction xs generalizing i z with
  | nil => simp [route]
  | cons b xs ih =>
    simp only [List.length_cons] at fits
    have ht : i+1+xs.length ≤ N := by omega
    cases b <;> rw [route, List.pairwise_cons] <;> refine ⟨?_, ih ht⟩
    · intro a ha
      have := (range_bounds (z := z) ht ha).1
      simp only
      omega
    · intro a ha
      have := (range_bounds (z := z+2*N) ht ha).1
      simp only
      omega

def hits (out : List (Nat × Bool)) : List Nat :=
  (out.filter Prod.snd).map Prod.fst

def slots (N z : Nat) : Nat → List Nat
  | 0 => []
  | b+1 => (z+2*N) :: slots N (z+2*N) b

/-- Ordered equality for just the accepted indices, including the empty block. -/
theorem all_hits (N i z : Nat) (xs : List Bool) :
    hits (route N i z xs) = slots N z (xs.count true) := by
  induction xs generalizing i z with
  | nil => simp [hits, route, slots]
  | cons b xs ih =>
    cases b
    · change hits (route N (i+1) z xs) = _
      simp [ih, List.count_cons]
    · change (z+2*N) :: hits (route N (i+1) (z+2*N) xs) = _
      simp [ih, List.count_cons, slots]

theorem slot_form (N z b x : Nat) :
    x ∈ slots N z b ↔ ∃ s, 1 ≤ s ∧ s ≤ b ∧ x = z+2*N*s := by
  induction b generalizing z with
  | zero => simp [slots]; omega
  | succ b ih =>
    rw [slots, List.mem_cons, ih]
    constructor
    · rintro (rfl | ⟨s, hs, hb, rfl⟩)
      · exact ⟨1, by omega, by omega, by simp⟩
      · exact ⟨s+1, by omega, by omega, by rw [Nat.mul_succ]; omega⟩
    · rintro ⟨s, hs, hb, rfl⟩
      match s with
      | 0 => omega
      | 1 => simp
      | s+2 =>
        right
        exact ⟨s+1, by omega, by omega, by rw [Nat.mul_succ]; omega⟩

/-- Recover a count from two lower certificates with a known sum. -/
theorem paired_counts {x y c d N : Nat} (split : x+y = N)
    (claimed : c+d = N) (left : c ≤ x) (right : d ≤ y) :
    c = x ∧ d = y := by omega

/-- A sorted, positively certified sublist of full size cannot omit a point. -/
theorem full_census {α : Type} {seen truth : List α}
    (pos : seen.Sublist truth) (n : truth.length ≤ seen.length) :
    seen = truth := by
  exact pos.eq_of_length (Nat.le_antisymm pos.length_le n)

#print axioms range_bounds
#print axioms strict
#print axioms all_hits
#print axioms slot_form
#print axioms paired_counts
#print axioms full_census
end ClockRecoding
