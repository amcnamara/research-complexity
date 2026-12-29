/- The two copy layers and the cut argument. No graph expansion premise
   is needed for the local step separating the residuals. -/
import Init
set_option autoImplicit false
namespace EndpointCut

structure Vertex (I E : Type) where
  c : Bool
  t : Bool
  d : Bool
  u : I → Bool
  w : I → Bool
  v : E → Bool

variable {I E : Type}
def empty {D : Type} : D → Bool := fun _ => false
def zero : Vertex I E := ⟨false, false, false, empty, empty, empty⟩
def copy (p : E → I) (u : I → Bool) (e : E) := u (p e)
def blank (_ : I → Bool) : E → Bool := empty

variable (b : Bool) (p q : E → I) (B : (I → Bool) → E → Bool)

def gated (t : Bool) (u : I → Bool) := if t then u else empty
def S (b : Bool) (B : (I → Bool) → E → Bool) (x : Vertex I E) : Vertex I E :=
  ⟨b, x.t, true, empty, gated x.t x.u, B (gated x.t x.u)⟩
def P (b : Bool) (p : E → I) (x : Vertex I E) : Vertex I E :=
  ⟨if x.t then b else false, x.t, false, gated x.t x.w, empty, copy p (gated x.t x.w)⟩

def endpoint (x : Vertex I E) : Prop :=
  let s := S b B
  let r := P b p
  x ≠ zero ∧ ((r (s x) = x ∧ s (r x) ≠ x) ∨ (s (r x) = x ∧ r (s x) ≠ x))

theorem source :
    let z : Vertex I E := zero
    P b p z = z ∧ S b B z ≠ z ∧ P b p (S b B z) = z := by
  refine ⟨rfl, ?_, rfl⟩
  intro h
  exact Bool.noConfusion (congrArg Vertex.d h)

theorem exact (hB : B empty = empty) (x : Vertex I E) :
    endpoint b p B x ↔ x.c = b ∧ (if x.t then
      (if x.d then x.u = empty ∧ x.v = B x.w
       else x.w = empty ∧ x.v = copy p x.u)
      else x.d = true ∧ x.u = empty ∧ x.w = empty ∧ x.v = empty) := by
  obtain ⟨c,t,d,u,w,v⟩ := x
  have hempty : copy p empty = empty := rfl
  cases t <;> cases d <;>
    simp [endpoint, S, P, gated, zero, hB, hempty, eq_comm (a := b),
      eq_comm (a := B w), eq_comm (a := copy p u),
      eq_comm (a := @empty I), eq_comm (a := @empty E)]

def shear (q : E → I) (x : Vertex I E) : Vertex I E :=
  { x with v := fun e => x.v e ^^ x.w (q e) }

theorem involution (x : Vertex I E) : shear q (shear q x) = x := by
  have h : (fun e => (x.v e ^^ x.w (q e)) ^^ x.w (q e)) = x.v := by
    funext e
    cases x.v e <;> cases x.w (q e) <;> rfl
  exact congrArg (fun v => { x with v := v }) h

theorem conjugate (x : Vertex I E) :
    shear q (S b blank (shear q x)) = S b (copy q) x ∧
    shear q (P b p (shear q x)) = P b p x := by
  constructor
  · have h : (fun e => false ^^ gated x.t x.u (q e)) = copy q (gated x.t x.u) := by
      funext e
      unfold copy
      cases gated x.t x.u (q e) <;> rfl
    exact congrArg (fun v => { S b (copy q) x with v := v }) h
  · have h : (fun e => copy p (gated x.t x.w) e ^^ false) = copy p (gated x.t x.w) := by
      funext e
      cases copy p (gated x.t x.w) e <;> rfl
    exact congrArg (fun v => { P b p x with v := v }) h

/- Restrict either layer to its free data and copies. For a crossing
   matching, owner assigns each chosen data index its message position. -/
variable {A : Type} (owner : I → Option A) (pick : A → E)
variable (left : I → Bool) (side : E → Bool)

def fill (owner : I → Option A) (msg : A → Bool) (i : I) : Bool :=
  match owner i with
  | some j => msg j
  | none => false

def mix {D : Type} (l : D → Bool) (x y : D → Bool) : D → Bool :=
  fun i => if l i then x i else y i

theorem matched
    (hp : ∀ j, owner (p (pick j)) = some j)
    (cross : ∀ j, left (p (pick j)) ≠ side (pick j))
    (s t : A → Bool) :
    mix side (copy p (fill owner s)) (copy p (fill owner t)) =
      copy p (mix left (fill owner s) (fill owner t)) ↔ s = t := by
  constructor
  · intro h
    funext j
    have e := congrFun h (pick j)
    have c := cross j
    simp only [mix, copy, fill, hp j] at e
    cases hl : left (p (pick j)) <;> cases hs : side (pick j) <;>
      simp [hl, hs] at c e <;> first | exact e | exact e.symm
  · rintro rfl
    funext e
    simp [mix, copy]

#print axioms source
#print axioms exact
#print axioms involution
#print axioms conjugate
#print axioms matched
end EndpointCut
