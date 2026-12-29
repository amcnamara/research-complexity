import Std

namespace Layout

variable {V D E : Type}

def source (s p : V → V) (z : V) : Prop := p z = z ∧ s z ≠ z ∧ p (s z) = z

def eligible (s p : V → V) (z x : V) : Prop :=
  x ≠ z ∧ ((p (s x) = x ∧ s (p x) ≠ x) ∨ (p (s x) ≠ x ∧ s (p x) = x))

-- No promise concerning off-path vertices is needed.
def pad (d : D) (s : V → V) (a : V × D) := (s a.1, d)

theorem paddedSource (d : D) (s p : V → V) (z : V) (h : source s p z) :
    source (pad d s) (pad d p) (z,d) := by
  simp [source,pad,h.1,h.2.1,h.2.2]

theorem padded (d : D) (s p : V → V) (z x : V) (e : D) :
    eligible (pad d s) (pad d p) (z,d) (x,e) ↔ e = d ∧ eligible s p z x := by
  by_cases he : e = d
  · subst e
    simp [eligible,pad]
  · simp [eligible,pad,he,Ne.symm he]

-- The tag-zero domain consists of a new source, one bridge and any
-- other tag-zero words. The original graph is in the tag-one domain.
inductive Point (V E : Type)
  | start
  | bridge
  | spare (u : E)
  | old (x : V)

open Point

def front (s : V → V) (z : V) : Point V E → Point V E
  | start => bridge
  | bridge => old z
  | spare u => spare u
  | old x => old (s x)

def back [DecidableEq V] (p : V → V) (z : V) : Point V E → Point V E
  | start => start
  | bridge => start
  | spare u => spare u
  | old x => if x = z then bridge else old (p x)

theorem stubSource [DecidableEq V] (s p : V → V) (z : V) :
    source (front s z) (back p z) (start : Point V E) := by
  simp [front,back,source]

theorem stubExact [DecidableEq V] (s p : V → V) (z : V)
    (h : source s p z) (a : Point V E) :
    eligible (front s z) (back p z) start a ↔ ∃ x, a = old x ∧ eligible s p z x := by
  cases a with
  | start => simp [eligible]
  | bridge => simp [eligible,front,back]
  | spare => simp [eligible,front,back]
  | old x =>
    by_cases hx : x = z
    · subst x
      simp [eligible,front,back,h.2.1,h.2.2]
    · by_cases e : s x = z
      · simp [eligible,front,back,hx,e,h.1,Ne.symm hx]
      · simp [eligible,front,back,hx,e]

-- Reciprocal updates of a single failure register. Even an error
-- only at the destination precludes every incident mutual edge.
abbrev Guard := Bool × Bool × Bool

def step (b : Bool) (r : Guard) : Guard := (b, r.1 && !r.2.2, r.2.1)

theorem clean (b c : Bool) (r u : Guard)
    (toU : step b r = u) (toR : step c u = r) :
    b = false ∧ c = false ∧ r = (false,false,false) ∧ u = (false,false,false) := by
  subst u
  obtain ⟨a,x,y⟩ := r
  revert toR
  cases b <;> cases c <;> cases a <;> cases x <;> cases y <;> decide

-- Only unanimity on the image is needed for a single reply.
theorem reply (answers : V → Prop) (label : V → Bool)
    (target : D → Prop) (first : D → Bool)
    (nonempty : ∃ x, answers x)
    (image : ∀ y, target y → ∃ x, answers x ∧ first y = label x)
    (r : Bool) (ok : ∀ b, (∀ y, target y → first y = b) → r = b) :
    ∃ x, answers x ∧ label x = r := by
  obtain ⟨x,hx⟩ := nonempty
  by_cases common : ∀ z, answers z → label z = label x
  · refine ⟨x,hx,(ok (label x) ?_).symm⟩
    intro y hy
    obtain ⟨z,hz,e⟩ := image y hy
    exact e.trans (common z hz)
  · apply Classical.byContradiction
    intro missing
    apply common
    intro z hz
    have no (v : V) (hv : answers v) : label v ≠ r := fun e => missing ⟨v,hv,e⟩
    have a := no x hx
    have b := no z hz
    cases r <;> cases ex : label x <;> cases ez : label z <;> simp_all

#print axioms clean
#print axioms reply

#print axioms paddedSource
#print axioms padded
#print axioms stubSource
#print axioms stubExact

end Layout
