import Transport

/-! Cross the fixed-alphabet / host interface using one path per selected cell.
Import the historical transport lemmas at the pin in checks.md. -/
namespace HostRoutes
open CheckHost Finset

variable {V E Q X F : Type} [Fintype V] [Fintype E] [Fintype X] [Fintype F]
  [DecidableEq V] [DecidableEq E] [DecidableEq X] [DecidableEq F]

def pt {U : Type} [DecidableEq U] (u v : U) : Bit := if u = v then 1 else 0

-- In ZMod 2 incidence can be read in either direction.
inductive Walk (I : X → F → Bit) : X → X → (F → Bit) → Prop where
  | nil (u : X) : Walk I u u (fun _ => 0)
  | step {u v w : X} {p : F → Bit} (f : F)
      (hf : ∀ a, I a f = pt u a - pt v a) (tail : Walk I v w p) :
      Walk I u w (fun g => pt f g + p g)

omit [Fintype X] in
theorem ends {I : X → F → Bit} {u v : X} {p : F → Bit} (h : Walk I u v p) (a : X) :
    bd I p a = pt u a - pt v a := by
  induction h with
  | nil => simp [bd]
  | @step u v w p f hf tail ih =>
    have hf' : bd I (pt f) a = I a f := by simp [bd, pt, mul_ite]
    have eq : bd I (fun g => pt f g + p g) a = bd I (pt f) a + bd I p a := by
      simp only [bd, mul_add, sum_add_distrib]
    rw [eq, hf', hf, ih]
    ring

def inc (l r : E → V) (v : V) (e : E) : Bit := pt (l e) v - pt (r e) v

omit [Fintype X] in
lemma pushed (sel : V → X) (v : V) (a : X) :
    push sel (pt v) a = pt (sel v) a := by
  rw [push, sum_eq_single v]
  · simp [pt]
  · intro b _ h
    simp [pt, Ne.symm h]
  · simp

omit [Fintype X] [Fintype E] [DecidableEq E] in
lemma pushedEdge (sel : V → X) (l r : E → V) (e : E) (a : X) :
    push sel (fun v => inc l r v e) a = pt (sel (l e)) a - pt (sel (r e)) a := by
  rw [← pushed sel, ← pushed sel]
  simp only [push, inc, ← sum_sub_distrib]
  apply sum_congr rfl
  intro v _
  split <;> simp

/-- Paths are allowed to vary with Alice's entire row. The decoder, host
anchor and Bob datum on each physical edge are fixed across all rows. -/
structure Routes (Q : Type) (l r : E → V) (root : V) (I : X → F → Bit) where
  anchor : X
  name : X → V
  sel : (E → Q) → V → X
  inverse : ∀ x, Function.LeftInverse name (sel x)
  owner : (E → Q) → F → Option E
  feed : (E → Q) → F → Bool
  dataPath : ∀ x e, Walk I (sel x (l e)) (sel x (r e)) (wire (owner x) e)
  unitPath : ∀ x, Walk I anchor (sel x root) (fun f => if feed x f then 1 else 0)
  separate : ∀ x f e, owner x f = some e → feed x f = false
  datum : (E → Q → Bit) → F → Bit
  cell : ∀ x f e, owner x f = some e → ∀ y, datum y f = y e (x e)
  unit : ∀ x f, feed x f = true → ∀ y, datum y f = 1

namespace Routes
variable {l r : E → V} {root : V} {I : X → F → Bit} (R : Routes Q l r root I)

def active (x : E → Q) (f : F) : Bool := (R.owner x f).isSome || R.feed x f

def table (m : F → Bit) (y : E → Q → Bit) (f : F) (i : Bool) : Bit :=
  m f + if i then R.datum y f else 0

omit [Fintype V] [Fintype E] [Fintype X] [Fintype F] [DecidableEq V] in
lemma edge (x : E → Q) (y : E → Q → Bit) (m : F → Bit) (f : F) :
    R.table m y f (R.active x f) =
      (m f + if R.feed x f then 1 else 0) + carry (R.owner x) (fun e => y e (x e)) f := by
  cases h : R.owner x f with
  | none =>
    cases t : R.feed x f with
    | false => simp [active, table, carry, h, t]
    | true => simp [active, table, carry, h, t, R.unit x f t y]
  | some e =>
    simp [active, table, carry, h, R.separate x f e h, R.cell x f e h y]

def mask (σ : X → Bit) (toAnchor : X → F → Bit) (f : F) : Bit :=
  ∑ u, (σ u - pt R.anchor u) * toAnchor u f

theorem vector (σ : X → Bit) (odd : ∑ u, σ u = 1)
    (p : X → F → Bit) (conn : ∀ u, Walk I u R.anchor (p u))
    (x : E → Q) (y : E → Q → Bit) (a : X) :
    bd I (fun f => R.table (R.mask σ p) y f (R.active x f)) a - σ a =
      push (R.sel x) (fun v => bd (inc l r) (fun e => y e (x e)) v - pt root v) a := by
  have zero : ∑ u, (σ u - pt R.anchor u) = 0 := by
    rw [sum_sub_distrib, odd]
    simp [pt]
  have fixed : ∀ u, bd I (R.mask σ p) u = σ u - pt R.anchor u :=
    correction I R.anchor p (fun v u => ends (conn v) u) _ zero
  simp_rw [R.edge]
  apply transport (inc l r) I (R.sel x) (R.owner x) _ σ (pt root) _ _
  · intro e u
    rw [pushedEdge]
    exact ends (R.dataPath x e) u
  · intro u
    have hb : bd I (fun f => R.mask σ p f + if R.feed x f then 1 else 0) u =
        bd I (R.mask σ p) u + bd I (fun f => if R.feed x f then 1 else 0) u := by
      simp only [bd, mul_add, sum_add_distrib]
    rw [hb, fixed, ends (R.unitPath x), pushed]
    ring

def source (l r : E → V) (root : V) (x : E → Q) (y : E → Q → Bit) (v : V) : Prop :=
  bd (inc l r) (fun e => y e (x e)) v ≠ pt root v

def host {A : Type} (I : X → F → Bit) (σ : X → Bit) (g : A → (Bool → Bit) → Bit)
    (x : F → A) (y : F → Bool → Bit) (u : X) : Prop :=
  bd I (fun f => g (x f) (y f)) u ≠ σ u

variable {s : ℕ} (σ : X → Bit) (odd : ∑ u, σ u = 1)
    (p : X → F → Bit) (conn : ∀ u, Walk I u R.anchor (p u))

include odd conn in
def fromHost {A : Type} (g : A → (Bool → Bit) → Bit) (view : Bool → A)
    (read : ∀ i b, g (view i) b = b i)
    (dag : Cover (host I σ g) s) : Cover (source (Q := Q) l r root) s :=
  pullback dag (fun x f => view (R.active x f)) (R.table (R.mask σ p)) R.name (by
    intro x y u hu
    simp only [host, read] at hu
    have h := sub_ne_zero.mpr hu
    rw [R.vector σ odd p conn x y u] at h
    exact sub_ne_zero.mp (decode (R.sel x) R.name (R.inverse x) _ u h))

include odd conn in
def index (dag : Cover (host I σ (fun i b => b i)) s) :
    Cover (source (Q := Q) l r root) s :=
  R.fromHost σ odd p conn (fun i b => b i) id (fun _ _ => rfl) dag

def inner (a b : Bool → Bit) : Bit := ∑ i, a i * b i

include odd conn in
def ip (dag : Cover (host I σ inner) s) : Cover (source (Q := Q) l r root) s :=
  R.fromHost σ odd p conn inner (fun i j => if j = i then 1 else 0) ip_value dag

#print axioms ends
#print axioms vector
#print axioms fromHost
#print axioms index
#print axioms ip
end Routes
end HostRoutes
