import Std

/- The visit-level abstraction in image.md. Each local history supplies
   an input fragment and two snapshots of its own tile. Its entry
   and exit ports (states, sides, input symbols and residues) are fixed
   by the public schedule. This module checks the two join conditions. -/

namespace SparseImage

structure History (Tape : Type) where
  old : Tape
  new : Tape
  bits : List Bool

variable {Tile Port Tape : Type}

/-- A local simulation predicate can depend on the port, which includes
    the boundary sides. To exchange two blank intervals it must be the
    same predicate in both intervals. Exceptional tiles may have their
    own port flags and stay fixed. -/
structure Fits (n : Nat) (site : Nat → Tile) (port : Nat → Port) (blank : Tape)
    (valid : Port → History Tape → Prop) (run : Nat → History Tape) : Prop where
  localStep : ∀ i < n, valid (port i) (run i)
  first : ∀ i < n, (∀ j < i, site j ≠ site i) → (run i).old = blank
  consecutive : ∀ i j, i < j → j < n → site i = site j →
    (∀ k, i < k → k < j → site k ≠ site i) → (run i).new = (run j).old

/-- A permutation sending each tile to a tile, in the order of its
    visits, with the same public entry/exit data at each slot. -/
structure Swap (n : Nat) (site : Nat → Tile) (port : Nat → Port)
    (σ : Nat → Nat) : Prop where
  inv : ∀ i, σ (σ i) = i
  closed : ∀ i < n, σ i < n
  ports : ∀ i < n, port (σ i) = port i
  sites : ∀ i < n, ∀ j < n, site i = site j → site (σ i) = site (σ j)
  localOrder : ∀ i j, i < j → j < n → site i = site j → σ i < σ j

theorem swapFits {n : Nat} {site : Nat → Tile} {port : Nat → Port}
    {blank : Tape} {valid : Port → History Tape → Prop}
    {run : Nat → History Tape} {σ : Nat → Nat}
    (path : Fits n site port blank valid run) (s : Swap n site port σ) :
    Fits n site port blank valid (fun i => run (σ i)) := by
  constructor
  · intro i hi
    rw [← s.ports i hi]
    exact path.localStep _ (s.closed i hi)
  · intro i hi first
    have hi' := s.closed i hi
    apply path.first _ hi'
    intro j hj eq
    have near := s.sites j (by omega) (σ i) hi' eq
    have prev := s.localOrder j (σ i) hj hi' eq
    rw [s.inv] at near prev
    exact first _ prev near
  · intro i j lt hj same apart
    have hi : i < n := by omega
    have hi' := s.closed i hi
    have hj' := s.closed j hj
    have same' := s.sites i hi j hj same
    apply path.consecutive _ _ (s.localOrder i j lt hj same) hj' same'
    intro k left right eq
    have near := s.sites k (by omega) (σ i) hi' eq
    have above := s.localOrder (σ i) k left (by omega) eq.symm
    have below := s.localOrder k (σ j) right hj' (eq.trans same')
    rw [s.inv] at near above below
    exact apart (σ k) above below near

/-- None is the permanent input marker. If a visit consumed no bits,
    the first symbol is still the exit symbol. -/
def front (bits : List Bool) (last : Option Bool) : Option Bool :=
  match bits with
  | [] => last
  | b :: _ => some b

theorem front_append (u v : List Bool) (last : Option Bool) :
    front (u ++ v) last = front u (front v last) := by
  cases u <;> rfl

/-- A path is a list of consumed fragments, together with the current
    symbol before and after each. The marker is required at the end. -/
structure Part where
  entry : Option Bool
  bits : List Bool
  exit : Option Bool

inductive Joined : Option Bool → List Part → Prop where
  | done : Joined none []
  | step (p : Part) (ps : List Part) (matchesEntry : p.entry = front p.bits p.exit)
      (rest : Joined p.exit ps) : Joined p.entry (p :: ps)

def input (ps : List Part) := ps.flatMap Part.bits

theorem actualEntry {s : Option Bool} {ps : List Part} (h : Joined s ps) :
    front (input ps) none = s := by
  induction h with
  | done => rfl
  | step p ps matchesEntry _ ih =>
    change front (p.bits ++ input ps) none = p.entry
    rw [front_append, ih, matchesEntry]

/-- This reconstructs the exact suffix at every visit boundary. In
    particular, a symbol inspected during pauses is the actual bit
    advanced over later, even through arbitrarily many empty visits. -/
theorem actualExit {s : Option Bool} (pre post : List Part) (v : Part)
    (h : Joined s (pre ++ v :: post)) :
    front (input post) none = v.exit ∧ front (input (v :: post)) none = v.entry := by
  induction pre generalizing s with
  | nil =>
    simp only [List.nil_append] at h
    have first := actualEntry h
    cases h with
    | step _ _ _ rest => exact ⟨actualEntry rest, first⟩
  | cons a pre ih =>
    simp only [List.cons_append] at h
    cases h with
    | step _ _ _ rest => exact ih rest

inductive Replaced : List Part → List Part → Prop where
  | nil : Replaced [] []
  | cons {p q : Part} {ps qs : List Part}
      (same : p.entry = q.entry ∧ p.exit = q.exit ∧ q.entry = front q.bits q.exit)
      (tail : Replaced ps qs) : Replaced (p :: ps) (q :: qs)

/-- After replacing the fragments, matching entry and exit ports and
    a valid first symbol per fragment suffice to preserve the join. -/
theorem replaceBits {s : Option Bool} {ps qs : List Part} (h : Joined s ps)
    (repl : Replaced ps qs) :
    Joined s qs := by
  induction repl generalizing s with
  | nil => cases h; exact Joined.done
  | @cons p q ps qs rel _ ih =>
    cases h with
    | step _ _ _ tail =>
      rw [rel.1]
      apply Joined.step q qs rel.2.2
      rw [← rel.2.1]
      exact ih tail

#print axioms swapFits
#print axioms actualEntry
#print axioms actualExit
#print axioms replaceBits

end SparseImage
