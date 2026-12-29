import Channel
import Banks

namespace Three.Crossing

/-- Re-evaluation with adjacent cuts, allowing a full copy in one
    direction. The common function at each level includes the given
    primary data and any effective, gated parameters. -/
theorem refresh {Level : Type} (x y z : Nat → Level) (p q : Nat)
    (small : p ≤ q + 1) (large : q ≤ p + 1)
    (gate : Nat → (Nat → Level) → Level)
    (ordered : ∀ j u v, (∀ i, i < j → u i = v i) → gate j u = gate j v)
    (truth : ∀ j, z j = gate j z)
    (forward : ∀ j, j < q → y j = gate j x)
    (backward : (∀ j, j < p → x j = gate j y) ∨ (p = q ∧ x = y)) :
    ∀ j, (j < p → x j = z j) ∧ (j < q → y j = z j) := by
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    have right (a : j < q) : y j = z j := by
      rw [forward j a, truth j]
      exact ordered j x z fun i hi => (ih i hi).1 (by omega)
    refine ⟨fun a => ?_, right⟩
    cases backward with
    | inl eq =>
      rw [eq j a, truth j]
      exact ordered j y z fun i hi => (ih i hi).2 (by omega)
    | inr eq =>
      rw [eq.2]
      exact right (eq.1 ▸ a)

/-- At arbitrary positions in the read orientation, only the
    central edge can have two positive mark predictions. -/
theorem support (i : Int) (a b : Bool)
    (past : a = true → i + 1 = 1 ∨ i + 1 = 2)
    (future : b = true → i = -1 ∨ i = 0)
    (both : a = true ∧ b = true) : i = 0 := by
  have h := past both.1
  have k := future both.2
  omega

/-- A two-position signal can be sent in either direction by
    combining the two shifted slot wires. -/
def pulse (x k : Int) (u : Bool) := decide (x = k) && u

theorem combine (x k dir : Int) (u : Bool) :
    (pulse x (k - dir) u || pulse x (k + 1 - dir) u) =
      (decide (x + dir = k ∨ x + dir = k + 1) && u) := by
  by_cases h : x + dir = k
  · have a : x = k - dir := by omega
    simp [pulse, h, a]
  by_cases g : x + dir = k + 1
  · have a : x = k + 1 - dir := by omega
    have b : x ≠ k - dir := by omega
    simp [pulse, g, a, b]
  have a : x ≠ k - dir := by omega
  have b : x ≠ k + 1 - dir := by omega
  simp [pulse, a, b, h, g]

/- A trace sees only the guarded vector. Records in this section are
   indexed in read order, which can vary independently at each gate. -/
open Channel

structure Tap where
  oldCode : Bits
  newCode : Bits
  raw : Bool
  a : Bool
  b : Bool
  c : Bool
  oldRead : Bool
  newRead : Bool
  changeMask : Bool
  useX : Bool
  useY : Bool
  reversed : Bool

structure Pair (t : Tap) : Prop where
  oldClean : clean t.oldCode
  newClean : clean t.newCode
  fwd : send t.raw t.b t.oldCode = t.newCode
  rev : back t.a t.c t.newCode = t.oldCode
  veto : t.a = true → t.b = true → t.useX = false ∧ t.useY = false

theorem precheck {t : Tap} (h : Pair t) :
    (t.useX && t.oldCode.1) = (t.useX && t.newCode.1) ∧
    (t.useY && t.oldCode.1) = (t.useY && t.newCode.1) := by
  have e := change _ _ _ _ _ _ h.oldClean h.newClean h.fwd h.rev
  exact Banks.guards _ _ _ _ fun ne => h.veto (e.2.1 ne).1 (e.2.1 ne).2

/-- These facts are available after reconstructing both traces
    with the supplied reads, before certifying any duplicate operand. -/
structure Syntax (t : Tap) : Prop where
  raw : t.raw = t.newRead
  stable : t.changeMask = false → t.oldRead = t.newRead ∧ t.b = false
  inactive : t.changeMask = true → t.useX = false ∧ t.useY = false ∧ t.b = true

theorem effective {t : Tap} (p : Pair t) (s : Syntax t)
    (useBit : Bool) (which : useBit = t.useX ∨ useBit = t.useY)
    (fromOld onOld : Bool) :
    (useBit && (if fromOld then t.oldCode.1 else t.newCode.1)) =
      (useBit && (if onOld then t.oldRead else t.newRead)) := by
  have e := change _ _ _ _ _ _ p.oldClean p.newClean p.fwd p.rev
  have hnew := e.1.trans s.raw
  cases m : t.changeMask with
  | false =>
    obtain ⟨eq, no⟩ := s.stable m
    have hold : t.oldCode.1 = t.newCode.1 := by
      apply Classical.byContradiction
      intro bad
      have h := (e.2.1 bad).2
      simp [no] at h
    simp [hold, hnew, eq]
  | true =>
    obtain ⟨u, v, _⟩ := s.inactive m
    rcases which with h|h
    · simp [h, u]
    · simp [h, v]

variable {I : Type}

def views (t : I → Tap) (real : Bool) (first : Bool) (i : I) :=
  let z := t i
  let useBit := if first then z.useX else z.useY
  let atOld := first != z.reversed
  useBit && (if real then (if atOld then z.oldRead else z.newRead)
                       else (if atOld then z.oldCode.1 else z.newCode.1))

/-- The correction hypothesis is conditional on *actual* legal views.
    In particular it is not needed to establish actual legality. -/
theorem restore_all (t : I → Tap)
    (p : ∀ i, Pair (t i)) (s : ∀ i, Syntax (t i))
    (valid : (I → Bool) → (I → Bool) → Prop)
    (supplied : valid (views t false true) (views t false false))
    (duplicate : valid (views t true true) (views t true false) →
      ∀ i, (t i).changeMask = true → (t i).c = (t i).oldRead) :
    valid (views t true true) (views t true false) ∧
    ∀ i, (t i).oldCode.1 = (t i).oldRead ∧ (t i).newCode.1 = (t i).newRead := by
  have same (first : Bool) : views t false first = views t true first := by
    funext i
    cases first
    · exact effective (p i) (s i) _ (Or.inr rfl) (false != (t i).reversed) _
    · exact effective (p i) (s i) _ (Or.inl rfl) (true != (t i).reversed) _
  rw [same true, same false] at supplied
  refine ⟨supplied, fun i => ?_⟩
  have d := p i
  have e := change _ _ _ _ _ _ d.oldClean d.newClean d.fwd d.rev
  have newVal := e.1.trans (s i).raw
  refine ⟨?_, newVal⟩
  cases m : (t i).changeMask with
  | true => exact (e.2.2.1 ((s i).inactive m).2.2).trans (duplicate supplied i m)
  | false =>
    obtain ⟨eq, no⟩ := (s i).stable m
    have he : (t i).oldCode.1 = (t i).newCode.1 := by
      apply Classical.byContradiction
      intro h
      have bad := (e.2.1 h).2
      simp [no] at bad
    exact he.trans (newVal.trans eq.symm)

#print axioms refresh
#print axioms support
#print axioms combine
#print axioms precheck
#print axioms effective
#print axioms restore_all
end Three.Crossing
