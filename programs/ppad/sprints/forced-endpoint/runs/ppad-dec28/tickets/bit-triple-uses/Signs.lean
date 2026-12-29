import Chains

/-! The same first block with two distinct, spare readers of v. -/
namespace Signs
open Chains
variable {I B A Z : Type}
abbrev Vertex (I B A Z : Type) := Bool × First I B A Z
variable (x : System I B A Z) (next : I → I) (i j : I)

def S (v : Vertex I B A Z) : Vertex I B A Z := (!(v.2.v i), s x v.2)
def P (v : Vertex I B A Z) : Vertex I B A Z := (v.2.v j, p x next v.2)
def tail (v : Vertex I B A Z) := P x next j (S x i v) = v
def head (v : Vertex I B A Z) := S x i (P x next j v) = v
def word (c e f w : Bool) : Vertex I B A Z := (c, pack x e f w)
def endpt (v : Vertex I B A Z) :=
  v ≠ word x false false false false ∧
    ((tail x next i j v ∧ ¬head x next i j v) ∨ (head x next i j v ∧ ¬tail x next i j v))

theorem exactTail (ord : cycle next) (on : Bool) (ok : follow (h x) on)
    (v : Vertex I B A Z) :
    tail x next i j v ↔ ∃ e f, (f = true → on = true) ∧ v = word x e e f false := by
  rcases v with ⟨c,u⟩
  simp only [tail, P, S, Prod.mk.injEq]
  constructor
  · rintro ⟨a,b⟩
    obtain ⟨e,f,r,rfl⟩ := (tails x next i ord on ok u).mp b
    change e = c at a
    exact ⟨e,f,r,Prod.ext a.symm rfl⟩
  · rintro ⟨e,f,r,eq⟩
    obtain ⟨rfl,rfl⟩ := Prod.mk.inj eq
    exact ⟨rfl,(tails x next i ord on ok _).mpr ⟨c,f,r,rfl⟩⟩

theorem exactHead (ord : cycle next) (on : Bool) (ok : follow (h x) on)
    (v : Vertex I B A Z) :
    head x next i j v ↔ ∃ e f, (f = true → on = true) ∧ v = word x (!f) true e f := by
  constructor
  · intro hd
    have t : tail x next i j (P x next j v) := congrArg (P x next j) hd
    obtain ⟨e,f,r,eq⟩ := (exactTail x next i j ord on ok _).mp t
    exact ⟨e,f,r,hd.symm.trans (congrArg (S x i) eq)⟩
  · rintro ⟨e,f,r,rfl⟩
    have t := (exactTail x next i j ord on ok _).mpr ⟨e,f,r,rfl⟩
    exact congrArg (S x i) t

theorem distinguish (z : Z) (hz : x.d z = some i)
    (c e f w d a b g : Bool) :
    word x c e f w = word x d a b g ↔ c = d ∧ e = a ∧ f = b ∧ w = g := by
  constructor
  · intro t
    have y := congrArg (fun v => v.2.y z) t
    exact ⟨congrArg Prod.fst t, congrArg (fun v => v.2.c i) t,
      congrArg (fun v => v.2.r i) t, by simpa [word,pack,bit,hz] using y⟩
  · rintro ⟨rfl,rfl,rfl,rfl⟩
    rfl

abbrev Mark := Bool × Bool × Bool × Bool
def possible (on : Bool) : List Mark :=
  if on then [(false,false,true,false),(false,true,false,true),(false,true,true,true)]
  else [(true,true,true,false)]

theorem size (on : Bool) :
    (possible on).length = (if on then 3 else 1) ∧ (possible on).Nodup ∧
      ∀ c e f w : Bool, (c,e,f,w) ∈ possible on → c = !on := by
  cases on <;> decide

def liftMark (k : Mark) := word x k.1 k.2.1 k.2.2.1 k.2.2.2

set_option maxHeartbeats 1400000 in
theorem choices (z : Z) (hz : x.d z = some i) (ord : cycle next) (on : Bool)
    (ok : follow (h x) on) (a : Vertex I B A Z) :
    endpt x next i j a ↔ ∃ k ∈ possible on, a = liftMark x k := by
  have cls (c e f w : Bool) : endpt x next i j (word x c e f w) ↔ (c,e,f,w) ∈ possible on := by
    simp only [endpt, exactTail x next i j ord on ok, exactHead x next i j ord on ok,
      ne_eq, distinguish x i z hz]
    cases on <;> cases c <;> cases e <;> cases f <;> cases w <;>
      simp [Bool.exists_bool, possible]
  constructor
  · intro ep
    rcases ep.2 with ⟨t,_⟩|⟨hd,_⟩
    · obtain ⟨e,f,_,rfl⟩ := (exactTail x next i j ord on ok _).mp t
      exact ⟨(e,e,f,false), (cls _ _ _ _).mp ep,rfl⟩
    · obtain ⟨e,f,_,rfl⟩ := (exactHead x next i j ord on ok _).mp hd
      exact ⟨(!f,true,e,f), (cls _ _ _ _).mp ep,rfl⟩
  · rintro ⟨⟨c,e,f,w⟩,hk,rfl⟩
    exact (cls c e f w).mpr hk

#print axioms exactTail
#print axioms exactHead
#print axioms distinguish
#print axioms size
#print axioms choices
end Signs
