import Std

/-!
Connected permutation actions as tables. The argument uses only the displayed
hypotheses, so it also works without group laws. Lists represent finite samples
of orbit representatives. The new list need only cover the indicated actions.
-/
namespace ConnectedPeriod

abbrev Table (G X : Type) := G → X → X

variable {G H X : Type}

def Transitive (a : Table G X) : Prop := ∀ i j, ∃ g, a g i = j

def Inter (a b : Table G X) (f : X → X) : Prop :=
  ∀ g i, f (a g i) = b g (f i)

def Iso (a b : Table G X) : Prop :=
  ∃ f r : X → X, (∀ i, r (f i) = i) ∧ (∀ j, f (r j) = j) ∧ Inter a b f ∧ Inter b a r

theorem shared {a b c : Table G X} (ac : Iso a c) (bc : Iso b c) : Iso a b := by
  obtain ⟨f, r, rf, fr, hf, hr⟩ := ac
  obtain ⟨p, s, sp, ps, hp, hs⟩ := bc
  refine ⟨fun i => s (f i), fun i => r (p i), ?_, ?_, ?_, ?_⟩
  · intro i
    simp only [ps, rf]
  · intro i
    simp only [fr, sp]
  · intro g i
    change s (f (a g i)) = b g (s (f i))
    rw [hf, hs]
  · intro g i
    change r (p (b g i)) = a g (r (p i))
    rw [hp, hr]

theorem pack (xs ys : List (Table G X))
    (sep : xs.Pairwise (fun a b => ¬ Iso a b))
    (cov : ∀ a ∈ xs, ∃ b ∈ ys, Iso a b) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons a xs ih =>
    obtain ⟨head, tail⟩ := List.pairwise_cons.mp sep
    obtain ⟨c, hc, ac⟩ := cov a (by simp)
    obtain ⟨us, vs, rfl⟩ := List.mem_iff_append.mp hc
    have smaller : xs.length ≤ (us ++ vs).length := by
      apply ih _ tail
      intro b hb
      obtain ⟨d, hd, bd⟩ := cov b (List.mem_cons.mpr (.inr hb))
      refine ⟨d, ?_, bd⟩
      rw [List.mem_append, List.mem_cons] at hd
      rcases hd with hu | h | hv
      · exact List.mem_append.mpr (.inl hu)
      · subst d
        exact (head b hb (shared ac bd)).elim
      · exact List.mem_append.mpr (.inr hv)
    simp only [List.length_cons, List.length_append] at smaller ⊢
    omega

def pull (q : H → G) (a : Table G X) : Table H X := fun h => a (q h)

variable {q : H → G}

theorem inter_iff (onto : ∀ g, ∃ h, q h = g) (a b : Table G X) (f : X → X) :
    Inter (pull q a) (pull q b) f ↔ Inter a b f := by
  constructor
  · intro h g i
    obtain ⟨w, rfl⟩ := onto g
    exact h w i
  · intro h w i
    exact h (q w) i

theorem pull_transitive (onto : ∀ g, ∃ h, q h = g) {a : Table G X}
    (ha : Transitive a) : Transitive (pull q a) := by
  intro i j
  obtain ⟨g, h⟩ := ha i j
  obtain ⟨w, rfl⟩ := onto g
  exact ⟨w, h⟩

theorem strict (onto : ∀ g, ∃ h, q h = g)
    (old : List (Table G X)) (new : List (Table H X))
    (sep : old.Pairwise (fun a b => ¬ Iso a b))
    (conn : ∀ a ∈ old, Transitive a)
    (extra : Table H X) (active : Transitive extra)
    (diff : ∃ u v i, q u = q v ∧ extra u i ≠ extra v i)
    (cov : ∀ a ∈ extra :: old.map (pull q), Transitive a → ∃ b ∈ new, Iso a b) :
    old.length < new.length := by
  have hsep : (extra :: old.map (pull q)).Pairwise (fun a b => ¬ Iso a b) := by
    apply List.pairwise_cons.mpr
    constructor
    · intro b hb iso
      obtain ⟨a, _, rfl⟩ := List.mem_map.mp hb
      obtain ⟨f, r, rf, _, hf, _⟩ := iso
      obtain ⟨u, v, i, eq, ne⟩ := diff
      apply ne
      calc
        extra u i = r (f (extra u i)) := (rf _).symm
        _ = r (f (extra v i)) := by rw [hf, hf]; unfold pull; rw [eq]
        _ = extra v i := rf _
    · apply List.pairwise_map.mpr
      apply sep.imp
      intro a b hab iso
      obtain ⟨f, r, rf, fr, hf, hr⟩ := iso
      exact hab ⟨f, r, rf, fr, (inter_iff onto a b f).mp hf, (inter_iff onto b a r).mp hr⟩
  have bound := pack _ new hsep (by
    intro a ha
    apply cov a ha
    rcases List.mem_cons.mp ha with rfl | h
    · exact active
    · obtain ⟨b, hb, rfl⟩ := List.mem_map.mp h
      exact pull_transitive onto (conn b hb))
  simpa only [List.length_cons, List.length_map] using bound

#print axioms inter_iff
#print axioms pull_transitive
#print axioms strict

end ConnectedPeriod
