import Cycle

/- The base graph is the pinned BitPartition.Cycle construction.
   A selected forward branch either rejects, returns to the root, or
   reads another node. The latter edges must decrease a natural rank. -/
namespace Agreement
open BitPartition

variable {I : Type} {n : Nat}
abbrev Bits (I : Type) := I → Bool
def zero : Bits I := fun _ => false

inductive Wire (I : Type)
  | reject
  | accept
  | next (i : I)

structure Selection (I : Type) where
  root : I
  wire : I → Wire I
  height : I → Nat
  decreases : ∀ i j, wire i = .next j → height j < height i

variable (g : Selection I)
def run (g : Selection I) (z : Bits I) (i : I) : Bool :=
  match g.wire i with
  | .reject => false
  | .accept => z g.root
  | .next j => z j

def eval (g : Selection I) (i : I) : Bool :=
  match _h : g.wire i with
  | .reject => false
  | .accept => true
  | .next j => eval g j
termination_by g.height i
decreasing_by exact g.decreases i j _h

theorem fixed (z : Bits I) (hz : run g z = z) (i : I) :
    z i = (eval g i && z g.root) := by
  conv => lhs; rw [← congrFun hz i]
  rw [eval, run]
  cases h : g.wire i with
  | reject => rfl
  | accept => simp
  | next j => exact fixed z hz j
termination_by g.height i
decreasing_by exact g.decreases i j h

theorem off (h : eval g g.root = false) (z : Bits I) (hz : run g z = z) :
    z = zero := by
  have root := fixed g z hz g.root
  simp [h] at root
  funext i
  rw [fixed g z hz i, root, Bool.and_false]
  rfl

theorem on (h : eval g g.root = true) : run g (eval g) = eval g := by
  funext i
  conv => rhs; rw [eval]
  unfold run
  cases g.wire i <;> simp [h]

theorem idle : run g zero = zero := by
  funext i
  unfold run
  cases g.wire i <;> rfl

structure Vertex (I : Type) (n : Nat) where
  base : V n
  node : Bits I
  buf : Bits I

variable (x y : Word n)
def lift (a : V n) : Vertex I n := ⟨a, zero, zero⟩

def succ (g : Selection I) (x : Word n) (a : Vertex I n) : Vertex I n :=
  ⟨S x a.base, zero, run g a.node⟩

def pred (g : Selection I) (y : Word n) (a : Vertex I n) : Vertex I n :=
  ⟨{P y a.base with c := a.buf g.root}, a.buf, zero⟩

theorem source :
    pred g y (lift s) = lift s ∧ succ g x (lift s) = lift u ∧
    (lift (I := I) (u : V n)) ≠ lift s ∧ pred g y (lift u) = lift s := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [pred, lift, (BitPartition.source x y).1]
    rfl
  · simp only [succ, lift, idle, (BitPartition.source x y).2.1]
  · exact fun e => (BitPartition.source x y).2.2.1 (congrArg Vertex.base e)
  · simp only [pred, lift, (BitPartition.source x y).2.2.2]
    rfl

/-- On rejection, every outgoing edge has the original tail and head. -/
theorem tails (h : eval g g.root = false) (a : Vertex I n) :
    pred g y (succ g x a) = a ↔
    a = lift s ∨ (a = lift u ∧ Clear x y) := by
  rcases a with ⟨b, z, r⟩
  constructor
  · intro ha
    have hz := off g h z (congrArg Vertex.node ha)
    have hr : zero = r := congrArg Vertex.buf ha
    subst z r
    have hb := congrArg Vertex.base ha
    simp only [pred, succ, idle] at hb
    have hb' : P y (S x b) = b := hb
    rcases (BitPartition.tails x y b).mp hb' with hb' | ⟨hb', hc⟩
    · exact .inl (by rw [hb']; rfl)
    · exact .inr ⟨by rw [hb']; rfl, hc⟩
  · have transfer (a : V n) (ha : P y (S x a) = a) :
        pred g y (succ g x (lift a)) = lift a := by
      simp only [succ, pred, lift, idle]
      exact congrArg (fun b : V n => Vertex.mk b (zero (I := I)) zero) ha
    rintro (e | ⟨e, hc⟩)
    · rw [e]
      exact transfer s ((BitPartition.tails x y s).mpr (.inl rfl))
    · rw [e]
      exact transfer u ((BitPartition.tails x y u).mpr (.inr ⟨rfl, hc⟩))

/-- On acceptance a red source feeds a blue sink away from the root. -/
theorem mixed (h : eval g g.root = true) :
    ∃ a b : Vertex I n,
      a ≠ lift s ∧ b ≠ lift s ∧ a.base.c = true ∧ b.base.c = false ∧
      succ g x a = b ∧ pred g y b = a ∧
      succ g x (pred g y a) ≠ a ∧ pred g y (succ g x b) ≠ b := by
  let a : Vertex I n := ⟨⟨true, low, low, low⟩, eval g, zero⟩
  let b : Vertex I n := ⟨u, zero, eval g⟩
  have nz : (zero : Bits I) ≠ eval g := fun e =>
    Bool.noConfusion ((congrFun e g.root).trans h)
  refine ⟨a, b, fun e => nz (congrArg Vertex.node e.symm),
    fun e => nz (congrArg Vertex.buf e.symm), rfl, rfl, ?_, ?_,
    fun e => nz (congrArg Vertex.node e), fun e => nz (congrArg Vertex.buf e)⟩
  · simp only [a, b, succ, on g h]
    exact congrArg (fun v => Vertex.mk v zero (eval g)) (BitPartition.source x y).2.1
  · simp only [a, b, pred, h, (BitPartition.source x y).2.2.2]
    rfl

#print axioms fixed
#print axioms source
#print axioms tails
#print axioms mixed
end Agreement
