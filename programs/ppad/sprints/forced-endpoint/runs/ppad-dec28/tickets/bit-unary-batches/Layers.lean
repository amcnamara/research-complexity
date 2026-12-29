import Std

/-! All vertices and both maps in layers.md. No injectivity assumptions on the
three address tables. The only assumptions are on their composite targets. -/
namespace UnaryBatches

abbrev Label (I : Type) := I × Bool

structure Data (I A B : Type) where
  sign : I → Bool
  α : A → Label I
  β : B → A
  γ : I → B

structure Vertex (I A B : Type) where
  c : Bool
  d : Bool
  x : Label I → Bool
  r : I → Bool
  t : A → Bool
  w : B → Bool
  y : Label I → Bool

variable {I A B : Type} (D : Data I A B) (o : I)

def zero : Vertex I A B :=
  ⟨false, false, fun _ => false, fun _ => false, fun _ => false,
    fun _ => false, fun _ => false⟩

def live (z : Label I) := z.2 == D.sign z.1

def select (z : Label I) (a d : Bool) := if live D z then a else d

def succ (v : Vertex I A B) : Vertex I A B :=
  ⟨!v.r o, false, fun z => live D z ^^ select D z (v.r o) v.d,
    fun _ => v.c, fun a => v.x (D.α a), fun b => v.t (D.β b),
    fun z => select D z (v.r z.1) v.d⟩

def pred (v : Vertex I A B) : Vertex I A B :=
  ⟨v.r o, false, fun z => select D z (v.r o) v.d, fun i => v.w (D.γ i),
    fun a => v.y (D.α a), fun _ => false, fun _ => false⟩

def tail (v : Vertex I A B) := pred D o (succ D o v) = v
def head (v : Vertex I A B) := succ D o (pred D o v) = v
def answer (v : Vertex I A B) := v ≠ zero ∧
  ((tail D o v ∧ ¬ head D o v) ∨ (head D o v ∧ ¬ tail D o v))

def valid := pred D o zero = zero ∧ succ D o zero ≠ zero ∧ pred D o (succ D o zero) = zero

def forced (b : Bool) := valid D o ∧ (∃ v, answer D o v) ∧
  ∀ v, answer D o v → v.c = b

def lastIndex (i : I) := D.α (D.β (D.γ i))

def target (i : I) : Option I :=
  let z := lastIndex D i
  if live D z then some z.1 else none

inductive Reach (f : I → I) (j : I) : I → Prop
  | here : Reach f j j
  | step {i : I} : Reach f j (f i) → Reach f j i

def cycle (f : I → I) := ∀ i j, Reach f j i

def intact (f : I → I) := cycle f ∧ ∀ i, target D i = some (f i)
def broken (f : I → I) (j : I) := cycle f ∧ target D j = none ∧
  ∀ i, i ≠ j → target D i = some (f i)

def layer (c k : Bool) : Vertex I A B :=
  ⟨c, false, fun z => select D z c false, fun _ => k,
    fun a => select D (D.α a) k false, fun _ => false, fun _ => false⟩

theorem layer_zero : layer D false false = zero := by
  simp [layer, zero, select]

theorem next (c : Bool) : succ D o (layer D c false) = layer D true c := by
  simp only [succ, layer]
  congr 1 <;> funext z <;> simp [select]

theorem valid_all : valid D o := by
  have first : succ D o zero = layer D true false := by
    simpa only [layer_zero] using next D o false
  unfold valid
  rw [first]
  refine ⟨?_, ?_, ?_⟩
  · simp [pred, zero, select]
  · intro h
    exact Bool.noConfusion (congrArg Vertex.c h)
  · simp [pred, layer, zero, select]

theorem incoming {v u : Vertex I A B} (t : tail D o v) (h : succ D o v = u) :
    head D o u := by
  subst u
  unfold head
  unfold tail at t
  rw [t]

theorem previous {v : Vertex I A B} (h : head D o v) :
    ∃ u, tail D o u ∧ succ D o u = v := by
  refine ⟨pred D o v, ?_, h⟩
  unfold tail
  unfold head at h
  rw [h]

theorem relation {v : Vertex I A B} (t : tail D o v) (i : I) :
    v.r i = (target D i).elim false v.r := by
  have hr := congrArg (fun a => a.r i) t.symm
  have ht := congrArg (fun a => a.t (D.β (D.γ i))) t.symm
  change v.r i = v.t (D.β (D.γ i)) at hr
  have hd : v.d = false := congrArg Vertex.d t.symm
  change v.t (D.β (D.γ i)) = select D (lastIndex D i) (v.r (lastIndex D i).1) v.d at ht
  rw [hr, ht, hd]
  simp only [select, target]
  split <;> rfl

