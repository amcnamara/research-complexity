import Std

namespace Bypass

-- Gates are numbered in topological order. In the graph retained after
-- cutting the first gates, a chain goes through p into c without an
-- earlier split. The edge relation only needs to list retained wires.
abbrev Edges := Nat → Nat → Prop

inductive Chain (r : Edges) (c p : Nat) : Nat → Prop
  | endAt (edge : r p c) (only : ∀ k, r p k → k = c) : Chain r c p p
  | step {v u : Nat} (edge : r v u) (only : ∀ k, r v k → k = u)
      (before : u < c) (rest : Chain r c p u) : Chain r c p v

variable {r : Edges} {c p q u v : Nat}

private theorem forward (h : Chain r c p u) (e : r u v) (off : v ≠ c) :
    Chain r c p v := by
  cases h with
  | endAt _ only => exact False.elim (off (only _ e))
  | step _ only _ rest => rw [only _ e]; exact rest

private theorem entry (h : Chain r c p u) (e : r u c) : u = p := by
  cases h with
  | endAt => rfl
  | step _ only before _ => have := only _ e; omega

private theorem exitEdge (h : Chain r c p u) : ∃ k, r u k := by
  cases h with
  | endAt e _ => exact ⟨_,e⟩
  | step e _ _ _ => exact ⟨_,e⟩

-- f k x y is the signal at k with the two severed first gates
-- independently supplied x and y. All controls and other first gates
-- are now fixed. A changed nonsource has an earlier changed parent.
abbrev Signals := Nat → Bool → Bool → Bool
def Propagates (r : Edges) (i j : Nat) (f : Signals) : Prop :=
  ∀ k x y a b, f k x y ≠ f k a b →
    (k = i ∧ x ≠ a) ∨ (k = j ∧ y ≠ b) ∨
      ∃ l, l < k ∧ r l k ∧ f l x y ≠ f l a b

variable {f : Signals} {i j : Nat}

/-- Before the meeting, or on any two evaluations that agree there,
a changed vertex lies on an unbranched chain from a changed source. -/
theorem trace (flow : Propagates r i j f) (a : Chain r c p i)
    (b : Chain r c q j) (x y x' y' : Bool) (k : Nat)
    (off : k < c ∨ f c x y = f c x' y') (diff : f k x y ≠ f k x' y') :
    (x ≠ x' ∧ Chain r c p k) ∨ (y ≠ y' ∧ Chain r c q k) := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    have ne : k ≠ c := by
      intro eq
      subst k
      exact diff (off.resolve_left (by omega))
    rcases flow k x y x' y' diff with ⟨rfl,h⟩|⟨rfl,h⟩|⟨l,lt,e,d⟩
    · exact Or.inl ⟨h,a⟩
    · exact Or.inr ⟨h,b⟩
    have ok : l < c ∨ f c x y = f c x' y' :=
      off.imp_left (fun later => Nat.lt_trans lt later)
    rcases ih l lt ok d with ⟨h,g⟩|⟨h,g⟩
    · exact Or.inl ⟨h,forward g e ne⟩
    · exact Or.inr ⟨h,forward g e ne⟩

/-- A single meeting factors through unary functions of the two supplied
bits, the actual binary table at c, and a unary output. Downstream
fan-out is arbitrary. No independence of the uncut sources is assumed. -/
theorem factor (flow : Propagates r i j f) (a : Chain r c p i) (b : Chain r c q j)
    (pq : p ≠ q) (pc : p < c) (qc : q < c) (e : r p c) (g : r q c)
    (out : Nat) (sink : ∀ k, ¬r out k)
    (gate : Bool → Bool → Bool) (rule : ∀ x y, f c x y = gate (f p x y) (f q x y)) :
    ∃ A B D : Bool → Bool, ∀ x y, f out x y = D (gate (A x) (B y)) := by
  classical
  have lp (x y : Bool) : f p x y = f p x false := by
    apply Classical.byContradiction
    intro diff
    rcases trace flow a b _ _ _ _ _ (Or.inl pc) diff with ⟨h,_⟩|⟨_,h⟩
    · exact h rfl
    · exact pq (entry h e)
  have rq (x y : Bool) : f q x y = f q false y := by
    apply Classical.byContradiction
    intro diff
    rcases trace flow a b _ _ _ _ _ (Or.inl qc) diff with ⟨_,h⟩|⟨h,_⟩
    · exact pq (entry h g).symm
    · exact h rfl
  have same (x y u v : Bool) (agree : f c x y = f c u v) : f out x y = f out u v := by
    apply Classical.byContradiction
    intro diff
    rcases trace flow a b _ _ _ _ _ (Or.inr agree) diff with ⟨_,h⟩|⟨_,h⟩
    · obtain ⟨k,ek⟩ := exitEdge h
      exact sink k ek
    · obtain ⟨k,ek⟩ := exitEdge h
      exact sink k ek
  let D := fun t => decide (∃ u v, f c u v = t ∧ f out u v = true)
  refine ⟨fun x => f p x false, fun y => f q false y, D, ?_⟩
  intro x y
  change f out x y = D (gate (f p x false) (f q false y))
  rw [← lp x y, ← rq x y, ← rule]
  apply Bool.eq_iff_iff.mpr
  simp only [D, decide_eq_true_eq]
  constructor
  · intro h
    exact ⟨x,y,rfl,h⟩
  · rintro ⟨u,v,eq,h⟩
    exact (same u v x y eq).symm.trans h

#print axioms trace
#print axioms factor

end Bypass
