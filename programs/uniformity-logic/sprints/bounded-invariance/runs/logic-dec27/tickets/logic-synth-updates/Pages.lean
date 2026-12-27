import Std

namespace Pages

-- old row, new row, column. One change opportunity at the diagonal.
def mix (a b : Nat → Bool) (i h : Nat) := if h < i then b h else a h

theorem rowFromEnds (r : Nat → Nat → Bool) (d j : Nat)
    (locked : ∀ i, i < d → i ≠ j → r i j = r (i+1) j)
    (i : Nat) (hi : i ≤ d) :
    r i j = mix (r 0) (r d) i j := by
  unfold mix
  have left : ∀ n, n ≤ d → n ≤ j → r n j = r 0 j := by
    intro n hd hj
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [← locked n (by omega) (by omega)]
      exact ih (by omega) (by omega)
  split
  · next h =>
      suffices ∀ n, i ≤ n → n ≤ d → r i j = r n j from this d hi (by omega)
      intro n hn hd
      induction n with
      | zero => have : i = 0 := by omega
                rw [this]
      | succ n ih =>
        by_cases hh : i = n+1
        · rw [hh]
        · rw [← locked n (by omega) (by omega)]
          exact ih (by omega) (by omega)
  · exact left i hi (by omega)

theorem validSweep (a b : Nat → Bool) (d i j : Nat)
    (suffix : d ≤ j → b j = a j) :
    mix a b 0 j = a j ∧ mix a b d j = b j ∧
    (i ≠ j → mix a b i j = mix a b (i+1) j) := by
  unfold mix
  refine ⟨by simp, ?_, ?_⟩
  · split
    · rfl
    · exact (suffix (by omega)).symm
  · intro h
    by_cases lt : j < i
    · simp [lt, show j < i+1 by omega]
    · simp [lt, show ¬ j < i+1 by omega]

-- The bank at parity i is the old page on edge i. A replacement may touch
-- only that bank. Thus the second page on edge i is the first on edge i+1.
def start (i : Nat) (j : Nat) := 2*j + i%2

theorem carry (r : Nat → Nat → Bool) (i j W : Nat)
    (locked : ∀ h, h < W → h%2 ≠ i%2 →
      r h (start (i+1) j) = r (h+1) (start (i+1) j))
    (others : ∀ h, h < W → h ≠ start (i+1) j →
      r h (start (i+1) j) = r (h+1) (start (i+1) j)) :
    r 0 (start (i+1) j) = r W (start (i+1) j) := by
  induction W with
  | zero => rfl
  | succ n ih =>
    have past := ih (fun h hh => locked h (by omega)) (fun h hh => others h (by omega))
    rw [past]
    by_cases he : n = start (i+1) j
    · apply locked n (by omega)
      unfold start at he
      omega
    · exact others n (by omega) he

theorem layout (i j p : Nat) (hj : j < p) :
    start i j < 2*p ∧ start (i+1) j < 2*p ∧
    start (i+2) j = start i j ∧ start (i+1) j ≠ start i j := by
  unfold start
  omega

#print axioms rowFromEnds
#print axioms validSweep
#print axioms carry
#print axioms layout
end Pages
