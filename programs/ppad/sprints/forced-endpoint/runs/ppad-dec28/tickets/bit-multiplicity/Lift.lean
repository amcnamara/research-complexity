/-!
Keeping numeric locality in the multiplicity transfer. This file uses only Lean core.
Instantiate fixed with Multiplicity.fixed, taking output to be the head of the list.
The two arity bounds and the conjugation of the distinguished source are in lift.md.
-/

namespace Lift

abbrev Word (ι : Type) := ι → Bool
def blank {ι : Type} : Word ι := fun _ => false

variable {ι Z : Type}

structure Memory (ι Z : Type) where
  tag : Bool
  w : Word ι
  z : Z
  e : Bool
  mask : Word ι
  q : Word ι
  bad : Bool
  d : Bool

structure Label (ι Z : Type) where
  colour : Bool
  left : Word ι
  x : Word ι
  right : Word ι
  mem : Memory ι Z

def guard (mask q : Word ι) : Word ι := fun j => mask j && !q j

theorem guardBit (b d : Bool) : (b && !d) = d ↔ b = false ∧ d = false := by
  cases b <;> cases d <;> decide

theorem guardWord (mask q : Word ι) : guard mask q = q ↔ mask = blank ∧ q = blank := by
  constructor
  · intro h
    have H (j : ι) := (guardBit (mask j) (q j)).mp (congrFun h j)
    exact ⟨funext (fun j => (H j).1), funext (fun j => (H j).2)⟩
  · rintro ⟨rfl, rfl⟩
    rfl

variable (i : ι) (S P : Word ι → Word ι)
variable (F : Word ι → Z → Z) (T : Word ι → Z) (out : Z → Bool)
variable (fixed : ∀ w z, F w z = z ↔ z = T w)

def idle : Memory ι Z :=
  ⟨false, blank, T blank, false, blank, blank, false, false⟩

def active (w : Word ι) : Memory ι Z :=
  ⟨true, w, T w, w i ^^ S blank i, blank, blank, false, false⟩

def step (x : Word ι) (m : Memory ι Z) : Memory ι Z :=
  ⟨m.tag,
   (fun j => m.tag && m.w j),
   F m.w m.z,
   m.w i ^^ (m.tag && S blank i),
   (fun j => m.tag && x j),
   guard m.mask m.q,
   m.tag && !out m.z,
   m.bad && !m.d⟩

include fixed in
theorem memory (x : Word ι) (m : Memory ι Z) :
    step i S F out x m = m ↔
    m = idle T ∨ (x = blank ∧ ∃ w, out (T w) = true ∧ m = active i S T w) := by
  rcases m with ⟨a,w,z,e,mask,q,bad,d⟩
  cases a
  · simp only [step, Memory.mk.injEq, fixed, guardWord, guardBit, Bool.false_and]
    constructor
    · rintro ⟨_, hw, rfl, he, _, ⟨rfl, rfl⟩, _, rfl, rfl⟩
      change blank = w at hw
      subst w e
      exact Or.inl rfl
    · rintro (h | ⟨_, w', _, h⟩)
      · cases h
        simp [blank]
        rfl
      · cases h
  · simp only [step, Memory.mk.injEq, fixed, guardWord, guardBit, Bool.true_and]
    constructor
    · rintro ⟨_, _, rfl, rfl, hx, ⟨rfl, rfl⟩, h, rfl, rfl⟩
      exact Or.inr ⟨hx, w, by simpa using h, rfl⟩
    · rintro (h | ⟨rfl, w', ok, h⟩)
      · cases h
      · cases h
        simp [ok]

def forward (u : Label ι Z) : Label ι Z :=
  ⟨u.right i ^^ u.mem.e, u.x, S u.x, S u.right, step i S F out u.x u.mem⟩

def backward (v : Label ι Z) : Label ι Z :=
  ⟨v.left i ^^ v.mem.w i, P v.left, P v.x, S v.left, v.mem⟩

def base (x : Word ι) : Label ι Z := ⟨x i, P x, x, S x, idle T⟩

def attached (w x : Word ι) : Label ι Z := ⟨w i, P x, x, S x, active i S T w⟩

include fixed in
theorem baseStep (x : Word ι) (h : P (S x) = x) :
    forward i S F out (base i S P T x) = base i S P T (S x) := by
  have hm := (memory i S F T out fixed x (idle T)).mpr (Or.inl rfl)
  simp only [base, forward, hm, h]
  simp [idle]

include fixed in
theorem extraStep (h : P (S blank) = blank) (w : Word ι) (ok : out (T w) = true) :
    forward i S F out (attached i S P T w blank) = attached i S P T w (S blank) := by
  have hm := (memory i S F T out fixed blank (active i S T w)).mpr
    (Or.inr ⟨rfl, w, ok, rfl⟩)
  simp only [attached, forward, hm, h]
  have cancel (b c : Bool) : (b ^^ (c ^^ b)) = c := by cases b <;> cases c <;> rfl
  simp [active, cancel]

theorem source (p : P blank = blank) :
    backward i S P (base i S P T blank) = base i S P T blank := by
  simp [base, backward, p, idle, blank]

include fixed in
theorem edges (h : P (S blank) = blank) (u v : Label ι Z) :
    (forward i S F out u = v ∧ backward i S P v = u) ↔
    (∃ x, P (S x) = x ∧ u = base i S P T x ∧ v = base i S P T (S x)) ∨
    (∃ w, out (T w) = true ∧ u = attached i S P T w blank ∧
      v = attached i S P T w (S blank)) := by
  constructor
  · rintro ⟨rfl, H⟩
    rcases u with ⟨c,l,x,r,m⟩
    simp only [forward, backward, Label.mk.injEq] at H
    rcases H with ⟨hc, rfl, hx, rfl, hm⟩
    rw [hm] at hc
    subst c
    rcases (memory i S F T out fixed x m).mp hm with rfl | ⟨rfl, w, ok, rfl⟩
    · have E : (x i ^^ (idle T).w i) = x i := by simp [idle, blank]
      rw [E]
      exact Or.inl ⟨x, hx, rfl, baseStep i S P F T out fixed x hx⟩
    · have E : (blank i ^^ (active i S T w).w i) = w i := by simp [blank, active]
      rw [E]
      exact Or.inr ⟨w, ok, rfl, extraStep i S P F T out fixed h w ok⟩
  · rintro (⟨x, hx, rfl, rfl⟩ | ⟨w, ok, rfl, rfl⟩)
    · refine ⟨baseStep i S P F T out fixed x hx, ?_⟩
      simp [base, backward, hx, idle, blank]
    · refine ⟨extraStep i S P F T out fixed h w ok, ?_⟩
      simp only [attached, backward, h]
      simp [active, blank]

#print axioms guardWord
#print axioms memory
#print axioms source
#print axioms edges

end Lift
