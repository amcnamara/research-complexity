import Std

namespace GirthSides

variable {A : Type} {E P Q : A → A → Prop} {x y z a b : A}
variable {V : Nat} {S T : A → Prop}

-- P records which directed steps may be used on this particular route.
inductive Path (E P : A → A → Prop) : A → A → Prop where
  | atPoint (x : A) : Path E P x x
  | step {x y z : A} : E x y → P x y → Path E P y z → Path E P x z

def Small (V : Nat) (S : A → Prop) :=
  ∀ f : Fin V → A, (∀ i j, f i = f j → i = j) → (∀ i, S (f i)) → False

structure Side (E : A → A → Prop) (V : Nat) (S : A → Prop) : Prop where
  small : Small V S
  unique : ∀ u v w r, E u v → S u → ¬S v → E w r → S w → ¬S r → u = w ∧ v = r

def Live (E : A → A → Prop) (V : Nat) (x : A) :=
  ∀ S, Side E V S → ¬S x

theorem exits (p : Path E P x y) (hx : S x) (hy : ¬S y) :
    ∃ u v, E u v ∧ S u ∧ ¬S v ∧ P u v := by
  induction p with
  | atPoint => exact False.elim (hy hx)
  | @step x y z e tag _ ih =>
    by_cases next : S y
    · exact ih next hy
    · exact ⟨x, y, e, hx, next, tag⟩

-- Two edge-disjoint routes from an interior point to surviving endpoints.
-- A return to the same endpoint is allowed.
theorem split (p : Path E P x a) (q : Path E Q x b)
    (dis : ∀ u v, P u v → Q u v → False)
    (ha : Live E V a) (hb : Live E V b) : Live E V x := by
  intro S side hx
  obtain ⟨u, v, e, s, n, r⟩ := exits p hx (ha S side)
  obtain ⟨w, t, f, h, k, j⟩ := exits q hx (hb S side)
  obtain ⟨rfl, rfl⟩ := side.unique _ _ _ _ e s n f h k
  exact dis _ _ r j

-- From two arms it suffices to take the first V distinct sites of each.
theorem hub (l r : Fin V → A)
    (hl : ∀ i j, l i = l j → i = j) (hr : ∀ i j, r i = r j → i = j)
    (pl : ∀ i, Path E P x (l i)) (pr : ∀ i, Path E Q x (r i))
    (dis : ∀ u v, P u v → Q u v → False) : Live E V x := by
  intro S side hx
  apply side.small l hl
  intro i
  apply Classical.byContradiction
  intro out
  obtain ⟨u, v, e, s, n, tag⟩ := exits (pl i) hx out
  apply side.small r hr
  intro j
  apply Classical.byContradiction
  intro gone
  obtain ⟨w, t, f, h, k, other⟩ := exits (pr j) hx gone
  obtain ⟨rfl, rfl⟩ := side.unique _ _ _ _ e s n f h k
  exact dis _ _ tag other

structure Cap (E : A → A → Prop) (V : Nat) (S : A → Prop) (a : A) : Prop where
  side : Side E V S
  site : Live E V a
  access : ∀ x, S x → Path E (fun u _ => S u) x a
  only : ∀ u v, E u v → S u → ¬S v → v = a

theorem sharedCap (ca : Cap E V S a) (cb : Cap E V T b)
    (s : S x) (t : T x) : a = b := by
  obtain ⟨u, v, e, inside, out, fromS⟩ :=
    exits (ca.access x s) t (ca.site T cb.side)
  have eq := cb.only _ _ e inside out
  subst v
  exact (ca.only u b e fromS (cb.site S ca.side)).symm

-- Reduce any overlap to a shared live vertex, either a hub or a site.
def Member (E : A → A → Prop) (V : Nat) (core : A → Prop) (x : A) :=
  (Live E V x ∧ core x) ∨ ∃ S a, Cap E V S a ∧ S x ∧ core a

theorem shared {C D : A → Prop} (p : Member E V C x) (q : Member E V D x) :
    ∃ a, Live E V a ∧ C a ∧ D a := by
  rcases p with ⟨live, c⟩ | ⟨S, a, cap, s, c⟩ <;>
    rcases q with ⟨stay, d⟩ | ⟨T, b, other, t, d⟩
  · exact ⟨x, live, c, d⟩
  · exact False.elim (live T other.side t)
  · exact False.elim (stay S cap.side s)
  · obtain rfl := sharedCap cap other s t
    exact ⟨a, cap.site, c, d⟩

#print axioms split
#print axioms hub
#print axioms sharedCap
#print axioms shared
end GirthSides
