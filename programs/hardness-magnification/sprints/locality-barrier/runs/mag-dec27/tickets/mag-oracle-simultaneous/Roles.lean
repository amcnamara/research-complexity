import Std

namespace RoleTest

/- Tables describe toggles relative to the same fixed background.
   A group may return a tuple, including at the two endpoints. -/
variable {A I G O : Type}

structure Test (A G O : Type) where
  read : G → A → Prop
  out : G → (A → Prop) → O
  localEq : ∀ g x y, (∀ a, read g a → (x a ↔ y a)) → out g x = out g y

def edge (site : I → A) (side : I → Bool) (b : Bool) (a : A) :=
  ∃ i, site i = a ∧ side i = b

def board (site : I → A) (side : I → Bool) (pins : A → Prop) (b : Bool) (a : A) :=
  pins a ∨ edge site side b a

variable (H : Test A G O) (site : I → A) (side : I → Bool) (pins : A → Prop)

theorem separate (i : I) (fresh : ¬ pins (site i))
    (inj : ∀ j, site j = site i → j = i) :
    board site side pins false ≠ board site side pins true := by
  have val (b : Bool) : board site side pins b (site i) ↔ side i = b := by
    constructor
    · rintro (h | ⟨j, e, hj⟩)
      · exact (fresh h).elim
      · rwa [← inj j e]
    · exact fun h => Or.inr ⟨i,rfl,h⟩
  intro eq
  have e := val false
  rw [eq, val true] at e
  cases h : side i <;> simp [h] at e

/-- Two adjacent occurrences use the singleton comparison at this group.
    No pins can be imposed by other witnesses here. -/
theorem adjacent (g : G) (a : Bool → A)
    (off : ∀ z, H.read g z → ¬ pins z)
    (inc : ∀ b z, H.read g z → (edge site side b z ↔ a b = z))
    (label : H.out g (fun z => a false = z) = H.out g (fun z => a true = z)) :
    H.out g (board site side pins false) = H.out g (board site side pins true) := by
  have h (b : Bool) : H.out g (board site side pins b) = H.out g (fun z => a b = z) := by
    apply H.localEq
    intro z hz
    simp [board, off z hz, inc b z hz]
  rw [h false, h true, label]

/-- The singly used red group sees its own witness and a single edge.
    Its Boolean side is unconstrained. -/
theorem once (g : G) (i : I) (w : A → Prop)
    (own : ∀ z, H.read g z → (pins z ↔ w z))
    (unique : ∀ j, H.read g (site j) → j = i)
    (erased : H.out g w = H.out g (fun z => w z ∨ site i = z)) :
    H.out g (board site side pins false) = H.out g (board site side pins true) := by
  have h (b : Bool) : H.out g (board site side pins b) = H.out g w := by
    by_cases act : side i = b
    · rw [erased]
      apply H.localEq
      intro z hz
      rw [board, own z hz]
      apply or_congr Iff.rfl
      constructor
      · rintro ⟨j, e, _⟩
        have u := unique j (e.symm ▸ hz)
        exact u ▸ e
      · exact fun e => ⟨i, e, act⟩
    · apply H.localEq
      intro z hz
      rw [board, own z hz]
      constructor
      · rintro (h | ⟨j, e, ej⟩)
        · exact h
        · have u := unique j (e.symm ▸ hz)
          exact (act (u ▸ ej)).elim
      · exact Or.inl
  rw [h false, h true]

/-- A local cube at one group is valid for all possible aggregate values. -/
theorem sumColor {J U : Type} (h : J → U → O) (w z : J) (u v : U)
    (same : (fun a => h w a) = (fun a => h z a)) (zeroSum : u = v) :
    h w u = h z v := by
  subst v
  exact congrFun same u

#print axioms separate
#print axioms adjacent
#print axioms once
#print axioms sumColor
end RoleTest

namespace ToggleSum

/- A group receives a fixed update from each disjoint toggle.
    Updates commute. A maximal zero-sum sublist leaves a remainder
    with no nonempty zero-sum sublist. -/
variable {A G : Type}
def applyAll (step : A → G → G) (s : List A) (x : G) : G :=
  s.foldr step x

theorem append (step : A → G → G) (s t : List A) (x : G) :
    applyAll step (s ++ t) x = applyAll step s (applyAll step t x) := by
  simp [applyAll]

theorem reorder (step : A → G → G)
    (comm : ∀ a b x, step a (step b x) = step b (step a x))
    {s t : List A} (p : s.Perm t) (x : G) :
    applyAll step s x = applyAll step t x := by
  induction p with
  | nil => rfl
  | cons a _ h => exact congrArg (step a) h
  | swap a b xs => exact comm b a (applyAll step xs x)
  | trans _ _ h k => exact h.trans k

theorem remainder (step : A → G → G)
    (x : G) (b : Nat)
    (zero : ∀ s : List A, b ≤ s.length →
      ∃ t u : List A, s.Perm (t ++ u) ∧ 0 < t.length ∧ applyAll step t x = x)
    (used r : List A)
    (fixed : applyAll step used x = x)
    (maximal : ∀ v w, (used ++ r).Perm (v ++ w) → applyAll step v x = x →
      v.length ≤ used.length) : r.length < b := by
  apply Nat.lt_of_not_ge
  intro hr
  obtain ⟨t,u,hp,len,ret⟩ := zero r hr
  have e : applyAll step (used ++ t) x = x := by
    rw [append, ret, fixed]
  have p : (used ++ r).Perm ((used ++ t) ++ u) := by
    rw [List.append_assoc]
    exact hp.append_left _
  have q := maximal (used ++ t) u p e
  simp at q
  omega

#print axioms reorder
#print axioms remainder
end ToggleSum
