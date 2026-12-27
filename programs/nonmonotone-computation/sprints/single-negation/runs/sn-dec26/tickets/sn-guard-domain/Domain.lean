import Splice

/-! Splice is the pinned sn-overlap file specified in checks.md.
The old data support T varies between groups. The type D indexes
the original labels, I the positions, and A the alphabet. -/
namespace GuardDomain

open SupportOverlap
variable {I A D Proof : Type}

theorem clipped {f B G Q : Prop} (fq : f → Q)
    (lo : ¬ G → B → f) :
    (¬ (B ∧ G) → (Q ↔ B)) ↔ (Q → B) := by
  classical
  constructor
  · intro agree hq
    by_cases h : B ∧ G
    · exact h.1
    · exact (agree h).mp hq
  · intro upper off
    exact ⟨upper, fun b => fq (lo (fun g => off ⟨b,g⟩) b)⟩

variable {S V : Set I} {J : Finset I} {a b : I → A}
  {c : A → A → ℕ} {T : Finset D} {t : ℕ → ℕ}
  {P : (I → Set A) → Prop} {B f : Finset D → Prop}

/-- P includes occupancy. Thus requiring it again in target changes nothing. -/
def lifted (P : (I → Set A) → Prop) (B f : Finset D → Prop)
    (c : A → A → ℕ) (t : ℕ → ℕ) (x : Finset D) (u : I → Set A) : Prop :=
  P u ∧ (f x ∨ (B x ∧ ∃ i ≤ x.card, target c (t i) u))

theorem capacity (fixed : ∀ i ∈ S, i ∈ V → i ∉ J → a i = b i)
    {u : I → Set A} (sub : u ≤ splice S V a b)
    {k : ℕ} (hit : target c k u) : k ≤ J.card := by
  obtain ⟨_, F, p, q, sz, choices, _⟩ := hit
  have inc : F ⊆ J := by
    intro i hi
    obtain ⟨x, y, h⟩ := choices i hi
    obtain ⟨s,v,pair⟩ := distinct (sub i x) (sub i y) h
    by_contra out
    have eq := fixed i s v out
    apply h
    rcases pair with ⟨r,w⟩ | ⟨r,w⟩
    · exact r.trans (eq.trans w.symm)
    · exact r.trans (eq.symm.trans w.symm)
  exact sz ▸ Finset.card_le_card inc

/-- A true subinput must retain *all* the old data, even when B
itself accepts a proper subset of T. -/
theorem tight (sym : ∀ x y, c x y = c y x)
    (fixed : ∀ i ∈ S, i ∈ V → i ∉ J → a i = b i)
    (off : ∀ z ⊆ T, ¬ f z)
    (level : t T.card = J.card)
    (strict : ∀ i < T.card, t T.card < t i)
    {z : Finset D} {u : I → Set A} (sub : z ⊆ T) (bank : u ≤ splice S V a b)
    (hit : lifted P B f c t z u) :
    z = T ∧ u = splice S V a b ∧ oddPair c J a b := by
  obtain ⟨_, h | ⟨_, i, ile, ht⟩⟩ := hit
  · exact (off z sub h).elim
  have cap := capacity fixed bank ht
  have low : T.card ≤ i := by
    by_contra h
    have too := strict i (Nat.lt_of_not_ge h)
    rw [level] at too
    exact Nat.not_lt_of_ge cap too
  have same := Finset.eq_of_subset_of_card_le sub (low.trans ile)
  have idx := Nat.le_antisymm (ile.trans (Finset.card_le_card sub)) low
  rw [idx,level] at ht
  exact ⟨same, minimal sym fixed bank ht⟩

/-- A complete proof p of the splice has exactly the odd-pair answer.
The realizing proof q can come from an entirely different branch. -/
theorem forced (sym : ∀ x y, c x y = c y x)
    (cover : ∀ i, i ∈ S ∨ i ∈ V)
    (inside : ∀ i ∈ J, i ∈ S ∧ i ∈ V)
    (fixed : ∀ i ∈ S, i ∈ V → i ∉ J → a i = b i)
    (on : B T) (off : ∀ z ⊆ T, ¬ f z)
    (level : t T.card = J.card)
    (strict : ∀ i < T.card, t T.card < t i)
    (collision : oddPair c J a b → P (splice S V a b))
    (data : Proof → Finset D) (bank : Proof → I → Set A) (L : Proof → Prop)
    (same : ∀ p q, data p = data q → bank p = bank q → L p → L q)
    (realize : ∀ z u, (∃ p, L p ∧ data p ⊆ z ∧ bank p ≤ u) ↔ lifted P B f c t z u)
    (p : Proof) (dt : data p = T) (sp : bank p = splice S V a b) :
    L p ↔ oddPair c J a b := by
  constructor
  · intro hp
    have tr := (realize _ _).mp ⟨p, hp, dt.le, sp.le⟩
    exact (tight sym fixed off level strict (le_refl T) le_rfl tr).2.2
  · intro odd
    have tr : lifted P B f c t T (splice S V a b) := by
      refine ⟨collision odd, Or.inr ⟨on, T.card, le_rfl, ?_⟩⟩
      rw [level]
      refine ⟨?_, J, a, b, rfl, ?_, odd.2⟩
      · intro i
        rcases cover i with s | v
        · exact ⟨a i, Or.inl ⟨s,rfl⟩⟩
        · exact ⟨b i, Or.inr ⟨v,rfl⟩⟩
      · intro i h
        exact ⟨Or.inl ⟨(inside i h).1,rfl⟩, Or.inr ⟨(inside i h).2,rfl⟩, odd.1 i h⟩
    obtain ⟨q,hq,sub,inc⟩ := (realize _ _).mpr tr
    have truth := (realize (data q) (bank q)).mp ⟨q, hq, Finset.Subset.refl _, le_rfl⟩
    obtain ⟨d,w,_⟩ := tight sym fixed off level strict sub inc truth
    exact same q p (d.trans dt.symm) (w.trans sp.symm) hq

#print axioms clipped
#print axioms capacity
#print axioms tight
#print axioms forced

end GuardDomain
