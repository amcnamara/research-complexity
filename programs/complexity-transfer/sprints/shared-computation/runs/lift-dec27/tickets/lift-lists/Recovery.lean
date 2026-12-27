import Port

/- Price of observing just one signed difference. Copy arbitrary ranked binary
   covers. No syntax or locality restriction is placed on Bob's bit. -/
namespace ListRecovery
open ListPort
variable {I J V U : Type}
abbrev Table (I : Type) := I → Bool → Bool

structure Cover (V : Type) (R : Word I → J → Prop)
    (A : Word I → Prop) (B : Table I → Prop) where
  X : V → Word I → Prop
  Y : V → Table I → Prop
  root : V
  topX : ∀ a, A a → X root a
  topY : ∀ b, B b → Y root b
  rank : V → Nat
  step : ∀ u, (∃ j, ∀ a b, X u a → Y u b → R (ListPort.read a b) j) ∨
    ∃ v w, rank v < rank u ∧ rank w < rank u ∧ ∀ a b, X u a → Y u b →
      (X v a ∧ Y v b) ∨ (X w a ∧ Y w b)

variable {R : Word I → J → Prop}
variable {A A₀ A₁ : Word I → Prop} {B B₀ B₁ : Table I → Prop}

def join (D : Cover U R A₀ B₀) (E : Cover V R A₁ B₁)
    (split : ∀ a b, A a → B b → (A₀ a ∧ B₀ b) ∨ (A₁ a ∧ B₁ b)) :
    Cover (Option (Sum U V)) R A B where
  X v := match v with
    | none => A
    | some (.inl u) => D.X u
    | some (.inr w) => E.X w
  Y v := match v with
    | none => B
    | some (.inl u) => D.Y u
    | some (.inr w) => E.Y w
  root := none
  topX _ ha := ha
  topY _ hb := hb
  rank v := match v with
    | none => max (D.rank D.root) (E.rank E.root) + 1
    | some (.inl u) => D.rank u
    | some (.inr w) => E.rank w
  step := by
    intro v
    match v with
    | none =>
      refine .inr ⟨some (.inl D.root), some (.inr E.root),
        Nat.lt_succ_of_le (Nat.le_max_left _ _), Nat.lt_succ_of_le (Nat.le_max_right _ _), ?_⟩
      intro a b ha hb
      exact (split a b ha hb).elim
        (fun h => .inl ⟨D.topX _ h.1,D.topY _ h.2⟩)
        (fun h => .inr ⟨E.topX _ h.1,E.topY _ h.2⟩)
    | some (.inl u) =>
      rcases D.step u with leaf | ⟨s,t,hs,ht,h⟩
      · exact .inl leaf
      · exact .inr ⟨some (.inl s),some (.inl t),hs,ht,h⟩
    | some (.inr u) =>
      rcases E.step u with leaf | ⟨s,t,hs,ht,h⟩
      · exact .inl leaf
      · exact .inr ⟨some (.inr s),some (.inr t),hs,ht,h⟩

variable [DecidableEq I] (i : I) (p : Word I → Bool) (q : Table I → Bool)

def toggle (a : Word I) : Word I := fun j => if j = i then !(a j) else a j
def freeze (u : Bool) (b : Table I) : Table I := fun j w => if j = i then b j u else b j w
def force (s : Bool) (a : Word I) : Word I := if p a = s then a else toggle i a

theorem preserved (s u : Bool) (a : Word I) (b : Table I) (ha : a i = u) :
    ListPort.read (force i p s a) (freeze i u b) = ListPort.read a b := by
  subst u
  funext j
  by_cases e : j = i
  · simp [ListPort.read,freeze,e]
  · unfold force
    split <;> simp [ListPort.read,freeze,toggle,e]

abbrev Signed (V : Type) (R : Word I → J → Prop) (p : Word I → Bool)
    (q : Table I → Bool) (s : Bool) := Cover V R (fun a => p a = s) (fun b => q b ≠ s)

def copy (flipBit : ∀ a, p (toggle i a) = !(p a)) (u : Bool) {s : Bool}
    (D : Signed V R p q s) :
    Cover V R (fun a => a i = u) (fun b => q (freeze i u b) ≠ s) where
  X v a := a i = u ∧ D.X v (force i p s a)
  Y v b := D.Y v (freeze i u b)
  root := D.root
  topX := by
    intro a ha
    refine ⟨ha,D.topX _ ?_⟩
    change p (force i p s a) = s
    unfold force
    split
    · assumption
    · next ne =>
      rw [flipBit]
      cases hp : p a <;> cases s <;> simp [hp] at ne ⊢
  topY _ h := D.topY _ h
  rank := D.rank
  step := by
    intro v
    rcases D.step v with ⟨j,h⟩ | ⟨w,z,hw,hz,h⟩
    · refine .inl ⟨j,?_⟩
      intro a b ha hb
      rw [← preserved i p s u a b ha.1]
      exact h _ _ ha.2 hb
    · refine .inr ⟨w,z,hw,hz,?_⟩
      intro a b ha hb
      exact (h _ _ ha.2 hb).elim
        (fun r => .inl ⟨⟨ha.1,r.1⟩,r.2⟩)
        (fun r => .inr ⟨⟨ha.1,r.1⟩,r.2⟩)

def group (flipBit : ∀ a, p (toggle i a) = !(p a)) (u : Bool)
    (D : Signed U R p q false) (E : Signed V R p q true) :
    Cover (Option (Sum U V)) R (fun a => a i = u) (fun _ => True) :=
  join (copy i p q flipBit u D) (copy i p q flipBit u E) (by
    intro a b ha _
    cases e : q (freeze i u b)
    · exact .inr ⟨ha,by simp [e]⟩
    · exact .inl ⟨ha,by simp [e]⟩)

abbrev Copies (U V : Type) := Option (Sum (Option (Sum U V)) (Option (Sum U V)))

def full (flipBit : ∀ a, p (toggle i a) = !(p a))
    (D : Signed U R p q false) (E : Signed V R p q true) :
    Cover (Copies U V) R (fun _ => True) (fun _ => True) :=
  join (group i p q flipBit false D E) (group i p q flipBit true D E) (by
    intro a b _ _
    cases e : a i
    · exact .inl ⟨rfl,trivial⟩
    · exact .inr ⟨rfl,trivial⟩)

#print axioms preserved
#print axioms full
end ListRecovery