theorem form {v : Vertex I A B} (t : tail D o v) {k : Bool}
    (r : ∀ i, v.r i = k) : v = layer D v.c k := by
  have hd : v.d = false := congrArg Vertex.d t.symm
  have hr : (fun i => v.t (D.β (D.γ i))) = fun _ => k :=
    (congrArg Vertex.r t).trans (funext r)
  have lhs : pred D o (succ D o v) = layer D v.c k := by
    simp only [pred, succ, layer, hr, r, hd]
  exact Eq.trans t.symm lhs

theorem all_low (c : Bool) : tail D o (layer D c false) := by
  simp [tail, pred, succ, layer, select]

theorem all_high {f : I → I} (h : intact D f) (c : Bool) :
    tail D o (layer D c true) := by
  have hh (i : I) : select D (D.α (D.β (D.γ i))) true false = true := by
    have e := h.2 i
    change select D (lastIndex D i) true false = true
    unfold target at e
    simp only [select]
    split <;> simp_all
  simp only [tail, pred, succ, layer, hh]

theorem intact_tails {f : I → I} (h : intact D f) (v : Vertex I A B) :
    tail D o v ↔ ∃ c k, v = layer D c k := by
  constructor
  · intro t
    refine ⟨v.c, v.r o, form D o t ?_⟩
    intro i
    induction h.1 i o with
    | here => rfl
    | @step i _ ih =>
      have e := relation D o t i
      rw [h.2 i] at e
      exact e.trans ih
  · rintro ⟨c, k, rfl⟩
    cases k
    · exact all_low D o c
    · exact all_high D o h c

theorem broken_tails {f : I → I} {j : I} (h : broken D f j) (v : Vertex I A B) :
    tail D o v ↔ ∃ c, v = layer D c false := by
  constructor
  · intro t
    have hj : v.r j = false := by
      have e := relation D o t j
      rwa [h.2.1] at e
    refine ⟨v.c, form D o t ?_⟩
    intro i
    induction h.1 i j with
    | here => exact hj
    | @step i _ ih =>
      by_cases e : i = j
      · exact e.symm ▸ hj
      have r := relation D o t i
      rw [h.2.2 i e] at r
      exact r.trans ih
  · rintro ⟨c, rfl⟩
    exact all_low D o c

theorem red_heads (k : Bool) : head D o (layer D true k) :=
  incoming D o (all_low D o k) (next D o k)

theorem intact_blue {f : I → I} (h : intact D f) : forced D o false := by
  refine ⟨valid_all D o, ?_, ?_⟩
  · refine ⟨layer D false true, ?_, Or.inl ⟨all_high D o h false, ?_⟩⟩
    · intro e
      exact Bool.noConfusion (congrArg (fun v => v.r o) e)
    · intro hd
      obtain ⟨u, t, e⟩ := previous D o hd
      obtain ⟨c, k, rfl⟩ := (intact_tails D o h u).mp t
      cases k
      · exact Bool.noConfusion (congrArg Vertex.c e)
      · have hy := congrArg (fun v => v.y (o, D.sign o)) e
        simp [succ, layer, select, live] at hy
  · rintro v ⟨_, ⟨t, nh⟩ | ⟨hd, nt⟩⟩
    · obtain ⟨c, k, rfl⟩ := (intact_tails D o h v).mp t
      cases c
      · rfl
      · exact False.elim (nh (red_heads D o k))
    · obtain ⟨u, t, rfl⟩ := previous D o hd
      obtain ⟨c, k, rfl⟩ := (intact_tails D o h u).mp t
      cases k
      · exact False.elim (nt ((intact_tails D o h _).mpr ⟨true, c, next D o c⟩))
      · rfl

theorem broken_red {f : I → I} {j : I} (h : broken D f j) : forced D o true := by
  refine ⟨valid_all D o, ?_, ?_⟩
  · refine ⟨layer D true true, ?_, Or.inr ⟨red_heads D o true, ?_⟩⟩
    · intro e
      exact Bool.noConfusion (congrArg Vertex.c e)
    · intro t
      obtain ⟨c, e⟩ := (broken_tails D o h _).mp t
      exact Bool.noConfusion (congrArg (fun v => v.r o) e)
  · rintro v ⟨nz, ⟨t, _⟩ | ⟨hd, _⟩⟩
    · obtain ⟨c, rfl⟩ := (broken_tails D o h v).mp t
      cases c
      · exact False.elim (nz (layer_zero D))
      · rfl
    · obtain ⟨u, t, rfl⟩ := previous D o hd
      obtain ⟨c, rfl⟩ := (broken_tails D o h u).mp t
      rfl

#print axioms intact_tails
#print axioms broken_tails
#print axioms intact_blue
#print axioms broken_red
end UnaryBatches
