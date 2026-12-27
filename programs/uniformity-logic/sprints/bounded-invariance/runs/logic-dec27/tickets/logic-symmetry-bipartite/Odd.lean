import Std

namespace BipartiteGuard

variable {V : Type} {E R : V → V → Prop} {x y z a b : V}

inductive Odd (E : V → V → Prop) : V → V → Prop where
  | edge {u v} : E u v → Odd E u v
  | more {u v w t} : Odd E u v → E v w → E w t → Odd E u t

def next (E R : V → V → Prop) (x y : V) :=
  E x y ∨ ∃ a b, R x a ∧ E a b ∧ E b y

theorem fixed : next E (Odd E) x y ↔ Odd E x y := by
  constructor
  · rintro (e | ⟨a, b, p, f, g⟩)
    · exact .edge e
    · exact .more p f g
  · intro p
    cases p with
    | edge e => exact Or.inl e
    | more q e f => exact Or.inr ⟨_, _, q, e, f⟩

theorem least (closed : ∀ a b, next E R a b → R a b) (p : Odd E x y) : R x y := by
  induction p with
  | edge e => exact closed _ _ (.inl e)
  | more _ e f ih => exact closed _ _ (.inr ⟨_, _, ih, e, f⟩)

theorem diff (c : V → Bool) (color : ∀ x y, E x y → c x ≠ c y)
    (p : Odd E x y) : c x ≠ c y := by
  induction p with
  | edge e => exact color _ _ e
  | @more v w t _ e f ih =>
    have same : c v = c t := by
      have one := color _ _ e
      have two := color _ _ f
      cases hv : c v <;> cases hw : c w <;> cases ht : c t <;>
        simp_all
    rw [← same]
    exact ih

def into (E : V → V → Prop) (x r : V) :=
  r = x ∨ Odd E r x ∨ ∃ y, Odd E r y ∧ E y x

theorem extend (xy : E x y) (h : into E x a) : into E y a := by
  rcases h with h | p | ⟨b, p, e⟩
  · subst a
    exact .inr (.inl (.edge xy))
  · exact .inr (.inr ⟨x, p, xy⟩)
  · exact .inr (.inl (.more p e xy))

noncomputable def root (E : V → V → Prop) (x : V) :=
  Classical.choose (show ∃ r, into E x r from ⟨x, Or.inl rfl⟩)

theorem reaches (E : V → V → Prop) (x : V) : into E x (root E x) :=
  Classical.choose_spec (show ∃ r, into E x r from ⟨x, Or.inl rfl⟩)

theorem chooseEq {p q : V → Prop} {hp : ∃ t, p t} {hq : ∃ t, q t} (h : p = q) :
    Classical.choose hp = Classical.choose hq := by
  cases h
  rfl

variable (sym : ∀ x y, E x y → E y x)
include sym

theorem same (xy : E x y) : root E x = root E y := by
  have eq : into E x = into E y :=
    funext fun r => propext ⟨extend xy, extend (sym _ _ xy)⟩
  unfold root
  exact chooseEq eq

theorem join (q : Odd E a y) (p : Odd E b x) (e : E x y) : Odd E b a := by
  induction q generalizing b x with
  | edge f => exact .more p e (sym _ _ f)
  | more _ f g ih => exact ih (.more p e (sym _ _ g)) (sym _ _ f)

theorem criterion : (∃ c : V → Bool, ∀ x y, E x y → c x ≠ c y) ↔
    (∀ a, ¬Odd E a a) := by
  classical
  constructor
  · rintro ⟨c, proper⟩ a p
    exact diff c proper p rfl
  · intro noOdd
    refine ⟨fun x => decide (Odd E (root E x) x), ?_⟩
    intro x y e
    have rootEq := same sym e
    simp only [← rootEq]
    by_cases hx : Odd E (root E x) x
    · have hy : ¬Odd E (root E x) y := fun h => noOdd _ (join sym h hx e)
      simp [hx, hy]
    · have hy : Odd E (root E x) y := by
        rcases reaches E x with r | p | ⟨z, p, f⟩
        · rw [r]
          exact .edge e
        · exact False.elim (hx p)
        · exact .more p f e
      simp [hx, hy]

#print axioms fixed
#print axioms least
#print axioms criterion
end BipartiteGuard
