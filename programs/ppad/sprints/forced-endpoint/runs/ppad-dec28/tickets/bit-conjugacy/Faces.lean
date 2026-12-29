/- Remove within-group copy constraints by a shear chosen by a phase bit.
   The extraction of the rule from unary equations is the paper argument. -/
import Init
set_option autoImplicit false
namespace PhaseFaces

structure Rule (I : Type) where
  change : I → Bool
  root : I → I
  mask : I → Bool
  value : I → Bool
  fixed (i : I) : change i = true → change (root i) = false

variable {I : Type}
abbrev Bits (I : Type) := I → Bool

def subtractRoot (r : Rule I) (x : Bits I) (i : I) :=
  if r.change i then x i ^^ x (r.root i) else x i

def constraints (r : Rule I) (x : Bits I) :=
  ∀ i, r.mask i = true →
    if r.change i then (x i ^^ x (r.root i)) = r.value i else x i = r.value i

def face (r : Rule I) (x : Bits I) := ∀ i, r.mask i = true → x i = r.value i

theorem twice (r : Rule I) (x : Bits I) :
    subtractRoot r (subtractRoot r x) = x := by
  funext i
  cases h : r.change i with
  | false => simp [subtractRoot, h]
  | true =>
    simp only [subtractRoot, h, r.fixed i h]
    cases x i <;> cases x (r.root i) <;> rfl

theorem pin (r : Rule I) (x : Bits I) :
    constraints r x ↔ face r (subtractRoot r x) := by
  unfold constraints face
  apply forall_congr'
  intro i
  cases h : r.change i <;> simp [subtractRoot, h]

variable (d : I) (f : Bool → Rule I)

def rename (x : Bits I) := subtractRoot (f (x d)) x

theorem fixed (i : I) (h : ∀ b, (f b).change i = false) (x : Bits I) :
    rename d f x i = x i := by
  simp [rename, subtractRoot, h]

theorem origin : rename d f (fun _ => false) = (fun _ => false) := by
  funext i
  simp [rename, subtractRoot]

theorem involution (hd : ∀ b, (f b).change d = false) (x : Bits I) :
    rename d f (rename d f x) = x := by
  change subtractRoot (f (rename d f x d)) (rename d f x) = x
  rw [fixed d f d hd]
  exact twice _ _

theorem layer (hd : ∀ b, (f b).change d = false) (x : Bits I) (b : Bool) :
    (x d = b ∧ constraints (f b) x) ↔
      (rename d f x d = b ∧ face (f b) (rename d f x)) := by
  rw [fixed d f d hd]
  by_cases h : x d = b
  · simpa [h, rename] using pin (f b) x
  · simp [h]

#print axioms origin
#print axioms fixed
#print axioms involution
#print axioms layer
end PhaseFaces

/- One oriented edge of the WIDTH selector instance. The phase is t.
   The two new enables come from parents outside this cell. -/
namespace SelectorCell

structure Cell where
  t : Bool
  i : Bool
  j : Bool
  a : Bool
  b : Bool
  d : Bool
  z : Bool
  f : Bool
  g : Bool

def left (d a : Bool) := !d && a
def right (d b : Bool) := d && b
def sel (d a b : Bool) := left d a || right d b

def H (x : Cell) : Cell :=
  { x with z := x.z ^^ sel x.d x.a x.b,
           f := x.f ^^ (x.t && left x.d x.a),
           g := x.g ^^ (x.t && right x.d x.b) }

def S (x : Cell) : Cell :=
  { x with t := true, f := left x.d x.a, g := right x.d x.b }

def P (r s : Bool) (x : Cell) : Cell :=
  ⟨false, r, s, x.i && x.a, x.j && x.b, x.i && x.d, x.f || x.g, false, false⟩

theorem involution (x : Cell) : H (H x) = x := by
  have cancel (a b : Bool) : ((a ^^ b) ^^ b) = a := by cases a <;> cases b <;> rfl
  simp only [H, cancel]

theorem successor (x : Cell) :
    H (S (H x)) = { x with t := true, f := false, g := false } := by
  have cancel (a b : Bool) : ((a ^^ b) ^^ b) = a := by cases a <;> cases b <;> rfl
  simp [H, S, cancel]

theorem predecessor (x : Cell) (r s : Bool) :
    H (P r s (H x)) =
      ⟨false, r, s, x.i && x.a, x.j && x.b, x.i && x.d,
        ((x.f ^^ (x.t && left x.d x.a)) || (x.g ^^ (x.t && right x.d x.b))) ^^
          sel (x.i && x.d) (x.i && x.a) (x.j && x.b), false, false⟩ := by
  rfl

theorem enabled (x : Cell) (hi : x.i = true) (hj : x.j = true) (r s : Bool) :
    (H (P r s (H { x with t := true, f := false, g := false }))).z = false := by
  rw [predecessor]
  simp [hi, hj, sel]

#print axioms involution
#print axioms successor
#print axioms predecessor
#print axioms enabled
end SelectorCell
