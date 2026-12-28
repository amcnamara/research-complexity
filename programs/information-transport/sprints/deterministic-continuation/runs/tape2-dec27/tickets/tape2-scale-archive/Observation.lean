import Std

/-!
A common trajectory can be used at different points by different words.
At a fixed move number the only varying fields are the control, scanned
symbol and chosen width. The tape away from the head and the position may
depend arbitrarily on the move number.
-/

namespace ArchiveObservation

abbrev Word := List Bool

theorem distinct_le (xs ys : List Word)
    (diff : xs.Nodup) (inside : ∀ x ∈ xs, x ∈ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp diff
    have hx : x ∈ ys := inside x (by simp)
    have sub : ∀ z ∈ xs, z ∈ ys.erase x := by
      intro z hz
      have ne : z ≠ x := by
        intro h
        exact fresh (h ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (inside z (by simp [hz]))
    have len := ih (ys.erase x) tail sub
    rw [List.length_erase_of_mem hx] at len
    have pos : ys.length > 0 := by
      cases ys with
      | nil => simp at hx
      | cons _ _ => simp
    have add := Nat.add_le_add_right len 1
    rw [Nat.sub_add_cancel pos] at add
    exact add

theorem uniform (l : List Nat) (f : Nat → List Word) (k : Nat)
    (len : ∀ x, (f x).length = k) :
    (l.flatMap f).length = l.length * k := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    simp only [List.flatMap_cons, List.length_append, len, ih,
      List.length_cons, Nat.add_mul, Nat.one_mul, Nat.add_comm]

variable {Fixed : Type}

/-- The common fixed part at each move number carries the head position
    and all observed sites except for the current scanned cell. The decoder
    can be extended arbitrarily on unused observations. -/
def catalogue (frozen : Nat → Fixed)
    (decode : Fixed → Nat → Nat → Nat → Word) (R states symbols W : Nat) :=
  (List.range (R + 1)).flatMap fun i =>
    (List.range states).flatMap fun s =>
      (List.range symbols).flatMap fun g =>
        (List.range (W + 1)).map (decode (frozen i) s g)

theorem size (frozen : Nat → Fixed) (decode : Fixed → Nat → Nat → Nat → Word)
    (R states symbols W : Nat) :
    (catalogue frozen decode R states symbols W).length =
        (R+1) * (states * (symbols * (W+1))) := by
  unfold catalogue
  rw [uniform _ _ (states * (symbols * (W+1))), List.length_range]
  intro i
  rw [uniform _ _ (symbols * (W+1)), List.length_range]
  intro s
  rw [uniform _ _ (W+1), List.length_range]
  intro g
  simp

theorem classify (moves : Word → Nat) (R : Nat) (xs : List Word) :
    (∀ x ∈ xs, moves x ≤ R) ∨ ∃ x ∈ xs, R < moves x := by
  induction xs with
  | nil => exact .inl (by simp)
  | cons x xs tail =>
    rcases Nat.lt_or_ge R (moves x) with h | h
    · exact .inr ⟨x, by simp, h⟩
    rcases tail with all | ⟨y,hy,late⟩
    · apply Or.inl
      intro y hy
      rcases List.mem_cons.mp hy with eq | mem
      · exact eq.symm ▸ h
      exact all y mem
    exact .inr ⟨y, List.mem_cons_of_mem x hy, late⟩

theorem slow (frozen : Nat → Fixed) (decode : Fixed → Nat → Nat → Nat → Word)
    (moves : Word → Nat) (xs : List Word) (R states symbols W : Nat)
    (distinct : xs.Nodup)
    (recover : ∀ x ∈ xs, moves x ≤ R →
      ∃ s g k, s < states ∧ g < symbols ∧ k ≤ W ∧
        decode (frozen (moves x)) s g k = x)
    (more : (R+1) * (states * (symbols * (W+1))) < xs.length) :
    ∃ x ∈ xs, R < moves x := by
  rcases classify moves R xs with all | late
  case inr => exact late
  have sub : ∀ x ∈ xs, x ∈ catalogue frozen decode R states symbols W := by
    intro x hx
    have early : moves x ≤ R := all x hx
    obtain ⟨s,g,k,hs,hg,hk,dec⟩ := recover x hx early
    exact List.mem_flatMap.mpr ⟨moves x, List.mem_range.mpr (Nat.lt_succ_of_le early),
      List.mem_flatMap.mpr ⟨s, List.mem_range.mpr hs,
        List.mem_flatMap.mpr ⟨g, List.mem_range.mpr hg,
          List.mem_map.mpr ⟨k, List.mem_range.mpr (Nat.lt_succ_of_le hk), dec⟩⟩⟩⟩
  have cap := distinct_le _ _ distinct sub
  rw [size] at cap
  exact (Nat.not_le_of_gt more cap).elim

#print axioms ArchiveObservation.slow
end ArchiveObservation
