import Std

/- One marked port is a predicate saying that the input forces its gate.
   Read a marked AND in negative polarity. The supports stop at earlier
   marks, with arbitrary logic or sharing between them. -/
namespace ReadRectangle

variable {S P I A : Type}
abbrev Word (S : Type) := S → Bool
abbrev Ports (S P : Type) := Nat → P → Word S → Prop
abbrev Support (S P : Type) := Nat → P → S → Prop

def fires (f : Ports S P) (g : Nat) (x : Word S) := ∃ p, f g p x

def Local (f : Ports S P) (U : Support S P) : Prop :=
  ∀ g p x y, (∀ s, U g p s → x s = y s) →
    (∀ j, j < g → (fires f j x ↔ fires f j y)) → (f g p x ↔ f g p y)

def Common (f : Ports S P) (x y : Word S) : Prop :=
  ∀ g, (∃ p, f g p x ∧ f g p y) ∨ (¬fires f g x ∧ ¬fires f g y)

/- live depends on the other groups, but is fixed in this fiber.
   No port has both a live inside pin and a live outside pin off the cut. -/
def Cut (U : Support S P) (live sep inside : S → Prop) : Prop :=
  ∀ g p s t, U g p s → U g p t → live s → live t → ¬sep s → ¬sep t →
    inside s → inside t

noncomputable def mix (inside : S → Prop) (x y : Word S) : Word S := by
  classical
  exact fun s => if inside s then x s else y s

variable {f : Ports S P} {U : Support S P} {live sep inside : S → Prop}
variable {x y : Word S}

theorem one_port (cut : Cut U live sep inside)
    (outside : ∀ s, ¬live s → x s = y s)
    (equal : ∀ s, sep s → x s = y s) (g : Nat) (p : P) :
    (∀ s, U g p s → mix inside x y s = x s) ∨
    (∀ s, U g p s → mix inside x y s = y s) := by
  classical
  have active (s : S) (h : x s ≠ y s) : live s ∧ ¬sep s :=
    ⟨Classical.byContradiction fun hn => h (outside s hn), fun hs => h (equal s hs)⟩
  by_cases h : ∃ s, U g p s ∧ inside s ∧ x s ≠ y s
  · obtain ⟨s, us, hs, e⟩ := h
    left
    intro t ut
    by_cases ht : x t = y t
    · simp [mix, ht]
    have it := cut g p s t us ut (active s e).1 (active t ht).1
      (active s e).2 (active t ht).2 hs
    simp [mix, it]
  · right
    intro t ut
    by_cases it : inside t
    · have et : x t = y t := Classical.byContradiction fun e => h ⟨t, ut, it, e⟩
      simp [mix, et]
    simp [mix, it]

theorem same_gate (l : Local f U) (r : Common f x y)
    (cut : Cut U live sep inside) (outside : ∀ s, ¬live s → x s = y s)
    (equal : ∀ s, sep s → x s = y s) (g : Nat) :
    (fires f g (mix inside x y) ↔ fires f g x) ∧
    (fires f g (mix inside x y) ↔ fires f g y) := by
  induction g using Nat.strongRecOn with
  | ind g ih =>
    have port (p : P) :
        (f g p (mix inside x y) ↔ f g p x) ∨ (f g p (mix inside x y) ↔ f g p y) := by
      rcases one_port cut outside equal g p with hx | hy
      · exact .inl (l g p _ _ hx fun j hj => (ih j hj).1)
      · exact .inr (l g p _ _ hy fun j hj => (ih j hj).2)
    rcases r g with ⟨p, hx, hy⟩ | ⟨hx, hy⟩
    · have yes : fires f g (mix inside x y) :=
        ⟨p, (port p).elim (fun h => h.mpr hx) (fun h => h.mpr hy)⟩
      exact ⟨iff_of_true yes ⟨p, hx⟩, iff_of_true yes ⟨p, hy⟩⟩
    · have no : ¬fires f g (mix inside x y) := by
        rintro ⟨p, hp⟩
        exact (port p).elim (fun h => hx ⟨p, h.mp hp⟩) (fun h => hy ⟨p, h.mp hp⟩)
      exact ⟨iff_of_false no hx, iff_of_false no hy⟩

/- Take the request and reported answer from x and the whole table from y.
   Soundness is required even for histories and requests outside the sample. -/
theorem all_tables {last : Nat} (key : (I → Bool) → A)
    (pin : I → S) (answer : S) (table : A → S)
    (l : Local f U) (r : Common f x y)
    (cut : Cut U live sep inside) (outside : ∀ s, ¬live s → x s = y s)
    (equal : ∀ s, sep s → x s = y s)
    (hin : ∀ i, inside (pin i)) (ha : inside answer)
    (ht : ∀ a, ¬inside (table a)) (ok : fires f last x)
    (sound : ∀ w, fires f last w → w answer = w (table (key (w ∘ pin)))) :
    x answer = y (table (key (x ∘ pin))) := by
  have acc := (same_gate l r cut outside equal last).1.mpr ok
  have pins : mix inside x y ∘ pin = x ∘ pin := by
    funext i
    simp [mix, hin]
  have h := sound _ acc
  rw [pins] at h
  simpa [mix, ha, ht] using h

/- On a product of groups the possible variation of one field along a
   single coordinate is independent of that coordinate's current value. -/
def liveAt {G D : Type} (v : (G → D) → Bool) (i : G) (z : G → D) : Prop :=
  ∃ z', (∀ j, j ≠ i → z' j = z j) ∧ v z' ≠ v z

theorem same_fiber {G D : Type} {v : (G → D) → Bool} {i : G} {z z' : G → D}
    (h : ∀ j, j ≠ i → z j = z' j) (e : liveAt v i z) : liveAt v i z' := by
  by_cases he : v z = v z'
  · obtain ⟨w, hw, hn⟩ := e
    exact ⟨w, fun j hj => (hw j hj).trans (h j hj), fun c => hn (c.trans he.symm)⟩
  · exact ⟨z, h, he⟩

#print axioms one_port
#print axioms same_gate
#print axioms all_tables
#print axioms same_fiber
end ReadRectangle
