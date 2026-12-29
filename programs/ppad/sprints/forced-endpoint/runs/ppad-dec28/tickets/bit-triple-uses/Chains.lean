import Std

/-! Partial address cycles and the literal two search blocks. -/
namespace Chains

structure System (I B A Z : Type) where
  g : I → B
  b : B → A
  a : A → Z
  d : Z → Option I

variable {I B A Z : Type}
def takeBit (u : I → Bool) (j : Option I) := j.elim false u
def copyOr (u : I → Bool) (j : Option I) (w : Bool) := j.elim w u
def bit (b : Bool) (j : Option I) := j.elim false (fun _ => b)
def follow (f : I → Option I) (on : Bool) :=
  ∀ x : I → Bool, (∀ i, x i = takeBit x (f i)) ↔
    ∃ b : Bool, (b = true → on = true) ∧ x = fun _ => b

inductive reaches (p : I → I) (j : I) : I → Prop
  | hit : reaches p j j
  | step {i} : reaches p j (p i) → reaches p j i

def cycle (p : I → I) := ∀ i j, reaches p j i

theorem constant (p : I → I) (all : cycle p) (x : I → Bool)
    (eq : ∀ i, x i = x (p i)) (i j : I) : x i = x j := by
  induction all i j with
  | hit => rfl
  | @step i _ ih => exact (eq i).trans ih

theorem intact (p : I → I) (all : cycle p) (o : I) :
    follow (fun i => some (p i)) true := by
  intro x
  constructor
  · intro sol
    exact ⟨x o, fun _ => rfl, funext fun i => constant p all x sol i o⟩
  · rintro ⟨b,_,rfl⟩ i
    rfl

theorem broken (p : I → I) (all : cycle p) (j : I) (h : I → Option I)
    (miss : h j = none) (rest : ∀ i, i ≠ j → h i = some (p i)) : follow h false := by
  intro x
  constructor
  · intro sol
    have base := sol j
    rw [miss] at base
    refine ⟨false, fun e => e, ?_⟩
    funext i
    induction all i j with
    | hit => exact base
    | @step i _ ih =>
      by_cases e : i = j
      · exact e.symm ▸ base
      have t := sol i
      rw [rest i e] at t
      exact t.trans ih
  · rintro ⟨b,off,rfl⟩ i
    cases b with
    | false => cases h i <;> rfl
    | true => exact False.elim (Bool.noConfusion (off rfl))

variable (x : System I B A Z)
def h (i : I) := x.d (x.a (x.b (x.g i)))

structure First (I B A Z : Type) where
  c : I → Bool
  x : Z → Bool
  r : I → Bool
  v : I → Bool
  t : A → Bool
  w : B → Bool
  y : Z → Bool
  d : Z → Bool

def pack (e f w : Bool) : First I B A Z :=
  ⟨fun _ => e, fun z => bit e (x.d z), fun _ => f, fun _ => f,
    fun a => bit f (x.d (x.a a)), fun b => bit w (x.d (x.a (x.b b))),
    fun z => bit w (x.d z), fun _ => false⟩

def s (u : First I B A Z) : First I B A Z :=
  ⟨fun _ => true, fun z => bit true (x.d z), u.c, u.c, fun a => u.x (x.a a),
    fun b => u.t (x.b b), fun z => copyOr u.r (x.d z) (u.d z), fun _ => false⟩

variable (next : I → I)

def p (u : First I B A Z) : First I B A Z :=
  ⟨fun i => u.r (next i), fun z => copyOr u.v (x.d z) (u.d z),
    fun i => u.w (x.g i), fun i => u.w (x.g i), fun a => u.y (x.a a),
    fun _ => false, fun _ => false, fun _ => false⟩

theorem step (e f : Bool) : s x (pack x e f false) = pack x true e f := by
  rfl

