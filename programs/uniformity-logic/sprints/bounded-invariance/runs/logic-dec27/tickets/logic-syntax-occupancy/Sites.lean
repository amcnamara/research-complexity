import Std

namespace CommonWord

/- The instruction graph considered here has no requests. U,W are
   the reference heads and J can be anywhere after the initial cut. -/
structure Step (Q : Type) where
  q : Q
  u : Bool
  j : Bool
  w : Bool

structure Cut (Q : Type) where
  q : Q
  u : Nat
  j : Nat
  w : Nat

variable {Q : Type}
abbrev Table (Q : Type) := Q → Bool → Bool → Bool → Step Q

def read (A : Table Q) (x : Nat → Bool) (c : Cut Q) :=
  A c.q (x c.u) (x c.w)

def useBit (A : Table Q) (x : Nat → Bool) (c : Cut Q) :=
  read A x c false ≠ read A x c true

def nextCut (A : Table Q) (x : Nat → Bool) (c : Cut Q) : Cut Q :=
  let step := read A x c (x c.j)
  ⟨step.q, c.u+step.u.toNat, c.j+step.j.toNat, c.w+step.w.toNat⟩

def along (A : Table Q) (x : Nat → Bool) (c : Cut Q) : Nat → Cut Q
  | 0 => c
  | n+1 => nextCut A x (along A x c n)

def shift (a b : Cut Q) (k : Int) : Prop :=
  a.q = b.q ∧ a.u = b.u ∧ a.w = b.w ∧ (b.j : Int) - a.j = k

variable {A : Table Q} {x : Nat → Bool} {a b : Cut Q} {k : Int}

theorem same (C : shift a b k) : read A x a = read A x b := by
  unfold read
  rw [C.1, C.2.1, C.2.2.1]

theorem one (C : shift a b k) (ignored : ¬useBit A x a) :
    shift (nextCut A x a) (nextCut A x b) k := by
  have step : read A x a (x a.j) = read A x b (x b.j) := by
    rw [← same C]
    unfold useBit at ignored
    have flip := Classical.byContradiction ignored
    cases x a.j <;> cases x b.j <;> first | rfl | exact flip | exact flip.symm
  unfold nextCut
  rw [step]
  obtain ⟨_, u, w, h⟩ := C
  refine ⟨rfl, by simp [u], by simp [w], ?_⟩
  dsimp
  omega

theorem replay (n : Nat) (C : shift a b k)
    (ignored : ∀ i, i < n → ¬useBit A x (along A x a i)) :
    shift (along A x a n) (along A x b n) k := by
  induction n with
  | zero => exact C
  | succ n ih =>
    exact one (ih (fun i h => ignored i (by omega))) (ignored n (by omega))

theorem first (n : Nat) (C : shift a b k)
    (ignored : ∀ i, i < n → ¬useBit A x (along A x a i))
    (here : useBit A x (along A x a n)) :
    shift (along A x a n) (along A x b n) k ∧
    useBit A x (along A x b n) := by
  have r := replay n C ignored
  refine ⟨r, ?_⟩
  unfold useBit at here ⊢
  rw [← same r]
  exact here

/- Count offsets at the common sensitive instruction. The list
   middle contains the possible offsets in the closed interval.
   No exclusion is required for J outside the interval. -/
theorem capacity (xs ys : List Int) (distinct : xs.Nodup) (inSet : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp distinct
    have ha := inSet List.mem_cons_self
    have rest : xs ⊆ ys.erase a := by
      intro b hb
      have neq : b ≠ a := fun eq => fresh (eq ▸ hb)
      exact (List.mem_erase_of_ne neq).mpr (inSet (List.mem_cons_of_mem _ hb))
    have bound := ih _ tail rest
    rw [List.length_erase_of_mem ha] at bound
    have pos := List.length_pos_of_mem ha
    simp only [List.length_cons]
    omega

theorem placements (xs middle : List Int) (distinct : xs.Nodup)
    (D d : Nat) (sep : d ≤ D) (offset : Int)
    (span : ∀ h ∈ xs, (d : Int) - D ≤ h+offset ∧ h+offset ≤ D)
    (useSites : ∀ h ∈ xs, 0 ≤ h+offset → h+offset ≤ d → h+offset ∈ middle) :
    xs.length ≤ middle.length + 2 * (D-d) := by
  let left := (List.range (D-d)).map (fun i : Nat => -1-(i : Int))
  let right := (List.range (D-d)).map (fun i : Nat => (d : Int)+1+i)
  let ys := (middle ++ left ++ right).map (fun i => i-offset)
  have sub : xs ⊆ ys := by
    intro h hh
    apply List.mem_map.mpr
    refine ⟨h+offset, ?_, by omega⟩
    obtain ⟨lo, hi⟩ := span h hh
    rw [List.mem_append, List.mem_append]
    by_cases l : h+offset < 0
    · left; right
      exact List.mem_map.mpr ⟨(-1-(h+offset)).toNat, List.mem_range.mpr (by omega),
        by omega⟩
    by_cases r : (d : Int) < h+offset
    · right
      exact List.mem_map.mpr ⟨(h+offset-d-1).toNat, List.mem_range.mpr (by omega),
        by omega⟩
    exact Or.inl (Or.inl (useSites h hh (by omega) (by omega)))
  have bound := capacity xs ys distinct sub
  simp only [ys, List.length_map, List.length_append, left, right, List.length_range] at bound
  omega

#print axioms first
#print axioms placements

end CommonWord
