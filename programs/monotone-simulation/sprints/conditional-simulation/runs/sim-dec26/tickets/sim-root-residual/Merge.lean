import Std

namespace PhysicalProjection

/- Each slot has an occupied flag and both rails of every data bit.
   "packet" means exactly the literals of a single word, flag included.
   A negative list need only dominate the computed signals from above. -/
variable {S A W R : Type}
variable (packet : W → R → Prop) (label : S → W → A)
variable (family : S → W → Prop) (gate : S → A → R → Prop)

def known (s : S) : Prop :=
  ∀ a r, gate s a r → ∃ w, family s w ∧ label s w = a ∧ packet w r

theorem single (s : S) (a : A)
    (ok : known packet label family gate s)
    (injective : ∀ w v, family s w → family s v → label s w = label s v → w = v)
    (occupied : ∃ r, gate s a r) :
    ∃ w, family s w ∧ label s w = a ∧ ∀ r, gate s a r → packet w r := by
  obtain ⟨r,hr⟩ := occupied
  obtain ⟨w, hw, ha, _⟩ := ok a r hr
  refine ⟨w,hw,ha,?_⟩
  intro t ht
  obtain ⟨v,hv,va,hp⟩ := ok a t ht
  rw [injective w v hw hv (ha.trans va.symm)]
  exact hp

/- Any one good split bounds the conjunction from above.  On a positive
   every split supplies the same packet. -/
theorem upper {D : Type} (s : S) (choice : D → A → R → Prop)
    (allGate : ∀ a r, gate s a r → ∀ d, choice d a r)
    (d : D) (exactChoice : ∀ a r, choice d a r →
      ∃ w, family s w ∧ label s w = a ∧ packet w r) :
    known packet label family gate s := by
  exact fun a r p => exactChoice a r (allGate a r p d)

theorem lower {D : Type} (s : S) (w : W) (choice : D → A → R → Prop)
    (allGate : ∀ a r, (∀ d, choice d a r) → gate s a r)
    (every : ∀ d r, packet w r → choice d (label s w) r) :
    ∀ r, packet w r → gate s (label s w) r := by
  exact fun r hr => allGate _ _ (fun d => every d r hr)

/- A certificate may use any of the available bounded-arity decompositions.
   It is a mathematical witness at one negative input. -/
variable {D : Type} (leaf : S → Prop) (split : S → D → Prop)
variable (child : S → D → S → Prop) (affordable : S → Prop)

inductive Built : S → Prop where
  | atom (s) : leaf s → affordable s → Built s
  | join (s d) : affordable s → split s d →
      (∀ c, child s d c → Built c) → Built s

theorem inductionBound
    (base : ∀ s, leaf s → affordable s → known packet label family gate s)
    (combine : ∀ s d, affordable s → split s d →
      (∀ c, child s d c → known packet label family gate c) →
      known packet label family gate s)
    (s : S) (tree : Built leaf split child affordable s) :
    known packet label family gate s := by
  induction tree with
  | atom i hi he => exact base i hi he
  | join i d h hd _ ih => exact combine i d h hd ih

theorem noOutput (root : S) (empty : ∀ w, ¬ family root w)
    (h : known packet label family gate root) :
    ∀ a r, ¬ gate root a r := by
  intro a r hr
  obtain ⟨w,hw,_,_⟩ := h a r hr
  exact empty w hw

/- A colouring into sets all of whose subsets are affordable would build
   the root.  The heredity assumption is only on subsets of a colour. -/
theorem obstruction (root : S) (d : D) (partition : split root d)
    (zero : affordable root) (fails : ¬ Built leaf split child affordable root)
    (sub : S → S → Prop)
    (down : ∀ c, child root d c → (∀ t, sub t c → affordable t) →
      Built leaf split child affordable c) :
    ∃ c t, child root d c ∧ sub t c ∧ ¬ affordable t := by
  apply Classical.byContradiction
  intro no
  apply fails
  refine .join root d zero partition ?_
  intro c hc
  apply down c hc
  intro t ht
  exact Classical.byContradiction fun bad => no ⟨c,t,hc,ht,bad⟩

#print axioms single
#print axioms upper
#print axioms lower
#print axioms inductionBound
#print axioms noOutput
#print axioms obstruction
end PhysicalProjection