theorem tails (o : I) (order : cycle next) (on : Bool) (alive : follow (h x) on)
    (u : First I B A Z) : p x next (s x u) = u ↔
      ∃ e f, (f = true → on = true) ∧ u = pack x e f false := by
  constructor
  · intro eq
    have c : ∀ i, u.c i = u.c (next i) := fun i =>
      congrArg (fun v => v.c i) eq.symm
    have cu : u.c = fun _ => u.c o := funext fun i => constant next order _ c i o
    have dz : u.d = fun _ => false := congrArg First.d eq.symm
    have t (a) : u.t a = takeBit u.r (x.d (x.a a)) := by
      have ed : u.t a = copyOr u.r (x.d (x.a a)) (u.d (x.a a)) :=
        congrArg (fun v => v.t a) eq.symm
      rw [dz] at ed
      exact ed
    have ri (i) : u.r i = u.t (x.b (x.g i)) := congrArg (fun v => v.r i) eq.symm
    have vi (i) : u.v i = u.r i :=
      (congrArg (fun v => v.v i) eq.symm).trans (ri i).symm
    obtain ⟨f, ok, rf⟩ := (alive u.r).mp (fun i => (ri i).trans (t _))
    refine ⟨u.c o, f, ok, ?_⟩
    have xx : u.x = fun z => bit (u.c o) (x.d z) := by
      funext z
      have e : u.x z = copyOr u.c (x.d z) false := congrArg (fun v => v.x z) eq.symm
      rw [cu] at e
      exact e
    have tt : u.t = fun a => bit f (x.d (x.a a)) := by
      funext a
      have b := t a
      rw [rf] at b
      exact b
    have ww : u.w = fun _ => false := congrArg First.w eq.symm
    have yy : u.y = fun _ => false := congrArg First.y eq.symm
    have null (j : Option I) : bit false j = false := by cases j <;> rfl
    have eta : u = ⟨u.c,u.x,u.r,u.v,u.t,u.w,u.y,u.d⟩ := rfl
    have vv := funext vi
    rw [eta]
    simp only [pack, vv, rf, xx, tt, ww, yy, dz, null]
    congr 1
  · rintro ⟨e,f,ok,rfl⟩
    have r := (alive (fun _ => f)).mpr ⟨f,ok,rfl⟩
    have z (j : Option I) : bit false j = false := by cases j <;> rfl
    have fixed : (fun i => bit f (x.d (x.a (x.b (x.g i))))) = fun _ => f :=
      funext fun i => (r i).symm
    rw [step]
    simp only [p, pack, fixed, z]
    rfl

structure Second (I B A Z : Type) where
  j : I → Bool
  k : B → Bool
  l : A → Bool
  g : Z → Bool
  d : Z → Bool

def code (j : Bool) : Second I B A Z :=
  ⟨fun _ => j, fun b => bit j (x.d (x.a (x.b b))),
    fun a => bit j (x.d (x.a a)), fun z => bit j (x.d z), fun _ => false⟩

def loop (u : Second I B A Z) : Second I B A Z := {u with d := fun _ => false}

def pred (u : Second I B A Z) : Second I B A Z :=
  ⟨fun i => u.k (x.g i), fun b => u.l (x.b b), fun a => u.g (x.a a),
    fun z => copyOr u.j (x.d z) (u.d z), fun _ => false⟩

theorem loops (on : Bool) (alive : follow (h x) on) (u : Second I B A Z) :
    pred x (loop u) = u ↔ ∃ j, (j = true → on = true) ∧ u = code x j := by
  constructor
  · intro eq
    have gg (z) : u.g z = takeBit u.j (x.d z) := congrArg (fun v => v.g z) eq.symm
    have ll (a) : u.l a = takeBit u.j (x.d (x.a a)) :=
      (congrArg (fun v => v.l a) eq.symm).trans (gg _)
    have kk (b) : u.k b = takeBit u.j (x.d (x.a (x.b b))) :=
      (congrArg (fun v => v.k b) eq.symm).trans (ll _)
    have jj (i) : u.j i = takeBit u.j (h x i) :=
      (congrArg (fun v => v.j i) eq.symm).trans (kk _)
    obtain ⟨j, ok, eqj⟩ := (alive u.j).mp jj
    refine ⟨j, ok, ?_⟩
    have eta : u = ⟨u.j,u.k,u.l,u.g,u.d⟩ := rfl
    have dz : u.d = fun _ => false := congrArg Second.d eq.symm
    rw [eta]
    simp only [code, funext gg, funext ll, funext kk, eqj, dz]
    rfl
  · rintro ⟨j,ok,rfl⟩
    have r := (alive (fun _ => j)).mpr ⟨j,ok,rfl⟩
    have fixed : (fun i => bit j (x.d (x.a (x.b (x.g i))))) = fun _ => j :=
      funext fun i => (r i).symm
    simp only [loop, code, pred, fixed]
    rfl

#print axioms intact
#print axioms broken
#print axioms tails
#print axioms loops
end Chains
