import Std

/-! Agreement for a bipartition and for the signed edge criterion.
    A bit is a proposition. Only the semantics are formalized. -/
namespace PairSignals

variable {I : Type}
abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
abbrev Vec (I : Type) := I → Bit I
abbrev Graph (I : Type) := I → I → Prop
def sub (x y : Word I) := ∀ k, x k → y k
def mono (a : Bit I) := ∀ ⦃x y⦄, sub x y → a x → a y
def up (x : Word I) (i : I) : Word I := fun k => x k ∨ k = i
def down (x : Word I) (i : I) : Word I := fun k => x k ∧ k ≠ i
def add (x : Word I) (i j : I) : Word I := fun k => x k ∨ k = i ∨ k = j
def cut (x : Word I) (i j : I) : Word I := fun k => x k ∧ k ≠ i ∧ k ≠ j

structure Source (I : Type) where
  a : Bit I
  d : Bit I
  g : Bit I
  ma : mono a
  md : mono d
  mg : mono g
  mf : mono (fun x => a x ∨ (d x ∧ ¬g x))

variable (s : Source I)
def pivot (x : Word I) := ¬s.a x ∧ s.d x
open Classical in
def image (t : Vec I) (x : Word I) (i j : I) : Word I :=
  fun k => if k = i ∨ k = j then ¬t k x else x k
def works (t : Vec I) (i j : I) :=
  ∀ x, pivot s x → (s.g (image t x i j) ↔ s.g x)

theorem comparable {x y : Word I} (px : pivot s x) (py : pivot s y) (xy : sub x y) :
    s.g x ↔ s.g y :=
  ⟨s.mg xy, fun gy => Classical.byContradiction fun off =>
    (s.mf xy (.inr ⟨px.2, off⟩)).elim py.1 (fun z => z.2 gy)⟩

theorem between {x y : Word I} (px : pivot s x)
    (lower : s.d (fun k => x k ∧ y k)) (upper : ¬s.a (fun k => x k ∨ y k)) :
    s.g y ↔ s.g x := by
  have lo : pivot s (fun k => x k ∧ y k) :=
    ⟨fun h => px.1 (s.ma (fun _ t => t.1) h), lower⟩
  have hi : pivot s (fun k => x k ∨ y k) :=
    ⟨upper, s.md (fun _ t => .inl t) px.2⟩
  exact ⟨fun h => (comparable s px hi (fun _ t => .inl t)).mpr
      (s.mg (fun _ t => .inr t) h),
    fun h => s.mg (fun _ t => t.2) ((comparable s lo px (fun _ t => t.1)).mpr h)⟩

-- Each color is chosen once, before any evaluation.
def colors (c : Word I) : Vec I :=
  fun i x => (c i ∧ s.a (up x i)) ∨ (¬c i ∧ s.d (down x i))

theorem colorsMono (c : Word I) (i : I) : mono (colors s c i) := by
  intro x y xy h
  rcases h with h | h
  · exact .inl ⟨h.1, s.ma (fun _ t => t.imp (xy _) id) h.2⟩
  · exact .inr ⟨h.1, s.md (fun _ t => ⟨xy _ t.1, t.2⟩) h.2⟩

theorem bipartite (c : Word I) (i j : I) (ci : c i) (cj : ¬c j) :
    works s (colors s c) i j := by
  classical
  intro x px
  apply between s px
  · by_cases dx : s.d (down x j)
    · apply s.md _ dx
      intro k hk
      refine ⟨hk.1, ?_⟩
      simp only [image]
      split
      · next h =>
          have ki := h.resolve_right hk.2
          subst k
          rintro (⟨_, a⟩ | ⟨b, _⟩)
          · exact px.1 (s.ma (fun _ t => t.elim id (fun e => e.symm ▸ hk.1)) a)
          · exact b ci
      · exact hk.1
    · apply s.md _ px.2
      intro k hk
      refine ⟨hk, ?_⟩
      simp only [image]
      split
      · next h =>
          rcases h with h | h <;> subst k
          · rintro (⟨_, a⟩ | ⟨b, _⟩)
            · exact px.1 (s.ma (fun _ t => t.elim id (fun e => e.symm ▸ hk)) a)
            · exact b ci
          · exact fun h => h.elim (fun a => cj a.1) (fun b => dx b.2)
      · exact hk
  · intro hit
    have atJ : ¬colors s c j x → x j := by
      intro no
      exact Classical.byContradiction fun off =>
        no (.inr ⟨cj, s.md (fun _ t => ⟨t, fun e => off (e ▸ t)⟩) px.2⟩)
    have au : s.a (up x i) := by
      refine s.ma ?_ hit
      intro k hk
      rcases hk with h | h
      · exact .inl h
      · simp only [image] at h
        split at h
        · next pair =>
            rcases pair with e | e
            · exact .inr e
            · subst k; exact .inl (atJ h)
        · exact .inl h
    apply px.1
    refine s.ma ?_ hit
    intro k hk
    rcases hk with h | h
    · exact h
    · simp only [image] at h
      split at h
      · next pair =>
          rcases pair with e | e <;> subst k
          · exact (h (.inl ⟨ci, au⟩)).elim
          · exact atJ h
      · exact h

#print axioms colorsMono
#print axioms bipartite

-- Fix an edge {i,j} and a sign. w i k l says that i receives
-- the request labeled by {k,l}, including singleton labels when k = l.
def covers (w : I → I → I → Prop) (s : Word I) (i : I) :=
  ∀ k, s k → ∃ l, s l ∧ w i k l

theorem smallLabels (w : I → I → I → Prop) (s : Word I) (i j : I)
    (assigned : ∀ k l, s k → s l → w i k l ∨ w j l k) :
    covers w s i ∨ covers w s j := by
  classical
  by_cases first : covers w s i
  · exact .inl first
  · right
    intro l sl
    apply Classical.byContradiction
    intro fail
    apply first
    intro k sk
    exact ⟨l, sl, (assigned k l sk sl).resolve_right (fun h => fail ⟨k, sk, h⟩)⟩

#print axioms smallLabels

end PairSignals
