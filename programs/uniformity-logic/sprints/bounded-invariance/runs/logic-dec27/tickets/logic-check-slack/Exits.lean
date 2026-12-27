import Mathlib.Logic.Equiv.Fintype
import Mathlib.Data.Fintype.Prod

namespace PartialWalk

-- X consists of active bundles. Y counts distinct inactive destinations.
variable {X Y D : Type}

/-- Reciprocal signed links determine a partial bijection. Use a single
    permutation for both signs, even in the presence of missing links. -/
theorem complete [Finite X] (out back : X → X ⊕ Y)
    (link : ∀ x y, out x = .inl y ↔ back y = .inl x) :
    ∃ g : Equiv.Perm X, (∀ x y, out x = .inl y → g x = y) ∧
      (∀ y x, back y = .inl x → g.symm y = x) := by
  classical
  let P := fun x => ∃ y, out x = .inl y
  let Q := fun y => ∃ x, out x = .inl y
  let send : Subtype P → Subtype Q :=
    fun x => ⟨x.property.choose, x.val, x.property.choose_spec⟩
  have act (x : Subtype P) : out x.val = .inl (send x).val := x.property.choose_spec
  have bij : Function.Bijective send := by
    constructor
    · intro x z eq
      have a := (link _ _).mp (act x)
      have b := (link _ _).mp (act z)
      rw [eq] at a
      exact Subtype.ext (Sum.inl.inj (a.symm.trans b))
    · intro y
      obtain ⟨x,h⟩ := y.property
      let z : Subtype P := ⟨x,y.val,h⟩
      exact ⟨z,Subtype.ext (Sum.inl.inj ((act z).symm.trans h))⟩
  let e := Equiv.ofBijective send bij
  have keep (x y) (h : out x = .inl y) : e.extendSubtype x = y := by
    have hx : P x := ⟨y,h⟩
    rw [Equiv.extendSubtype_apply_of_mem e x hx]
    exact Sum.inl.inj ((act ⟨x,hx⟩).symm.trans h)
  exact ⟨e.extendSubtype, keep, fun y x b =>
    e.extendSubtype.symm_apply_eq.mpr (keep x y ((link x y).mpr b)).symm⟩

-- D includes both signs. An event records the completed prefix
-- permutation followed by the next letter of a fixed word.
variable (edge : D → X → X ⊕ Y) (g : D → Equiv.Perm X)

def agree : List D → X → Prop
  | [], _ => True
  | d::w, x => edge d x = .inl (g d x) ∧ agree w (g d x)

def events : List D → Equiv.Perm X → List (Equiv.Perm X × D)
  | [], _ => []
  | d::w, p => (p,d)::events w (p.trans (g d))

def allEvents (ww : List (List D)) :=
  ww.flatMap fun w => events g w (Equiv.refl X)

theorem eventCount (ww : List (List D)) :
    (allEvents g ww).length = (ww.map List.length).sum := by
  have one (w : List D) (p : Equiv.Perm X) : (events g w p).length = w.length := by
    induction w generalizing p with
    | nil => rfl
    | cons d w ih => simp only [events, List.length_cons, ih]
  unfold allEvents
  induction ww with
  | nil => rfl
  | cons w ww ih =>
    simp only [List.flatMap_cons, List.length_append, one, List.map_cons, List.sum_cons, ih]

theorem firstExit (keep : ∀ d x z, edge d x = .inl z → g d x = z)
    (w : List D) (p : Equiv.Perm X) (x : X) (wrong : ¬ agree edge g w (p x)) :
    ∃ ev ∈ events g w p, ∃ y, edge ev.2 (ev.1 x) = .inr y := by
  induction w generalizing p with
  | nil => exact (wrong trivial).elim
  | cons d w ih =>
    cases e : edge d (p x) with
    | inr y => exact ⟨(p,d),List.mem_cons_self, y,e⟩
    | inl z =>
      have eq := keep d (p x) z e
      have rest : ¬agree edge g w (p.trans (g d) x) := by
        intro h
        exact wrong ⟨by rw [eq, e], h⟩
      obtain ⟨ev,hit,y,exit⟩ := ih _ rest
      exact ⟨ev,List.mem_cons_of_mem _ hit,y,exit⟩

/-- An arbitrary number of different words may exit into one inactive
    bundle. The pair (occurrence, inactive destination) identifies the
    original active root, since that step and prefix are injective. -/
theorem charge [Fintype X] [Fintype Y] (ww : List (List D))
    (keep : ∀ d x z, edge d x = .inl z → g d x = z)
    (unique : ∀ d x z y, edge d x = .inr y → edge d z = .inr y → x = z)
    (bad : X → Prop) [Fintype {x // bad x}]
    (localRule : ∀ x, (∀ w ∈ ww, agree edge g w x) → ¬bad x) :
    Fintype.card {x // bad x} ≤ (ww.map List.length).sum * Fintype.card Y := by
  classical
  let jobs := allEvents g ww
  have witness (x : {x // bad x}) :
      ∃ t : Fin jobs.length × Y,
        edge (jobs.get t.1).2 ((jobs.get t.1).1 x.val) = .inr t.2 := by
    have fail : ¬∀ w ∈ ww, agree edge g w x.val :=
      fun h => localRule _ h x.property
    push_neg at fail
    obtain ⟨w,mem,err⟩ := fail
    obtain ⟨ev,hit,y,exit⟩ := firstExit edge g keep w (Equiv.refl X) x.val err
    have inList : ev ∈ jobs := List.mem_flatMap.mpr ⟨w,mem,hit⟩
    obtain ⟨i,eq⟩ := List.mem_iff_get.mp inList
    exact ⟨(i,y),by simpa only [eq] using exit⟩
  let code := fun x => (witness x).choose
  have inj : Function.Injective code := by
    intro x z eq
    have hx : edge (jobs.get (code x).1).2 ((jobs.get (code x).1).1 x.val)
        = .inr (code x).2 := (witness x).choose_spec
    rw [eq] at hx
    exact Subtype.ext ((jobs.get (code z).1).1.injective
      (unique _ _ _ _ hx (witness z).choose_spec))
  have card := Fintype.card_le_of_injective code inj
  rw [Fintype.card_prod, Fintype.card_fin] at card
  rw [← eventCount g ww]
  exact card

#print axioms complete
#print axioms eventCount
#print axioms firstExit
#print axioms charge
end PartialWalk
