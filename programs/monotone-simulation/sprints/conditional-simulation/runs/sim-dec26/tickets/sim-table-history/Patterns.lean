import Std.Tactic

/- A pattern specifies one of two links at some positions. A projection
   used on a top gives such a pattern by forgetting the non-pool labels. -/
namespace HistoryPatterns

abbrev Choice := List Bool
abbrev Pattern := List (Option Bool)

def cube : Nat → List Choice
  | 0 => [[]]
  | n+1 => ((cube n).map (false :: ·)) ++ ((cube n).map (true :: ·))

theorem sizeCube (n : Nat) : (cube n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [cube, ih, Nat.pow_succ, Nat.mul_two]

def hits : Pattern → Choice → Bool
  | [], [] => true
  | none :: p, _ :: x => hits p x
  | some b :: p, a :: x => (a == b) && hits p x
  | _, _ => false

def free (p : Pattern) : Nat := p.countP Option.isNone

theorem completions (p : Pattern) :
    (cube p.length).countP (hits p) = 2^(free p) := by
  induction p with
  | nil => rfl
  | cons a ps ih =>
    cases a with
    | none =>
      simp only [List.length_cons, cube, List.countP_append, List.countP_map]
      change (cube ps.length).countP (hits ps) + (cube ps.length).countP (hits ps) = _
      rw [ih]
      simp [free, List.countP_cons, Nat.pow_succ, Nat.mul_two]
    | some b =>
      cases b <;> simp only [List.length_cons, cube, List.countP_append, List.countP_map]
      · change (cube ps.length).countP (hits ps) + (cube ps.length).countP (fun _ => false) = _
        rw [ih]
        simp [free, List.countP_cons, List.countP_false]
      · change (cube ps.length).countP (fun _ => false) + (cube ps.length).countP (hits ps) = _
        rw [ih]
        simp [free, List.countP_cons, List.countP_false]

def mass (xs : List Choice) (ps : List Pattern) : Nat :=
  (ps.map fun p => xs.countP (hits p)).sum

theorem charge (x : Choice) (xs : List Choice) (ps : List Pattern) :
    mass (x :: xs) ps = mass xs ps + ps.countP (fun p => hits p x) := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    simp only [mass, List.map_cons, List.sum_cons, List.countP_cons] at *
    omega

theorem coverCost (ps : List Pattern) (xs : List Choice)
    (cover : ∀ x ∈ xs, ∃ p ∈ ps, hits p x = true) : xs.length ≤ mass xs ps := by
  induction xs with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    have pos : 0 < ps.countP (fun p => hits p x) :=
      List.countP_pos_iff.mpr (cover x (by simp))
    have tail := ih (fun y hy => cover y (List.mem_cons_of_mem _ hy))
    rw [charge, List.length_cons]
    omega

theorem cap (ps : List Pattern) (n b : Nat)
    (limit : ∀ p ∈ ps, p.length = n ∧ free p ≤ b) :
    mass (cube n) ps ≤ ps.length * 2^b := by
  induction ps with
  | nil => simp [mass]
  | cons p ps ih =>
    obtain ⟨len, price⟩ := limit p (by simp)
    have tail := ih (fun t ht => limit t (List.mem_cons_of_mem _ ht))
    have head : (cube n).countP (hits p) ≤ 2^b := by
      rw [← len, completions]
      exact Nat.pow_le_pow_right (by decide) price
    rw [List.length_cons, Nat.succ_mul]
    simp only [mass, List.map_cons, List.sum_cons] at *
    omega

theorem projectionCount (ps : List Pattern) (n k : Nat) (kn : k ≤ n)
    (cover : ∀ x ∈ cube n, ∃ p ∈ ps, hits p x = true)
    (pins : ∀ p ∈ ps, p.length = n ∧ k + free p ≤ n) :
    2^k ≤ ps.length := by
  have h := Nat.le_trans (coverCost ps (cube n) cover) (cap ps n (n-k) (by
    intro p hp
    obtain ⟨len, tight⟩ := pins p hp
    exact ⟨len, by omega⟩))
  rw [sizeCube] at h
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2^(n-k) from Nat.pow_pos (by decide))
  rw [← Nat.pow_add, Nat.add_sub_of_le kn]
  exact h

#print axioms completions
#print axioms projectionCount
end HistoryPatterns
