import Chains

/-! Both completions have three nonzero endpoints. The two triples are
disjoint even after putting the same blue bit in front. -/
namespace Chains
variable {I B A Z : Type}
abbrev Vertex (I B A Z : Type) := Bool × First I B A Z × Second I B A Z

variable (x y : System I B A Z) (next : I → I)
def atBits (e f w j : Bool) : Vertex I B A Z := (false, pack x e f w, code y j)
def succ (a : Vertex I B A Z) := (false, s x a.2.1, loop a.2.2)
def prev (a : Vertex I B A Z) := (false, p x next a.2.1, pred y a.2.2)
def out (a : Vertex I B A Z) := prev x y next (succ x a) = a
def into (a : Vertex I B A Z) := succ x (prev x y next a) = a
def endpt (a : Vertex I B A Z) := a ≠ atBits x y false false false false ∧
  ((out x y next a ∧ ¬into x y next a) ∨ (into x y next a ∧ ¬out x y next a))

def adm (mode f j : Bool) := (f = true → mode = true) ∧ (j = true → (!mode) = true)

theorem out_iff (o : I) (stepOrder : cycle next) (mode : Bool)
    (one : follow (h x) mode) (two : follow (h y) (!mode)) (a : Vertex I B A Z) :
    out x y next a ↔ ∃ e f j, adm mode f j ∧ a = atBits x y e f false j := by
  rcases a with ⟨c,u,v⟩
  simp only [out, prev, succ, Prod.mk.injEq, tails x next o stepOrder mode one,
    loops y _ two]
  constructor
  · rintro ⟨rfl, ⟨e,f,fe,rfl⟩, ⟨j,je,rfl⟩⟩
    exact ⟨e,f,j,⟨fe,je⟩,rfl⟩
  · rintro ⟨e,f,j,⟨fe,je⟩,eq⟩
    simp only [atBits, Prod.mk.injEq] at eq
    exact ⟨eq.1.symm,⟨e,f,fe,eq.2.1⟩,⟨j,je,eq.2.2⟩⟩

theorem in_iff (o : I) (stepOrder : cycle next) (mode : Bool)
    (one : follow (h x) mode) (two : follow (h y) (!mode)) (a : Vertex I B A Z) :
    into x y next a ↔ ∃ e f j, adm mode f j ∧ a = atBits x y true e f j := by
  constructor
  · intro eq
    have t : out x y next (prev x y next a) := congrArg (prev x y next) eq
    obtain ⟨e,f,j,ok,hp⟩ := (out_iff x y next o stepOrder mode one two _).mp t
    exact ⟨e,f,j,ok,eq.symm.trans (congrArg (succ x) hp)⟩
  · rintro ⟨e,f,j,ok,rfl⟩
    have t := (out_iff x y next o stepOrder mode one two _).mpr ⟨e,f,j,ok,rfl⟩
    exact congrArg (succ x) t

theorem distinguish (o : I) (z : Z) (hz : x.d z = some o)
    (e f w j a b c d : Bool) :
    atBits x y e f w j = atBits x y a b c d ↔ e = a ∧ f = b ∧ w = c ∧ j = d := by
  constructor
  · intro eq
    have mark := congrArg (fun v => v.2.1.y z) eq
    have rw : w = c := by simpa [atBits, pack, bit, hz] using mark
    exact ⟨congrArg (fun v => v.2.1.c o) eq, congrArg (fun v => v.2.1.r o) eq,
      rw, congrArg (fun v => v.2.2.j o) eq⟩
  · rintro ⟨rfl,rfl,rfl,rfl⟩
    rfl

abbrev Key := Bool × Bool × Bool × Bool
def firstTrip : List Key :=
  [(false,true,false,false),(true,false,true,false),(true,true,true,false)]
def secondTrip : List Key :=
  [(false,false,false,true),(true,true,false,false),(true,true,false,true)]
def trip (mode : Bool) := if mode then firstTrip else secondTrip
def liftKey (t : Key) := atBits x y t.1 t.2.1 t.2.2.1 t.2.2.2

theorem keys (mode : Bool) :
    (trip mode).length = 3 ∧ (trip mode).Nodup ∧
      ∀ e f w j : Bool, (e,f,w,j) ∈ trip mode → (e,f,w,j) ∉ trip (!mode) := by
  cases mode <;> decide

