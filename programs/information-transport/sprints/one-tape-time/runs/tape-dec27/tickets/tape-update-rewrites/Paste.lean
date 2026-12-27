import Std

/- A cut records the held input letter, including the permanent marker.
   A local relation chooses an action without seeing the following letter.
   State and symbol codes are natural numbers. The lemmas need no bound
   on the two alphabets. -/
namespace Pasting

abbrev Word := List Bool
abbrev Tape := Int → Nat

structure Port where
  pos : Int
  state : Nat
  held : Option Bool

structure Config where
  port : Port
  tape : Tape

/-- current state, held letter, work symbol, new state, new symbol,
    work displacement, input advance flag -/
abbrev Table := Nat → Option Bool → Nat → Nat → Nat → Int → Bool → Prop

inductive Input : Bool → Option Bool → Word → Option Bool → Prop where
  | hold (a : Option Bool) : Input false a [] a
  | read (a : Bool) (b : Option Bool) : Input true (some a) [a] b

theorem Input.observed {a b w f} (step : Input f a w b)
    (tail : Word) (ht : tail.head? = b) : (w ++ tail).head? = a := by
  cases step with
  | hold => exact ht
  | read => rfl

inductive Edge (M : Table) : Config → Word → Config → Prop where
  | step {x y : Port} {t u : Tape} {w : Word} {f : Bool} {s : Nat}
      (act : M x.state x.held (t x.pos) y.state s (y.pos - x.pos) f)
      (localMove : -1 ≤ y.pos - x.pos ∧ y.pos - x.pos ≤ 1)
      (input : Input f x.held w y.held)
      (write : ∀ i, u i = if i = x.pos then s else t i) :
      Edge M ⟨x,t⟩ w ⟨y,u⟩

inductive Path (M : Table) : Config → Word → Config → Prop where
  | nil (x : Config) : Path M x [] x
  | more {x y z u v} (head : Edge M x u y) (tail : Path M y v z) :
      Path M x (u ++ v) z

variable {M : Table} {x y z : Config} {u v : Word}

theorem Path.glue (a : Path M x u y) (b : Path M y v z) :
    Path M x (u ++ v) z := by
  induction a with
  | nil => exact b
  | more h _ ih =>
    rw [List.append_assoc]
    exact .more h (ih b)

/-- This stronger predicate includes agreement with the actual unread
    input at every cut, not just the overall entry and exit. -/
inductive Replay (M : Table) : Config → Word → Config → Word → Prop where
  | nil {x w} (held : w.head? = x.port.held) : Replay M x w x w
  | more {x y z w rest final} (h : Edge M x w y)
      (held : (w ++ rest).head? = x.port.held)
      (next : Replay M y rest z final) : Replay M x (w ++ rest) z final

theorem Path.expose (h : Path M x u y) (tail : Word)
    (ht : tail.head? = y.port.held) :
    (u ++ tail).head? = x.port.held ∧ Replay M x (u ++ tail) y tail := by
  induction h with
  | nil => exact ⟨ht, .nil ht⟩
  | more e _ ih =>
    obtain ⟨hnext, hr⟩ := ih ht
    cases e with
    | step act loc inp wr =>
      rw [List.append_assoc]
      have hc := inp.observed _ hnext
      exact ⟨hc, .more (.step act loc inp wr) hc hr⟩

/-- Every step reads a site in I and writes the old symbol. -/
inductive Visit (M : Table) (I : Int → Prop) (t : Tape) :
    Port → Word → Port → Prop where
  | nil (a : Port) : Visit M I t a [] a
  | more {a b c : Port} {f w v} (inside : I a.pos)
      (act : M a.state a.held (t a.pos) b.state (t a.pos) (b.pos-a.pos) f)
      (localMove : -1 ≤ b.pos-a.pos ∧ b.pos-a.pos ≤ 1)
      (inp : Input f a.held w b.held) (tail : Visit M I t b v c) :
      Visit M I t a (w ++ v) c

theorem transplant {I : Int → Prop} {t r : Tape} {a b : Port}
    (d : Visit M I t a u b) (agree : ∀ i, I i → t i = r i) :
    Path M ⟨a,r⟩ u ⟨b,r⟩ := by
  induction d with
  | nil => exact .nil _
  | @more a b c f w v inside act loc inp _ ih =>
    rw [agree _ inside] at act
    refine .more (.step act loc inp ?_) ih
    intro i
    split
    next eq => rw [eq]
    next => rfl

/-- A menu is the set of available consumed words at one slot. A fixed
    gap is represented by a singleton, also when it consumes nothing. -/
abbrev Menu := Word → Prop

def Separated (L : Nat) (A : Menu) :=
  ∀ u v, A u → A v → u = v ∨
    (L ≤ u.length ∧ L ≤ v.length ∧ u.take L ≠ v.take L)

inductive Slots (M : Table) (L : Nat) : Config → List Menu → Config → Prop where
  | nil (x : Config) : Slots M L x [] x
  | next {x y z} {A : Menu} {r : List Menu}
      (paths : ∀ w, A w → Path M x w y)
      (sep : Separated L A) (other : Slots M L y r z) :
      Slots M L x (A :: r) z

inductive Picks : List Menu → List Word → Prop where
  | nil : Picks [] []
  | next {A : Menu} {w r ws} (ok : A w) (more : Picks r ws) :
      Picks (A :: r) (w :: ws)

variable {L : Nat} {s : List Menu} {us vs : List Word}

theorem Slots.path (p : Slots M L x s y) (h : Picks s us) :
    Path M x us.flatten y := by
  induction p generalizing us with
  | nil => cases h; exact .nil _
  | next paths _ _ ih =>
    cases h with
    | next ok more => exact (paths _ ok).glue (ih more)

theorem paste (p : Slots M L x s y) (h : Picks s us)
    (halt : y.port.held = none) : Replay M x us.flatten y [] := by
  have done := ((p.path h).expose [] halt.symm).2
  rw [List.append_nil] at done
  exact done

theorem distinguish (p : Slots M L x s y) (h : Picks s us)
    (k : Picks s vs) (eq : us.flatten = vs.flatten) : us = vs := by
  induction p generalizing us vs with
  | nil => cases h; cases k; rfl
  | @next x y z A r _ sep _ ih =>
    cases h with
    | @next _ u _ us hu htail =>
      cases k with
      | @next _ v _ vs hv ktail =>
        change u ++ us.flatten = v ++ vs.flatten at eq
        have head : u = v := by
          rcases sep u v hu hv with same | ⟨lu, lv, diff⟩
          · exact same
          · have e := congrArg (List.take L) eq
            rw [List.take_append_of_le_length lu, List.take_append_of_le_length lv] at e
            exact False.elim (diff e)
        subst v
        have rest := ih htail ktail (List.append_cancel_left eq)
        rw [rest]

#print axioms transplant
#print axioms paste
#print axioms distinguish

end Pasting
