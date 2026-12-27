import Std

namespace PowerSlots

/- Fix a pattern of rank at least two. I indexes its placeholders, R the
   certified roots, X its vertices and S all possible coordinate slots.
   touch x i s includes the role guard on s. A slot of an uncertified
   root need not be in the image of slot. -/
variable {I R X S : Type}
variable (slot : I → R → S) (touch : X → I → S → Prop)

def Private := ∀ i r t, slot i r = slot i t → r = t

def Owned :=
  ∀ x i r, touch x i (slot i r) → ∀ s, touch x i s → s = slot i r

def Reads (x : X) (w : I → R) := ∀ i, touch x i (slot i (w i))

/-- Any other point of this role touching all the chosen slots is forbidden.
    In a vote these slots are nonempty and singletons in each role. -/
def Alone (x : X) :=
  ∀ y, (∀ i s, touch x i s → touch y i s) → y = x

theorem unambiguous (p : Private slot) (h : Owned slot touch)
    {x : X} {v w : I → R} (hv : Reads slot touch x v) (hw : Reads slot touch x w) :
    v = w := by
  funext i
  exact p i _ _ (h x i (w i) (hw i) _ (hv i))

theorem voter (h : Owned slot touch) {x y : X} {w : I → R}
    (only : Alone touch x) (hx : Reads slot touch x w) (hy : Reads slot touch y w) :
    y = x := by
  apply only
  intro i s edge
  rw [h x i (w i) (hx i) s edge]
  exact hy i

theorem blocksDuplicates (h : Owned slot touch) {x y : X} {w : I → R}
    (diff : x ≠ y) (hx : Reads slot touch x w) (hy : Reads slot touch y w) :
    ¬Alone touch x ∧ ¬Alone touch y :=
  ⟨fun a => diff (voter slot touch h a hx hy).symm,
   fun b => diff (voter slot touch h b hy hx)⟩

/-- A child shared by two parent edges must have identical retained
    coordinates on both. The copied tests need only run at certified roots.
    The new coordinate is omitted from I for this lemma. -/
theorem sharedChild {P : Type} (p : Private slot) (h : Owned slot touch)
    (edge : P → X → Prop) (old : P → I → R → Prop)
    (copy : ∀ z x, edge z x → ∀ i r, old z i r → touch x i (slot i r))
    {z z' : P} {x : X} (e : edge z x) (e' : edge z' x)
    {v w : I → R} (hv : ∀ i, old z i (v i)) (hw : ∀ i, old z' i (w i)) :
    v = w :=
  unambiguous slot touch p h (x := x)
    (fun i => copy _ _ e i _ (hv i)) (fun i => copy _ _ e' i _ (hw i))

/-- Suffix restriction makes the prefix a key even across patterns.
    Both types of letters can be included in A. -/
theorem suffixKey {A : Type} {d a : Nat} (f g : Fin d → A)
    (tail : ∀ i, a ≤ i.val → f i = g i)
    (prefixEq : ∀ i, i.val < a → f i = g i) : f = g := by
  funext i
  rcases Nat.lt_or_ge i.val a with lt|ge
  · exact prefixEq i lt
  · exact tail i ge

#print axioms unambiguous
#print axioms voter
#print axioms blocksDuplicates
#print axioms sharedChild
#print axioms suffixKey
end PowerSlots
