import Std

/-!
Select a single negative completion after comparing stopped prefixes.
The hypotheses supply compatible words simultaneously for each seed.
The list of descriptions need only be indexed by a type. It can be empty.
No probability space, machine construction or bound on list size is assumed
inside the proof of the selection rule.
-/
namespace SharedCheck

variable {Word Seed Machine : Type} [DecidableEq Word]

/-- The default is unused whenever the candidate list beats the catalogue. -/
def outside (yes : List Word) (defaultWord : Word) : List Word → Word
  | [] => defaultWord
  | x :: xs => if x ∈ yes then outside yes defaultWord xs else x

/-- Remove one matching catalogue entry per rejected distinct candidate. -/
theorem outside_spec (yes xs : List Word) (y : Word) (distinct : xs.Nodup)
    (large : yes.length < xs.length) :
    outside yes y xs ∈ xs ∧ outside yes y xs ∉ yes := by
  induction xs generalizing yes with
  | nil => simp at large
  | cons x xs ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp distinct
    rw [outside]
    split
    next hit =>
      have small : (yes.erase x).length < xs.length := by
        rw [List.length_erase_of_mem hit]
        have pos := List.length_pos_of_mem hit
        rw [List.length_cons] at large
        omega
      have same (zs : List Word) (h : x ∉ zs) :
          outside (yes.erase x) y zs = outside yes y zs := by
        induction zs with
        | nil => rfl
        | cons z zs step =>
          simp only [List.mem_cons, not_or] at h
          simp only [outside, List.mem_erase_of_ne (Ne.symm h.1), step h.2]
      have sub := ih (yes.erase x) rest small
      rw [same xs fresh] at sub
      have ne : outside yes y xs ≠ x := by
        intro hx
        exact fresh (hx ▸ sub.1)
      exact ⟨List.mem_cons_of_mem x sub.1, fun hm =>
        sub.2 ((List.mem_erase_of_ne ne).mpr hm)⟩
    next miss => exact ⟨List.mem_cons_self, miss⟩

structure Trace where
  reading : Nat
  later : Nat
  accepts : Prop

/-- At acceptance only the fact of acceptance on the mixture is needed. -/
inductive Replay (cap bill : Nat) (a b : Trace) : Prop
  | readStop (left : cap ≤ a.reading) (right : cap ≤ b.reading)
  | laterStop (low : a.reading < cap) (matched : a.reading = b.reading)
      (left : bill ≤ a.later) (right : bill ≤ b.later)
  | acceptingHalt (accepts : b.accepts)

def Pays (cap bill : Nat) (a b : Trace) : Prop :=
  cap ≤ min a.reading b.reading ∨
    (a.reading = b.reading ∧ a.reading < cap ∧ bill ≤ min a.later b.later)

/-- The choice takes a seed alone. The exceptional predicate is outside
the machine quantifier. Multiplicities of equal planted words are harmless.
The same size and distance assumptions cover a separate fallback pool. -/
theorem commonNegative
    (cap bill radius : Nat) (yes : List Word) (plant : Seed → Word)
    (pool : Seed → List Word) (good : Seed → Prop)
    (distance : Word → Word → Nat) (run : Machine → Word → Trace)
    (sound : ∀ m w, (run m w).accepts → w ∈ yes)
    (distinct : ∀ u, (pool u).Nodup)
    (large : ∀ u, yes.length < (pool u).length)
    (near : ∀ u z, z ∈ pool u → distance (plant u) z ≤ radius)
    (replay : ∀ u, good u → ∀ m z, z ∈ pool u →
      Replay cap bill (run m (plant u)) (run m z)) :
    ∃ f : Seed → Word, ∀ u,
      f u ∉ yes ∧ distance (plant u) (f u) ≤ radius ∧
        (good u → ∀ m, Pays cap bill (run m (plant u)) (run m (f u))) := by
  refine ⟨fun u => outside yes (plant u) (pool u), ?_⟩
  intro u
  obtain ⟨member, negative⟩ :=
    outside_spec yes (pool u) (plant u) (distinct u) (large u)
  refine ⟨negative, near u _ member, ?_⟩
  intro hu m
  cases replay u hu m _ member with
  | readStop x y => exact Or.inl (Nat.le_min.mpr ⟨x, y⟩)
  | laterStop low eq x y => exact Or.inr ⟨eq, low, Nat.le_min.mpr ⟨x, y⟩⟩
  | acceptingHalt h => exact False.elim (negative (sound m _ h))

#print axioms outside_spec
#print axioms commonNegative

end SharedCheck
