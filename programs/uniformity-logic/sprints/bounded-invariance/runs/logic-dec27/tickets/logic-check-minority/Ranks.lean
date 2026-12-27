import Std

namespace MinorityRanks

/-- The positive addition closure on a domain represented by its ranks. -/
inductive AddRank (n x : Nat) : Nat → Nat → Prop
  | seed (ok : x < n) : AddRank n x 0 x
  | step {y z} (prev : AddRank n x y z) (hy : y+1 < n) (hz : z+1 < n) :
      AddRank n x (y+1) (z+1)

theorem addition (n x y z : Nat) : AddRank n x y z ↔ x+y = z ∧ z < n := by
  constructor
  · intro h
    induction h with
    | seed h => exact ⟨rfl,h⟩
    | step _ _ _ ih => omega
  · induction y generalizing z with
    | zero =>
      rintro ⟨rfl,h⟩
      exact .seed h
    | succ y ih =>
      rintro ⟨rfl,h⟩
      exact .step (ih (z := x+y) (by omega)) (by omega) h

def Jump (n r s : Nat) := ∃ z, AddRank n r r z ∧ z+1 = s ∧ s < n

theorem jump (n r s : Nat) : Jump n r s ↔ s = 2*r+1 ∧ s < n := by
  unfold Jump
  simp only [addition]
  constructor
  · rintro ⟨z, eq, step, bound⟩
    omega
  · rintro ⟨e,h⟩
    exact ⟨2*r, by omega⟩

/-- The first coordinate is the zero-based index in the subsequence of
    the u selected points. The second coordinate is a full-domain rank. -/
inductive Hit (n u : Nat) : Nat → Nat → Prop
  | seed (point : 0 < u) (zero : 0 < n) : Hit n u 0 0
  | step {i r s} (prev : Hit n u i r) (point : i+1 < u) (next : Jump n r s) :
      Hit n u (i+1) s

theorem reach (n u i r : Nat) : Hit n u i r ↔ i < u ∧ r < n ∧ r+1 = 2^i := by
  constructor
  · intro h
    induction h with
    | seed => simp_all
    | step _ _ next ih =>
      rw [jump] at next
      rw [Nat.pow_succ]
      omega
  · induction i generalizing r with
    | zero =>
      rintro ⟨point, hr, e⟩
      rw [Nat.pow_zero] at e
      obtain rfl : r = 0 := by omega
      exact .seed point hr
    | succ i ih =>
      rintro ⟨point, hr, e⟩
      rw [Nat.pow_succ] at e
      have := Nat.two_pow_pos i
      exact .step (ih (r := 2^i-1) (by omega)) point ((jump _ _ _).mpr (by omega))

def passes (n u : Nat) := ∃ i r, Hit n u i r ∧ ¬∃ s, Jump n r s

theorem threshold {n : Nat} (pos : 0 < n) (u : Nat) :
    passes n u ↔ n < 2^u := by
  constructor
  · rintro ⟨i,r,seen,last⟩
    obtain ⟨lt,_,e⟩ := (reach _ _ _ _).mp seen
    have out : n ≤ 2*r+1 := by
      apply Nat.le_of_not_gt
      intro h
      exact last ⟨_, (jump n r _).mpr ⟨rfl,h⟩⟩
    have next : 2^(i+1) ≤ 2^u := Nat.pow_le_pow_right (by decide) lt
    rw [Nat.pow_succ] at next
    omega
  · intro large
    have lo := Nat.log2_self_le (n := n) (by omega)
    have hi := Nat.lt_log2_self (n := n)
    rw [Nat.pow_succ] at hi
    have idx : n.log2 < u := by
      have := Nat.le_log2 (n := n) (k := u) (by omega)
      omega
    have := Nat.two_pow_pos n.log2
    refine ⟨n.log2,2^n.log2-1,(reach _ _ _ _).mpr (by omega),?_⟩
    rintro ⟨s,linked⟩
    rw [jump] at linked
    omega

theorem both {n : Nat} (pos : 0 < n) (b : Nat) :
    passes n b ∧ passes n (n-b) ↔ n.log2 + 1 ≤ min b (n-b) := by
  have cut (u : Nat) : n < 2^u ↔ n.log2 + 1 ≤ u := by
    have := Nat.le_log2 (n := n) (k := u) (by omega)
    omega
  rw [threshold pos, threshold pos, cut, cut]
  omega

#print axioms addition
#print axioms jump
#print axioms reach
#print axioms threshold
#print axioms both
end MinorityRanks
