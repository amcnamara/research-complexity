import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card

/-!
Exact endpoint multiplicities and the circuit transcript construction.
Each gate may read the vertex and earlier gate values. Lists are newest first.
Bounds on gate support and printed sizes are proved in the accompanying note.
-/

namespace Multiplicity

variable {V : Type}

section Counts

open Finset
variable [Fintype V] [DecidableEq V] (S P : V → V) (s : V)

def outgoing := univ.filter (fun v => P (S v) = v)
def incoming := univ.filter (fun v => S (P v) = v)
def sources := outgoing S P \ incoming S P
def sinks := incoming S P \ outgoing S P
def extra := (sources S P).erase s
def others := extra S P s ∪ sinks S P

theorem balance : (sources S P).card = (sinks S P).card := by
  have eq : (outgoing S P).card = (incoming S P).card := by
    apply card_bij' (fun v _ => S v) (fun v _ => P v)
    · intro v hv
      simp only [outgoing, mem_filter] at hv
      simp [incoming, hv.2]
    · intro v hv
      simp only [incoming, mem_filter] at hv
      simp [outgoing, hv.2]
    · intro v hv
      exact (mem_filter.mp hv).2
    · intro v hv
      exact (mem_filter.mp hv).2
  have ho := card_sdiff_add_card_inter (outgoing S P) (incoming S P)
  have hi := card_sdiff_add_card_inter (incoming S P) (outgoing S P)
  rw [inter_comm] at hi
  unfold sources sinks
  omega

theorem counts (ps : P s = s) (ss : S s ≠ s) (back : P (S s) = s) :
    (sinks S P).card = (extra S P s).card + 1 ∧
    (others S P s).card = 2 * (extra S P s).card + 1 := by
  have hs : s ∈ sources S P := by simp [sources, outgoing, incoming, ps, ss, back]
  have pos := card_pos.mpr (show (sources S P).Nonempty from ⟨s, hs⟩)
  have erase : (extra S P s).card = (sources S P).card - 1 := card_erase_of_mem hs
  have dis : Disjoint (extra S P s) (sinks S P) := by
    refine disjoint_left.mpr ?_
    intro v h k
    exact (mem_sdiff.mp k).2 (mem_sdiff.mp (mem_erase.mp h).2).1
  unfold others
  rw [card_union_of_disjoint dis]
  have := balance S P
  omega

theorem certificates (ps : P s = s) (ss : S s ≠ s) (back : P (S s) = s) :
    ((others S P s).card = 1 →
      (extra S P s).card = 0 ∧ ∃ v, sinks S P = {v}) ∧
    ((others S P s).card = 3 →
      (sinks S P).card = 2 ∧ ∃ v, extra S P s = {v}) := by
  have ⟨_, _⟩ := counts S P s ps ss back
  rw [← card_eq_one, ← card_eq_one]
  omega

end Counts

abbrev Gate (V : Type) := V → List Bool → Bool

def trace (x : V) : List (Gate V) → List Bool
  | [] => []
  | f :: fs => f x (trace x fs) :: trace x fs

def update (x : V) : List (Gate V) → List Bool → List Bool
  | [], _ => []
  | f :: fs, z => f x z.tail :: update x fs z.tail

theorem fixed (x : V) (gs : List (Gate V)) (z : List Bool) :
    update x gs z = z ↔ z = trace x gs := by
  induction gs generalizing z with
  | nil => simp [update, trace, eq_comm]
  | cons f fs ih =>
    cases z with
    | nil => simp [update, trace]
    | cons b z =>
      simp only [update, trace, List.tail_cons, List.cons.injEq, ih]
      constructor
      · rintro ⟨h, rfl⟩
        exact ⟨h.symm, rfl⟩
      · rintro ⟨h, rfl⟩
        exact ⟨h.symm, rfl⟩

structure Label (V : Type) where
  x : V
  tag : Bool
  side : Bool
  gates : List Bool
  flag : Bool

variable (gs : List (Gate V))

def base (x : V) : Label V := ⟨x, false, false, List.replicate gs.length false, false⟩
def copy (x : V) (side : Bool) : Label V := ⟨x, true, side, trace x gs, false⟩
def accepts (x : V) : Prop := (trace x gs).headD false = true

def forward (S : V → V) (u : Label V) : Label V :=
  if u.tag then
    ⟨u.x, true, true, update u.x gs u.gates, !(u.gates.headD false) && !u.flag⟩
  else base gs (S u.x)

def backward (P : V → V) (v : Label V) : Label V :=
  if v.tag then ⟨v.x, true, false, v.gates, v.flag⟩ else base gs (P v.x)

theorem guard_eq (b d : Bool) : ((!b && !d) = d) ↔ b = true ∧ d = false := by
  cases b <;> cases d <;> decide

theorem edges (S P : V → V) (u v : Label V) :
    (forward gs S u = v ∧ backward gs P v = u) ↔
    (u = base gs u.x ∧ v = base gs (S u.x) ∧ P (S u.x) = u.x) ∨
    (accepts gs u.x ∧ u = copy gs u.x false ∧ v = copy gs u.x true) := by
  constructor
  · rintro ⟨rfl, h⟩
    rcases u with ⟨x, tag, t, z, d⟩
    cases tag
    · simp [forward, backward, base] at h
      rcases h with ⟨hx, rfl, rfl, rfl⟩
      simp [forward, base, hx]
    · simp [forward, backward, guard_eq, fixed] at h
      rcases h with ⟨rfl, rfl, out, rfl⟩
      simp [accepts, forward, copy, out, (fixed x gs (trace x gs)).mpr rfl]
  · rintro (⟨hu, hv, h⟩ | ⟨h, hu, hv⟩)
    · rw [hv, hu]
      simp [forward, backward, base, h]
    · rw [hv, hu]
      simp [accepts] at h
      simp [forward, backward, copy, h, (fixed u.x gs (trace u.x gs)).mpr rfl]

#print axioms balance
#print axioms counts
#print axioms certificates
#print axioms fixed
#print axioms edges

end Multiplicity
