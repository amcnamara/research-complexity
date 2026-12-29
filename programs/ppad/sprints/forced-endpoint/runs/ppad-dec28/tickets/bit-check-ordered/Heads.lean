import Std

/- Check every edge by its head. The successor flag tests may be any
   functions of the data that vanish at zero. No assumption about
   distinct data reads is needed for this graph calculation. -/
namespace OrderedHeads

structure Vertex (I J : Type) where
  colour : Bool
  tag : Bool
  data : I → Bool
  flag : J → Bool

abbrev Tests (I J : Type) := (I → Bool) → J → Bool

variable {I J : Type}

def zeros {X : Type} : X → Bool := fun _ => false

def source : Vertex I J := ⟨false, false, zeros, zeros⟩

def middle (d : I → Bool) : Vertex I J := ⟨false, true, d, zeros⟩

def last (d : I → Bool) (a : Tests I J) : Vertex I J := ⟨true, false, d, a d⟩

def S (d : I → Bool) (a : Tests I J) (x : Vertex I J) : Vertex I J :=
  ⟨x.tag, !x.tag, d, fun j => a x.data j && !x.flag j⟩

def P (d : I → Bool) (b : Tests I J) (y : Vertex I J) : Vertex I J :=
  ⟨false, y.colour, if y.colour then d else zeros, fun j => b y.data j && y.flag j⟩

def clear (d : I → Bool) (a b : Tests I J) : Prop :=
  ∀ j, (a d j && b d j) = false

theorem oneFlag (s p u : Bool) :
    (s && !(p && u)) = u ↔ u = s ∧ (s && p) = false := by
  cases s <;> cases p <;> cases u <;> decide

variable (d : I → Bool) (a b : Tests I J)

theorem valid (hz : a zeros = zeros) :
    P d b source = source ∧ S d a source = middle d ∧
    P d b (middle d) = source ∧ S d a (middle d) = last d a ∧
    source ≠ (middle d : Vertex I J) ∧ source ≠ last d a ∧ middle d ≠ last d a := by
  simp [source, middle, last, S, P, hz, zeros]
  rfl

theorem lastIn (h : clear d a b) : P d b (last d a) = middle d := by
  have eq : (fun j => b d j && a d j) = zeros := by
    funext j
    rw [Bool.and_comm]
    exact h j
  simp [P, last, middle, eq]

theorem head (hz : a zeros = zeros) (y : Vertex I J)
    (hy : S d a (P d b y) = y) :
    y = middle d ∨ (clear d a b ∧ y = last d a) := by
  rcases y with ⟨c,t,z,u⟩
  have ht : (!c) = t := congrArg Vertex.tag hy
  have hd : d = z := congrArg Vertex.data hy
  subst t
  subst z
  cases c with
  | false =>
    have hu : (fun j => a zeros j && !(b d j && u j)) = u :=
      congrArg Vertex.flag hy
    rw [hz] at hu
    exact .inl (by rw [← hu]; rfl)
  | true =>
    have hu : (fun j => a d j && !(b d j && u j)) = u :=
      congrArg Vertex.flag hy
    have hj := fun j => (oneFlag (a d j) (b d j) (u j)).mp (congrFun hu j)
    have eq : u = a d := funext (fun j => (hj j).1)
    exact .inr ⟨fun j => (hj j).2, by rw [eq]; rfl⟩

theorem edge (hz : a zeros = zeros) (x y : Vertex I J) :
    S d a x = y ∧ P d b y = x ↔
    (x = source ∧ y = middle d) ∨ (clear d a b ∧ x = middle d ∧ y = last d a) := by
  obtain ⟨_, h₁, h₂, h₃, _⟩ := valid d a b hz
  constructor
  · rintro ⟨hs,hp⟩
    have hy : S d a (P d b y) = y := by rw [hp, hs]
    rcases head d a b hz y hy with h | ⟨hc,h⟩
    · exact .inl ⟨by rw [← hp, h, h₂], h⟩
    · exact .inr ⟨hc, by rw [← hp, h, lastIn d a b hc], h⟩
  · rintro (⟨rfl,rfl⟩ | ⟨hc,rfl,rfl⟩)
    · exact ⟨h₁,h₂⟩
    · exact ⟨h₃,lastIn d a b hc⟩

#print axioms oneFlag
#print axioms valid
#print axioms head
#print axioms edge

end OrderedHeads
