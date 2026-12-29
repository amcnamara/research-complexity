/- Two local steps of the obstruction, over arbitrary index types.
   V labels the two shores, E the old coordinates (edges), Y the new
   coordinates and B the blocks of the given partition. -/
import Init
set_option autoImplicit false
namespace Overlap

abbrev Bits (V : Type) := V → Bool

variable {V E Y B : Type}

def mix (block : Y → B) (row : B → Bits Y) : Bits Y :=
  fun y => row (block y) y

/-- A product set is closed under arbitrary independent block choices. -/
def Box (block : Y → B) (test : Bits Y → Prop) : Prop :=
  ∀ row, (∀ b, test (row b)) → test (mix block row)

/-- If one bad mixture is determined by a group of labels, every
    accepting box misses at least one of its block patterns on that group. -/
theorem missing (block : Y → B) (enc : Bits V → Bits Y)
    (test : Bits Y → Prop) (box : Box block test)
    (domain : Bits V → Prop) (keep : V → Prop) (bad : B → Bits V)
    (fails : ∀ xs : B → Bits V, (∀ b, domain (xs b)) →
      (∀ b i, keep i → xs b i = bad b i) →
      ¬ test (mix block (fun b => enc (xs b)))) :
    ∃ b, ∀ x, domain x → test (enc x) → ¬ (∀ i, keep i → x i = bad b i) := by
  classical
  apply Classical.byContradiction
  intro h
  have avail : ∀ b, ∃ x, domain x ∧ test (enc x) ∧ ∀ i, keep i → x i = bad b i := by
    intro b
    apply Classical.byContradiction
    intro hn
    exact h ⟨b, fun x hx ht he => hn ⟨x, hx, ht, he⟩⟩
  let xs b := Classical.choose (avail b)
  have spec (b) := Classical.choose_spec (avail b)
  exact fails xs (fun b => (spec b).1) (fun b => (spec b).2.2)
    (box _ (fun b => (spec b).2.1))

/-- Absorb the common old offset and fixed colour into enc and dec.
    Only the left inverse equation on those old edge strings is used. -/
structure Presentation (V E Y B : Type) where
  p : E → V
  q : E → V
  pick : V → E
  shore : V → E → V
  own : ∀ v, shore v (pick v) = v
  block : Y → B
  enc : Bits E → Bits Y
  dec : Bits Y → Bits E
  back : ∀ x, dec (enc x) = x
  reads : Y → E → Prop
  uses : E → Y → Prop
  forward : ∀ x y j, (∀ e, reads j e → x e = y e) → enc x j = enc y j
  inverse : ∀ x y e, (∀ j, uses e j → x j = y j) → dec x e = dec y e

variable (r : Presentation V E Y B)

def data (side : E → V) (z : B → Bits V) : Bits E :=
  r.dec (mix r.block (fun b => r.enc (fun e => z b (side e))))

def label (z : B → Bits V) (v : V) : Bool :=
  data r (r.shore v) z (r.pick v)

def support (v u : V) : Prop :=
  ∃ j e, r.uses (r.pick v) j ∧ r.reads j e ∧ r.shore v e = u

theorem diagonal (z : B → Bits V) (v : V) (x : Bits V)
    (agree : ∀ b u, support r v u → z b u = x u) :
    label r z v = x v := by
  have eq : label r z v = r.dec (r.enc (fun e => x (r.shore v e))) (r.pick v) := by
    apply r.inverse
    intro j hj
    apply r.forward
    intro e he
    exact agree (r.block j) _ ⟨j, e, hj, he, rfl⟩
  rw [eq, r.back, r.own]

def valid (z : B → Bits V) : Prop :=
  ∀ e, label r z (r.p e) = data r r.p z e ∧
       label r z (r.q e) = data r r.q z e

/-- comp gives the component name of a vertex in a block forest. -/
def retains (comp : B → V → V) (e : E) : Prop :=
  ∀ j f, r.uses e j → r.reads j f →
    comp (r.block j) (r.p f) = comp (r.block j) (r.q f)

theorem transport (z : B → Bits V) (ok : valid r z)
    (comp : B → V → V)
    (flat : ∀ b u v, comp b u = comp b v → z b u = z b v)
    (e : E) (he : retains r comp e) : label r z (r.p e) = label r z (r.q e) := by
  rw [(ok e).1, (ok e).2]
  apply r.inverse
  intro j hj
  apply r.forward
  intro f hf
  exact flat _ _ _ (he j f hj hf)

/-- Equalities propagate along an undirected path of retained decoder edges. -/
inductive Linked (comp : B → V → V) : V → V → Prop where
  | edge (e : E) (he : retains r comp e) : Linked comp (r.p e) (r.q e)
  | symm {u v} : Linked comp u v → Linked comp v u
  | trans {u v w} : Linked comp u v → Linked comp v w → Linked comp u w

/-- Given closure of the marked part of the two supports and separation
    from pins, the two observations cannot lie in one retained component. -/
theorem incompatible (comp : B → V → V) (pin mark : V → Prop) (x y : V)
    (ok : ∀ z, (∀ b v, pin v → z b v = false) → valid r z)
    (closed : ∀ b u v, mark u → comp b u = comp b v →
      (support r x v ∨ support r y v) → mark v)
    (away : ∀ b u v, mark u → comp b u = comp b v → ¬ pin v)
    (hx : mark x) (hy : ¬ mark y) : ¬ Linked r comp x y := by
  classical
  let d : Bits V := fun v => decide (mark v)
  let z : B → Bits V := fun b v => decide (∃ u, mark u ∧ comp b u = comp b v)
  have flat : ∀ b u v, comp b u = comp b v → z b u = z b v := by
    intro b u v h
    simp [z, h]
  have pins : ∀ b v, pin v → z b v = false := by
    intro b v hv
    have h : ¬ ∃ u, mark u ∧ comp b u = comp b v := by
      rintro ⟨u, hu, e⟩
      exact away b u v hu e hv
    simp [z, h]
  have agree : ∀ b v, (support r x v ∨ support r y v) → z b v = d v := by
    intro b v h
    have iff : (∃ u, mark u ∧ comp b u = comp b v) ↔ mark v := by
      constructor
      · rintro ⟨u, hu, e⟩
        exact closed b u v hu e h
      · exact fun hv => ⟨v, hv, rfl⟩
    simp [d, z, iff]
  have walk : ∀ u v, Linked r comp u v → label r z u = label r z v := by
    intro u v h
    induction h with
    | edge e he => exact transport r z (ok z pins) comp flat e he
    | symm _ ih => exact ih.symm
    | trans _ _ ih jk => exact ih.trans jk
  intro path
  have eq := walk x y path
  rw [diagonal r z x d (fun b v h => agree b v (.inl h)),
      diagonal r z y d (fun b v h => agree b v (.inr h))] at eq
  simp [d, hx, hy] at eq

#print axioms missing
#print axioms diagonal
#print axioms transport
#print axioms incompatible
end Overlap
