import Std

/- A block test bad identifies the nonzero groups of the payload.
   Two lookup functions read the two banks on their respective maps. -/
namespace AffineFlags

structure Word (C D I : Type) where
  red : Bool
  phase : Bool
  left : C
  right : C
  data : D
  a : I → Bool
  b : I → Bool

variable {C D I : Type} (empty code : C) (zero : D)
    (F G : C → D) (bad : D → I → Bool)

def blank : I → Bool := fun _ => false
def start : Word C D I := ⟨false,false,empty,empty,zero,blank,blank⟩
def mid : Word C D I := ⟨false,true,code,empty,zero,blank,blank⟩
def last : Word C D I := ⟨true,false,empty,code,zero,blank,blank⟩

def flip (x : D) (f : I → Bool) : I → Bool :=
  fun i => bad x i && !(f i)

def S (u : Word C D I) : Word C D I :=
  if u.phase then ⟨true,false,empty,code,F u.left,flip bad u.data u.a,u.b⟩
  else ⟨false,true,code,empty,F u.left,flip bad u.data u.a,u.b⟩

def P (v : Word C D I) : Word C D I :=
  if v.red then ⟨false,true,code,empty,G v.right,v.a,flip bad v.data v.b⟩
  else ⟨false,false,empty,empty,G v.right,v.a,flip bad v.data v.b⟩

variable (hF : F empty = zero) (hG : G empty = zero)
    (hb : ∀ x, (∀ i, bad x i = false) ↔ x = zero)

include hb in
theorem gate (x : D) (f : I → Bool) :
    flip bad x f = f ↔ x = zero ∧ f = blank := by
  constructor
  · intro h
    have hg (i : I) : bad x i = false ∧ f i = false := by
      have hi : (bad x i && !(f i)) = f i := congrFun h i
      cases hu : bad x i <;> cases hv : f i <;> simp_all only [Bool.false_and,
        Bool.true_and, Bool.not_true, Bool.not_false, Bool.false_eq_true,
        Bool.true_eq_false, and_self]
    exact ⟨(hb x).mp (fun i => (hg i).1), funext (fun i => (hg i).2)⟩
  · rintro ⟨rfl,rfl⟩
    funext i
    simp [flip, blank, (hb x).mpr rfl i]

include hb hF hG in
theorem tails (u : Word C D I) :
    P empty code G bad (S empty code F bad u) = u ↔
      u = start empty zero ∨
      (u = mid empty code zero ∧ F code = zero ∧ G code = zero) := by
  obtain ⟨r,p,l,w,x,a,b⟩ := u
  cases p
  · simp [P, S, hG, start, mid, eq_comm]
    intro _ hl _ hx
    rw [← hl, ← hx, hF, eq_comm (a := a), eq_comm (a := b)]
    simp [gate zero bad hb]
  · cases r
    · simp [P, S, start, mid, gate zero bad hb]
      constructor
      · rintro ⟨rfl,rfl,rfl,⟨hx,rfl⟩,hf,rfl⟩
        simp_all
      · rintro ⟨⟨rfl,rfl,rfl,rfl,rfl⟩,hf,hg⟩
        simp_all
    · simp [P, S, start, mid]

include hb hF hG in
theorem source :
    P empty code G bad (start empty zero : Word C D I) = start empty zero ∧
    S empty code F bad (start empty zero : Word C D I) = mid empty code zero ∧
    P empty code G bad (mid empty code zero : Word C D I) = start empty zero := by
  simp [S, P, start, mid, hF, hG, gate zero bad hb]

include hb in
theorem to_red (hf : F code = zero) :
    S empty code F bad (mid empty code zero : Word C D I) = last empty code zero := by
  simp [S, mid, last, hf, gate zero bad hb]

#print axioms source
#print axioms tails
#print axioms to_red
end AffineFlags
