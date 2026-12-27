import Std

/- A star has one coordinate for each assignment to the incident edges.
   No ordering of edges, bound on graph size or computability is assumed here.
   The binary gate count for a finite graph is separate. -/
namespace ReversePorts

variable {V E : Type} (touch : V → E → Prop)

abbrev Tuple (v : V) := {e // touch v e} → Bool
abbrev Word := ∀ v : V, Tuple touch v → Prop

def raw (a : E → Bool) : Word touch :=
  fun _ t => t = fun e => a e.val

def le (x y : Word touch) := ∀ v t, x v t → y v t

def collision (x : Word touch) :=
  ∃ v t u, x v t ∧ x v u ∧ t ≠ u

/-- Per edge, some one bit occurs in a present tuple at every incident star. -/
def agree (x : Word touch) :=
  ∀ e, ∃ b, ∀ v (hv : touch v e), ∃ t, x v t ∧ t ⟨e, hv⟩ = b

def producer (bad : Word touch → Prop) (x : Word touch) :=
  collision touch x ∨ (agree touch x ∧ bad x)

theorem increasing (bad : Word touch → Prop)
    (inc : ∀ x y, le touch x y → bad x → bad y)
    (x y : Word touch) (sub : le touch x y) :
    producer touch bad x → producer touch bad y := by
  rintro (⟨v,t,u,ht,hu,ne⟩ | ⟨ag,bx⟩)
  · exact Or.inl ⟨v,t,u,sub v t ht,sub v u hu,ne⟩
  · refine Or.inr ⟨?_,inc x y sub bx⟩
    intro e
    obtain ⟨b,hb⟩ := ag e
    refine ⟨b, fun v hv => ?_⟩
    obtain ⟨t,ht,eq⟩ := hb v hv
    exact ⟨t,sub v t ht,eq⟩

theorem rigid (live : ∀ v, ∃ e, touch v e)
    (x : Word touch) (nc : ¬collision touch x) (ag : agree touch x) :
    ∃ a, x = raw touch a := by
  let a := fun e => Classical.choose (ag e)
  have ha := fun e => Classical.choose_spec (ag e)
  refine ⟨a, ?_⟩
  funext v t
  apply propext
  have pos : ∀ u, x v u → raw touch a v u := by
    intro u hu
    funext e
    obtain ⟨w,hw,eq⟩ := ha e.val v e.property
    have same : u = w := by
      apply Classical.byContradiction
      intro ne
      exact nc ⟨v,u,w,hu,hw,ne⟩
    subst w
    exact eq
  refine ⟨pos t, ?_⟩
  intro rawt
  obtain ⟨e,he⟩ := live v
  obtain ⟨u,hu,_⟩ := ha e v he
  have eq := (pos u hu).trans rawt.symm
  exact eq ▸ hu

theorem onRaw (a : E → Bool) (bad : Word touch → Prop) :
    producer touch bad (raw touch a) ↔ bad (raw touch a) := by
  constructor
  · rintro (⟨v,t,u,ht,hu,ne⟩ | ⟨_,hb⟩)
    · exact False.elim (ne (ht.trans hu.symm))
    · exact hb
  · intro hb
    refine Or.inr ⟨?_,hb⟩
    intro e
    exact ⟨a e, fun _ _ => ⟨_,rfl,rfl⟩⟩

theorem offRaw (live : ∀ v, ∃ e, touch v e) (x : Word touch)
    (off : ¬∃ a, x = raw touch a) (bad : Word touch → Prop) :
    producer touch bad x ↔ collision touch x := by
  refine ⟨?_, Or.inl⟩
  rintro (cx | ⟨ag,_⟩)
  · exact cx
  · apply Classical.byContradiction
    intro nc
    exact off (rigid touch live x nc ag)

theorem reverseRow (x : Word touch) (a : E → Bool)
    (above : le touch (raw touch a) x) (bad : Word touch → Prop) :
    ¬producer touch bad x ↔ x = raw touch a ∧ ¬bad (raw touch a) := by
  have agreeRow : agree touch x := by
    intro e
    exact ⟨a e, fun v _ => ⟨_,above v _ rfl,rfl⟩⟩
  constructor
  · intro no
    have eq : x = raw touch a := by
      funext v t
      apply propext
      refine ⟨?_,above v t⟩
      intro present
      apply Classical.byContradiction
      intro ne
      exact no (Or.inl ⟨v,t,_,present,above v _ rfl,ne⟩)
    exact ⟨eq, fun hb => no (Or.inr ⟨agreeRow, eq.symm ▸ hb⟩)⟩
  · rintro ⟨eq,hb⟩
    rw [eq]
    exact fun h => hb ((onRaw touch a bad).mp h)

#print axioms increasing
#print axioms rigid
#print axioms onRaw
#print axioms offRaw
#print axioms reverseRow

end ReversePorts