set_option maxHeartbeats 1400000 in
theorem classify (o : I) (z : Z) (hz : x.d z = some o) (stepOrder : cycle next)
    (mode : Bool) (one : follow (h x) mode) (two : follow (h y) (!mode))
    (e f w j : Bool) :
    endpt x y next (atBits x y e f w j) ↔ (e,f,w,j) ∈ trip mode := by
  have ot := out_iff x y next o stepOrder mode one two (atBits x y e f w j)
  have it := in_iff x y next o stepOrder mode one two (atBits x y e f w j)
  simp only [endpt, ot, it, ne_eq, distinguish x y o z hz]
  cases mode <;> cases e <;> cases f <;> cases w <;> cases j <;>
    simp [adm, Bool.exists_bool, trip, firstTrip, secondTrip]

theorem endpoints (o : I) (z : Z) (hz : x.d z = some o) (stepOrder : cycle next)
    (mode : Bool) (one : follow (h x) mode) (two : follow (h y) (!mode))
    (a : Vertex I B A Z) :
    endpt x y next a ↔ ∃ key ∈ trip mode, a = liftKey x y key := by
  have cls := classify x y next o z hz stepOrder mode one two
  constructor
  · intro ep
    rcases ep.2 with ⟨ot,_⟩|⟨it,_⟩
    · obtain ⟨e,f,j,_,rfl⟩ := (out_iff x y next o stepOrder mode one two _).mp ot
      exact ⟨(e,f,false,j),(cls _ _ _ _).mp ep,rfl⟩
    · obtain ⟨e,f,j,_,rfl⟩ := (in_iff x y next o stepOrder mode one two _).mp it
      exact ⟨(true,e,f,j),(cls _ _ _ _).mp ep,rfl⟩
  · rintro ⟨⟨e,f,w,j⟩,hk,rfl⟩
    exact (cls e f w j).mpr hk

theorem inject (o : I) (z : Z) (hz : x.d z = some o) :
    ∀ k l, liftKey x y k = liftKey x y l → k = l := by
  rintro ⟨e,f,w,j⟩ ⟨a,b,c,d⟩ eq
  rcases (distinguish x y o z hz e f w j a b c d).mp eq with ⟨rfl,rfl,rfl,rfl⟩
  rfl

/-- Common alpha and beta give the same four embedded directions even
if a different gamma is used on either side. -/
theorem disjoint (o : I) (z : Z) (hz : x.d z = some o) (stepOrder : cycle next)
    (x' y' : System I B A Z)
    (same : liftKey x y = liftKey x' y')
    (ox : follow (h x) true) (oy : follow (h y) false)
    (bx : follow (h x') false) (by' : follow (h y') true) (hz' : x'.d z = some o)
    (a : Vertex I B A Z) (ep : endpt x y next a) : ¬endpt x' y' next a := by
  intro other
  obtain ⟨⟨e,f,w,j⟩,hm,eq⟩ := (endpoints x y next o z hz stepOrder true ox oy _).mp ep
  obtain ⟨k,hk,eq'⟩ := (endpoints x' y' next o z hz' stepOrder false bx by' _).mp other
  rw [← same] at eq'
  have ek := inject x y o z hz _ _ (eq.symm.trans eq')
  subst k
  exact (keys true).2.2 e f w j hm hk

def start : Vertex I B A Z := (false,
  ⟨fun _ => false, fun _ => false, fun _ => false, fun _ => false,
   fun _ => false, fun _ => false, fun _ => false, fun _ => false⟩,
  ⟨fun _ => false, fun _ => false, fun _ => false, fun _ => false, fun _ => false⟩)

theorem origin : atBits x y false false false false = start := by
  have null (j : Option I) : bit false j = false := by cases j <;> rfl
  simp [atBits, pack, code, start, null]

theorem valid (o : I) : prev x y next start = start ∧ succ x start ≠ start ∧
    prev x y next (succ x start) = start := by
  have null (j : Option I) : copyOr (fun _ => false) j false = false := by cases j <;> rfl
  refine ⟨?_, ?_, ?_⟩
  · simp [prev, p, pred, start, null]
  · intro eq
    have bad : true = false := congrArg (fun v => v.2.1.c o) eq
    contradiction
  · simp [prev, succ, loop, s, p, pred, start, null]

theorem sameEmbedding (a b : I → B) :
    liftKey x y = liftKey {x with g := a} {y with g := b} := rfl

#print axioms origin
#print axioms valid
#print axioms sameEmbedding
#print axioms out_iff
#print axioms in_iff
#print axioms keys
#print axioms endpoints
#print axioms inject
#print axioms disjoint
end Chains
