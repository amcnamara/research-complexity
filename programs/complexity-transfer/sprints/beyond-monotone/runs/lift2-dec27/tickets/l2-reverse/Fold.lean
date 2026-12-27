import Std

/- Both parties' raw tests use the same formula. Alice publishes her tests,
   Bob publishes their complements. E indexes raw edges, I indexes copy links.
   The proof does not need the cycles to have any particular length. -/
namespace ReverseFold

variable {E I : Type}

structure System (E I : Type) where
  edge : I → E
  next : I → I
  same : ∀ i, edge (next i) = edge i

structure Private (I : Type) where
  copy : I → Prop
  sw : I → Prop

abbrev Port (I : Type) := I × Bool
abbrev Word (I : Type) := Port I → Prop

/-- The Bool in the port names the party without the zero test. -/
def test (s : System E I) (side : Bool) (x : Private I) : Word I :=
  fun p => x.copy p.1 ∧ x.sw p.1 ∧ (p.2 = side ∨ ¬x.copy (s.next p.1))

def meet (s : System E I) (x : Private I) (e : E) : Prop :=
  ∀ i, s.edge i = e → x.copy i ∧ x.sw i

def clean (s : System E I) (side : Bool) (a : E → Prop) : Word I :=
  fun p => a (s.edge p.1) ∧ p.2 = side

def dup (s : System E I) (a : E → Prop) : Private I :=
  ⟨fun i => a (s.edge i), fun _ => True⟩

def Below (x y : Word I) := ∀ p, x p → y p
def Down (D : Word I → Prop) := ∀ x y, Below x y → D y → D x
def Inc (h : Word I → Prop) := ∀ x y, Below x y → h x → h y

theorem folded (s : System E I) (side : Bool) (x : Private I) :
    Below (clean s side (meet s x)) (test s side x) := by
  intro p h
  obtain ⟨hm, he⟩ := h
  exact ⟨(hm p.1 rfl).1, (hm p.1 rfl).2, Or.inl he⟩

theorem duplicated (s : System E I) (side : Bool) (a : E → Prop) :
    test s side (dup s a) = clean s side a := by
  funext p
  apply propext
  change (a (s.edge p.1) ∧ True ∧ (p.2 = side ∨ ¬a (s.edge (s.next p.1)))) ↔ _
  rw [s.same]
  exact ⟨fun h => ⟨h.1, h.2.2.resolve_right fun hn => hn h.1⟩,
         fun h => ⟨h.1, trivial, Or.inl h.2⟩⟩

theorem transport (s : System E I) (side : Bool) (D : Word I → Prop)
    (hd : Down D) (x : Private I) (a : E → Prop) :
    (D (test s side x) → D (clean s side (meet s x))) ∧
    (D (clean s side a) → D (test s side (dup s a))) := by
  exact ⟨hd _ _ (folded s side x), fun h => by rw [duplicated]; exact h⟩

def compl (w : Word I) : Word I := fun p => ¬ w p

/-- At the word of all Alice-unassigned ports, the producer chooses
    which of the two clean side constraints is vacuous. -/
theorem pivot (s : System E I) (h : Word I → Prop) (mono : Inc h) :
    (∀ a, ¬ h (clean s true a)) ∨ (∀ b, h (compl (clean s false b))) := by
  let w : Word I := fun p => p.2 = true
  by_cases hw : h w
  · right
    intro b
    apply mono w _ _ hw
    intro p hp hm
    have ht : p.2 = true := hp
    exact Bool.noConfusion (ht.symm.trans hm.2)
  · exact Or.inl fun a ha => hw (mono _ w (fun _ hp => hp.2) ha)

/-- In a list, only the party without the zero test must turn off
    the raw edge on the clean inputs. -/
theorem listConstraint (s : System E I) (side : Bool)
    (L : Port I → Prop) (a : E → Prop) :
    (∀ p, L p → ¬clean s side a p) ↔
    (∀ p, L p → p.2 = side → ¬a (s.edge p.1)) :=
  ⟨fun f p hl hs ha => f p hl ⟨ha, hs⟩, fun f p hl hc => f p hl hc.2 hc.1⟩

/-- Once all four switches pass, start at a one and go clockwise.
    A descent must occur before returning to the start. -/
theorem clockwise (w x y z : Prop) (one : w) (zero : ¬ (w ∧ x ∧ y ∧ z)) :
    (w ∧ ¬x) ∨ (x ∧ ¬y) ∨ (y ∧ ¬z) := by
  by_cases hx : x
  · by_cases hy : y
    · exact Or.inr (Or.inr ⟨hy, fun hz => zero ⟨one, hx, hy, hz⟩⟩)
    · exact Or.inr (Or.inl ⟨hx, hy⟩)
  · exact Or.inl ⟨one, hx⟩

theorem price (s l : Nat) (big : 3 ≤ s) (sinks : 2*l ≤ s+1) :
    s-l + (3 * (4 * (2+2*43-16) + 4 * 12) + 334) * l ≤ 922*s := by
  omega

theorem isolated : 3 * (4 * (2+2*43-16) + 12) + 22 = 922 := by decide

#print axioms folded
#print axioms duplicated
#print axioms transport
#print axioms pivot
#print axioms listConstraint
#print axioms clockwise
#print axioms price
#print axioms isolated

end ReverseFold
