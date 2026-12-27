import Pullback

/-! A choice of a valid step at each physical vertex fixes a circuit.
    The same step is used for every row and every erasure pattern. -/
namespace LiftLinear

open LiftSynth

variable {I E O : Type} {s : Nat}

abbrev Table (I : Type) := I → Bool → Bool
abbrev Word (I : Type) := I → Bool → Prop

structure Clause (I O : Type) where
  uses : O → I → Prop
  wrong : O → I → Bool → Prop

def violates (C : Clause I O) (a : E → I → Bool) (x : E)
    (b : Table I) (o : O) : Prop :=
  ∀ i, C.uses o i → C.wrong o i (b i (a x i))

variable {C : Clause I O} {a : E → I → Bool}
variable (D : Cover (violates C a) s)

inductive Step (v : Fin s) where
  | leaf (o : O) (ok : ∀ x, D.left v x → ∀ y, D.right v y → violates C a x y o)
  | fork (u w : Fin s) (hu : u < v) (hw : w < v)
      (ok : ∀ x, D.left v x → ∀ y, D.right v y →
        (D.left u x ∧ D.right u y) ∨ (D.left w x ∧ D.right w y))

theorem hasStep (v : Fin s) : Nonempty (Step D v) := by
  rcases D.step v with ⟨o,h⟩ | ⟨u,w,i,j,h⟩
  · exact ⟨.leaf o h⟩
  · exact ⟨.fork u w i j h⟩

variable (plan : ∀ v, Step D v)

/-- For fixed column sets the internal rule has only two Boolean arguments. -/
def pass (Y : Word I) (v : Fin s) : Prop :=
  match plan v with
  | .leaf o _ => ∀ i, C.uses o i → ∃ x, D.left v x ∧ Y i (a x i)
  | .fork u w _ _ _ => ∀ b, D.right v b →
      (pass Y u ∧ D.right u b) ∨ (pass Y w ∧ D.right w b)
termination_by v.val
decreasing_by all_goals assumption

theorem original (x : E) (Y : Word I) (offered : ∀ i, Y i (a x i))
    (v : Fin s) (h : D.left v x) : pass D plan Y v := by
  rw [pass]
  cases plan v with
  | leaf o ok => exact fun i _ => ⟨x, h, offered i⟩
  | fork u w hu hw ok =>
    intro b hb
    rcases ok x h b hb with ⟨hx,hb'⟩ | ⟨hx,hb'⟩
    · exact .inl ⟨original x Y offered u hx,hb'⟩
    · exact .inr ⟨original x Y offered w hx,hb'⟩
termination_by v.val
decreasing_by all_goals assumption

theorem monotone (Y Z : Word I) (h : ∀ i j, Y i j → Z i j)
    (v : Fin s) (hv : pass D plan Y v) : pass D plan Z v := by
  rw [pass] at hv ⊢
  cases p : plan v with
  | leaf o ok =>
    rw [p] at hv
    intro i hi
    obtain ⟨x,hx,hy⟩ := hv i hi
    exact ⟨x,hx,h i _ hy⟩
  | fork u w hu hw ok =>
    rw [p] at hv
    intro b hb
    rcases hv b hb with ⟨hx,hb'⟩ | ⟨hx,hb'⟩
    · exact .inl ⟨monotone Y Z h u hx,hb'⟩
    · exact .inr ⟨monotone Y Z h w hx,hb'⟩
termination_by v.val
decreasing_by all_goals assumption

/-- A row map need only offer some witness per variable. Any offered
    address must give the actual value under the local column map. -/
def copy {X : Type} (addr : X → I → Bool) (Y : X → Word I)
    (cols : Table I → Table I)
    (root : ∀ x, pass D plan (Y x) D.root)
    (read : ∀ x b i j, Y x i j → cols b i j = b i (addr x i)) :
    Cover (violates C addr) s where
  left v x := pass D plan (Y x) v
  right v b := D.right v (cols b)
  root := D.root
  fullL := root
  fullR b := D.fullR _
  step := by
    intro v
    cases p : plan v with
    | leaf o ok =>
      refine .inl ⟨o, ?_⟩
      intro x hx b hb i hi
      rw [pass,p] at hx
      obtain ⟨z,hz,hy⟩ := hx i hi
      have hw := ok z hz (cols b) hb i hi
      rw [read x b i _ hy] at hw
      exact hw
    | fork u w hu hw ok =>
      refine .inr ⟨u,w,hu,hw,?_⟩
      intro x hx b hb
      rw [pass,p] at hx
      exact hx (cols b) hb

def star (J : I → Prop) (d x : I → Bool) : Word I :=
  fun i j => J i ∨ j = (x i ^^ d i)

def transform (J : I → Prop) [DecidablePred J] (d u : I → Bool)
    (b : Table I) : Table I :=
  fun i j => if J i then b i (u i) else b i (j ^^ d i)

/-- A copy for one shift, one mask and one specification of its actual bits. -/
def shifted {X : Type} (addr : X → I → Bool)
    (J : I → Prop) [DecidablePred J] (d u : I → Bool)
    (agree : ∀ x i, J i → addr x i = u i)
    (root : ∀ x, pass D plan (star J d (addr x)) D.root) :
    Cover (violates C addr) s :=
  copy D plan addr (fun x => star J d (addr x)) (transform J d u) root (by
    intro x b i j h
    by_cases hi : J i
    · simp [transform,hi,agree x i hi]
    · have eq := h.resolve_left hi
      rw [eq]
      simp [transform,hi])

#print axioms LiftLinear.hasStep
#print axioms LiftLinear.original
#print axioms LiftLinear.monotone
#print axioms LiftLinear.copy
#print axioms LiftLinear.shifted
end LiftLinear
